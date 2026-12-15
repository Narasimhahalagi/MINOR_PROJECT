package com.sdmcet.ise.service;

import com.sdmcet.ise.dto.CieMarkEntryRequest;
import com.sdmcet.ise.model.CieMark;
import com.sdmcet.ise.model.StudentProfile;
import com.sdmcet.ise.model.User;
import com.sdmcet.ise.repository.CieMarkRepository;
import com.sdmcet.ise.repository.StudentProfileRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.security.access.AccessDeniedException;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.ArrayList;
import java.util.List;
import java.util.Optional;

@Service
@RequiredArgsConstructor
public class MarksService {

    private final CieMarkRepository cieMarkRepository;
    private final StudentProfileRepository studentProfileRepository;
    private final AttendanceService attendanceService;

    @Transactional
    public List<CieMark> saveOrUpdateMarks(CieMarkEntryRequest request, User user) {
        if (user == null || user.getRole() == com.sdmcet.ise.model.Role.ROLE_HOD || "jagadeesh".equalsIgnoreCase(user.getUsername())) {
            throw new AccessDeniedException("HOD account has read-only oversight access and cannot modify CIE marks.");
        }
        String cleanCourseCode = request.getCourseCode() != null ? request.getCourseCode().trim().toUpperCase() : "";
        if (!attendanceService.isFacultyAuthorizedForCourse(user, cleanCourseCode)) {
            throw new AccessDeniedException("Regular Faculty can ONLY enter or update CIE marks for their assigned subject(s). HOD has universal access.");
        }

        List<CieMark> updatedMarks = new ArrayList<>();
        String resolvedName = (request.getCourseName() != null && !request.getCourseName().isBlank())
                ? request.getCourseName().trim()
                : AttendanceService.resolveCourseName(cleanCourseCode);

        if (request.getStudentScores() != null) {
            for (CieMarkEntryRequest.StudentMarkItem item : request.getStudentScores()) {
                if (item.getUsn() == null || item.getUsn().trim().isEmpty()) {
                    continue;
                }
                String usn = item.getUsn().trim().toUpperCase();

                // Enforce elective enrollment for ADS/HCI
                if (cleanCourseCode.contains("22UISE521") || cleanCourseCode.contains("ADS")) {
                    Optional<StudentProfile> sp = studentProfileRepository.findByUsn(usn);
                    if (sp.isPresent() && !"ADS".equalsIgnoreCase(sp.get().getElectiveCourse())) {
                        continue;
                    }
                } else if (cleanCourseCode.contains("22UISE522") || cleanCourseCode.contains("HCI")) {
                    Optional<StudentProfile> sp = studentProfileRepository.findByUsn(usn);
                    if (sp.isPresent() && !"HCI".equalsIgnoreCase(sp.get().getElectiveCourse())) {
                        continue;
                    }
                }

                CieMark cieMark = cieMarkRepository
                        .findByCourseCodeIgnoreCaseAndStudentUsnIgnoreCase(cleanCourseCode, usn)
                        .orElse(CieMark.builder()
                                .courseCode(cleanCourseCode)
                                .courseName(resolvedName)
                                .semester(request.getSemester() != null ? request.getSemester() : 5)
                                .studentUsn(usn)
                                .build());

                if (cieMark.getCourseName() == null || cieMark.getCourseName().isBlank()) {
                    cieMark.setCourseName(resolvedName);
                }

                String type = request.getAssessmentType() != null ? request.getAssessmentType().toUpperCase() : "IA1";
                boolean isCtaType = type.contains("CTA") || type.contains("ASSIGNMENT") || type.contains("LAB") || type.contains("QUIZ");
                boolean isDirectIaCourse = AttendanceService.getCourseCredits(cleanCourseCode) == 1;

                if (isCtaType) {
                    // Always use explicit score for CTA (never override with dummy IA sub-questions)
                    int ctaScore = item.getScore() != null ? (int) Math.round(item.getScore()) : 0;
                    cieMark.setCta(Math.min(10, Math.max(0, ctaScore)));
                } else {
                    boolean hasSubQuestions = !isDirectIaCourse && (
                                              item.getQ1a() != null || item.getQ1b() != null ||
                                              item.getQ2a() != null || item.getQ2b() != null ||
                                              item.getQ3a() != null || item.getQ3b() != null);

                    int s1a = clamp(item.getQ1a(), 0, 5);
                    int s1b = clamp(item.getQ1b(), 0, 5);
                    int s2a = clamp(item.getQ2a(), 0, 5);
                    int s2b = clamp(item.getQ2b(), 0, 5);
                    int s3a = clamp(item.getQ3a(), 0, 5);
                    int s3b = clamp(item.getQ3b(), 0, 5);

                    // Auto calculation: Best of Q1 & Q2 (Choice, max 10) + Q3 (Compulsory, max 10) = max 20; 1-credit courses use direct /20 score
                    int calculatedIaTotal = Math.max(s1a + s1b, s2a + s2b) + (s3a + s3b);
                    int intScore = hasSubQuestions ? calculatedIaTotal : (item.getScore() != null ? (int) Math.round(item.getScore()) : 0);

                    if (type.contains("IA1") || type.equals("1")) {
                        if (isDirectIaCourse) {
                            cieMark.setIa1Q1a(null); cieMark.setIa1Q1b(null);
                            cieMark.setIa1Q2a(null); cieMark.setIa1Q2b(null);
                            cieMark.setIa1Q3a(null); cieMark.setIa1Q3b(null);
                        } else if (hasSubQuestions) {
                            cieMark.setIa1Q1a(s1a);
                            cieMark.setIa1Q1b(s1b);
                            cieMark.setIa1Q2a(s2a);
                            cieMark.setIa1Q2b(s2b);
                            cieMark.setIa1Q3a(s3a);
                            cieMark.setIa1Q3b(s3b);
                        }
                        cieMark.setIa1(Math.min(20, Math.max(0, intScore)));
                    } else if (type.contains("IA2") || type.equals("2")) {
                        if (isDirectIaCourse) {
                            cieMark.setIa2Q1a(null); cieMark.setIa2Q1b(null);
                            cieMark.setIa2Q2a(null); cieMark.setIa2Q2b(null);
                            cieMark.setIa2Q3a(null); cieMark.setIa2Q3b(null);
                        } else if (hasSubQuestions) {
                            cieMark.setIa2Q1a(s1a);
                            cieMark.setIa2Q1b(s1b);
                            cieMark.setIa2Q2a(s2a);
                            cieMark.setIa2Q2b(s2b);
                            cieMark.setIa2Q3a(s3a);
                            cieMark.setIa2Q3b(s3b);
                        }
                        cieMark.setIa2(Math.min(20, Math.max(0, intScore)));
                    } else if (type.contains("IA3") || type.equals("3")) {
                        if (isDirectIaCourse) {
                            cieMark.setIa3Q1a(null); cieMark.setIa3Q1b(null);
                            cieMark.setIa3Q2a(null); cieMark.setIa3Q2b(null);
                            cieMark.setIa3Q3a(null); cieMark.setIa3Q3b(null);
                        } else if (hasSubQuestions) {
                            cieMark.setIa3Q1a(s1a);
                            cieMark.setIa3Q1b(s1b);
                            cieMark.setIa3Q2a(s2a);
                            cieMark.setIa3Q2b(s2b);
                            cieMark.setIa3Q3a(s3a);
                            cieMark.setIa3Q3b(s3b);
                        }
                        cieMark.setIa3(Math.min(20, Math.max(0, intScore)));
                    }
                }

                // Internal score calculation: Best of 2 IAs (each out of 20) = sum of best 2 out of 40 marks
                int best2 = computeBest2(cieMark.getIa1(), cieMark.getIa2(), cieMark.getIa3());
                cieMark.setBestOfTwoIa(best2);

                int cta = cieMark.getCta() != null ? cieMark.getCta() : 0;

                // Total CIE = Best of 2 IAs (out of 40) + CTA (out of 10) = 50 marks total
                cieMark.setTotalCie(best2 + cta);

                updatedMarks.add(cieMarkRepository.save(cieMark));
            }
        }
        return updatedMarks;
    }

    private int clamp(Integer val, int min, int max) {
        if (val == null) return 0;
        return Math.max(min, Math.min(max, val));
    }

    private int computeBest2(Integer ia1, Integer ia2, Integer ia3) {
        int a = ia1 != null ? ia1 : 0;
        int b = ia2 != null ? ia2 : 0;
        int c = ia3 != null ? ia3 : 0;

        int sum = a + b + c;
        int min = Math.min(a, Math.min(b, c));
        return sum - min;
    }

    @Transactional(readOnly = true)
    public List<CieMark> getStudentMarks(String usn) {
        return cieMarkRepository.findByStudentUsnIgnoreCase(usn != null ? usn.trim().toUpperCase() : "");
    }

    @Transactional(readOnly = true)
    public List<CieMark> getCourseMarks(String courseCode, User user) {
        String cleanCode = courseCode != null ? courseCode.trim().toUpperCase() : "";
        if (!attendanceService.isFacultyAuthorizedForCourse(user, cleanCode)) {
            throw new AccessDeniedException("Unauthorized to view CIE marks for this course.");
        }
        return cieMarkRepository.findByCourseCodeIgnoreCase(cleanCode);
    }

    @Transactional(readOnly = true)
    public List<CieMark> getCourseMarks(String courseCode) {
        return cieMarkRepository.findByCourseCodeIgnoreCase(courseCode != null ? courseCode.trim().toUpperCase() : "");
    }
}
