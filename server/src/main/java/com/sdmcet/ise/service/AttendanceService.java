package com.sdmcet.ise.service;

import com.sdmcet.ise.dto.AttendanceMarkRequest;
import com.sdmcet.ise.model.AttendanceRecord;
import com.sdmcet.ise.model.Role;
import com.sdmcet.ise.model.StudentProfile;
import com.sdmcet.ise.model.User;
import com.sdmcet.ise.repository.AttendanceRecordRepository;
import com.sdmcet.ise.repository.StudentProfileRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.security.access.AccessDeniedException;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.LocalDate;
import java.util.*;

@Service
@RequiredArgsConstructor
public class AttendanceService {

    private final AttendanceRecordRepository attendanceRecordRepository;
    private final StudentProfileRepository studentProfileRepository;

    public static String resolveCourseName(String code) {
        if (code == null) return "Department Course";
        String upper = code.trim().toUpperCase();
        if (upper.contains("22UISE521") || upper.contains("ADS")) return "Advanced Data Structures (ADS)";
        if (upper.contains("22UISE522") || upper.contains("HCI")) return "Human-Computer Interaction (HCI)";
        if (upper.contains("22UISC500") || upper.contains("PME")) return "Project Management and Economics";
        if (upper.contains("22UISC501") || upper.contains("JAVA") && !upper.contains("LAB") && !upper.contains("504")) return "Programming with Java";
        if (upper.contains("22UISC502") || upper.contains("DBMS") && !upper.contains("LAB") && !upper.contains("503")) return "Database Management System";
        if (upper.contains("22UISL503")) return "Database Management System Laboratory";
        if (upper.contains("22UISL504")) return "Java Laboratory";
        if (upper.contains("22URMK506") || upper.contains("RM") || upper.contains("IPR")) return "Research Methodology and IPR";
        if (upper.contains("22UESK507") || upper.contains("ES") || upper.contains("ENV")) return "Environmental Studies";
        return upper;
    }

    /**
     * Credit-Based Total Classes Mapping per Subject:
     * 1 Credit Course -> Total Classes = 13
     * 2 Credit Course -> Total Classes = 26
     * 3 Credit Course -> Total Classes = 39
     * 4 Credit Course -> Total Classes = 52
     */
    public static int getCourseCredits(String code) {
        if (code == null) return 3;
        String upper = code.trim().toUpperCase();
        if (upper.contains("22UISC501") && !upper.contains("LAB") && !upper.contains("504")) return 4; // Java (4 Credits)
        if (upper.contains("22UISC502") && !upper.contains("LAB") && !upper.contains("503")) return 4; // DBMS (4 Credits)
        if (upper.contains("22UISE521") || upper.contains("ADS")) return 4; // ADS (4 Credits)
        if (upper.contains("22UISE522") || upper.contains("HCI")) return 4; // HCI (4 Credits)
        if (upper.contains("22UISC500") || upper.contains("PME")) return 3; // PME (3 Credits)
        if (upper.contains("22URMK506") || upper.contains("RM") || upper.contains("IPR")) return 2; // RM & IPR (2 Credits)
        if (upper.contains("22UISL505")) return 2; // Minor Project-I (2 Credits)
        if (upper.contains("22UESK507") || upper.contains("ES") || upper.contains("ENV")) return 1; // Environmental Studies (1 Credit)
        if (upper.contains("22UISL503") || upper.contains("22UISL504") || upper.contains("LAB")) return 1; // Labs (1 Credit)
        return 3;
    }

    public static int getTotalClassesForCourse(String code) {
        return getCourseCredits(code) * 13;
    }

    public static final List<String> STANDARD_COURSE_CODES = List.of(
            "22UISC502",
            "22UISC501",
            "22UISC500",
            "22URMK506",
            "22UESK507",
            "22UISE521",
            "22UISE522",
            "22UISL503",
            "22UISL504"
    );

    public List<String> getAssignedSubjectsForUser(User user) {
        if (user == null || user.getRole() == Role.ROLE_STUDENT) {
            return Collections.emptyList();
        }
        List<String> assigned = new ArrayList<>();
        for (String code : STANDARD_COURSE_CODES) {
            if (isFacultyAuthorizedForCourse(user, code)) {
                assigned.add(code);
            }
        }
        return assigned;
    }

    public boolean isFacultyAuthorizedForCourse(User user, String courseCode) {
        if (user == null) return false;
        // HOD (jdp / isedept01 / ROLE_HOD) has universal administrative authority
        if (user.getRole() == Role.ROLE_HOD || "isedept01".equalsIgnoreCase(user.getUsername()) || "jdp".equalsIgnoreCase(user.getUsername())) {
            return true;
        }

        String username = user.getUsername() != null ? user.getUsername().toLowerCase().trim() : "";
        String code = courseCode != null ? courseCode.trim().toUpperCase() : "";

        // ADS (22UISE521) -> Arati Nayak (an)
        if (code.contains("22UISE521") || code.contains("ADS")) {
            return username.equals("an") || username.contains("arati") || username.contains("arti");
        }
        // HCI (22UISE522) -> Varsha Jadhav (vsh)
        if (code.contains("22UISE522") || code.contains("HCI")) {
            return username.equals("vsh") || username.contains("varsha");
        }
        // PME (22UISC500) -> Sangappa Biradar (srb)
        if (code.contains("22UISC500") || code.contains("PME")) {
            return username.equals("srb") || username.contains("biradar");
        }
        // Java (22UISC501) -> Pratibha Nadiger (pan)
        if (code.contains("22UISC501")) {
            return username.equals("pan") || username.contains("pratibha");
        }
        // DBMS (22UISC502) -> Anita Dixit (ad) or Deepa Bendigeri (db)
        if (code.contains("22UISC502")) {
            return username.equals("ad") || username.contains("anita") || username.equals("db") || username.contains("deepa");
        }
        // DBMS Lab (22UISL503) -> Anita Dixit (ad), Pushpalatha (psn), Sachidanand Joshi (saj)
        if (code.contains("22UISL503")) {
            return username.equals("ad") || username.equals("psn") || username.equals("saj") ||
                   username.contains("anita") || username.contains("pushpa") || username.contains("sachidanand");
        }
        // Java Lab (22UISL504) -> Arati Nayak (an), Pratibha (pan), Sangappa Biradar (srb)
        if (code.contains("22UISL504")) {
            return username.equals("an") || username.equals("pan") || username.equals("srb") ||
                   username.contains("arati") || username.contains("pratibha") || username.contains("biradar");
        }
        // Research Methodology & IPR (22URMK506) -> Sachidanand Joshi (saj) or Rajashekarappa (rk)
        if (code.contains("22URMK506") || code.contains("RM") || code.contains("IPR")) {
            return username.equals("saj") || username.equals("rk") || username.contains("sachidanand") || username.contains("rajashekarappa");
        }
        // Environmental Studies (22UESK507) -> Tanweer Ahmed (tsh)
        if (code.contains("22UESK507") || code.contains("ES") || code.contains("ENV")) {
            return username.equals("tsh") || username.contains("tanweer") || username.contains("tanwir");
        }

        return true;
    }

    @Transactional
    public List<AttendanceRecord> markAttendance(AttendanceMarkRequest request, User markedBy) {
        String cleanCourseCode = request.getCourseCode() != null ? request.getCourseCode().trim().toUpperCase() : "";

        if (!isFacultyAuthorizedForCourse(markedBy, cleanCourseCode)) {
            throw new AccessDeniedException("Regular Faculty can ONLY view and update attendance for students enrolled in their respective subject(s). HOD (isedept01 / jdp) has universal access.");
        }

        List<AttendanceRecord> records = new ArrayList<>();
        LocalDate sessionDate = request.getSessionDate() != null ? request.getSessionDate() : LocalDate.now();
        String period = request.getHourPeriod() != null ? request.getHourPeriod().trim() : "Hour 1";
        String courseName = request.getCourseName();
        if (courseName == null || courseName.isBlank()) {
            courseName = resolveCourseName(cleanCourseCode);
        }

        if (request.getStudentRecords() != null) {
            for (AttendanceMarkRequest.StudentAttendanceItem item : request.getStudentRecords()) {
                if (item.getUsn() == null || item.getUsn().trim().isEmpty()) {
                    continue;
                }
                String usn = item.getUsn().trim().toUpperCase();
                boolean attended = item.isPresent();

                // If course is ADS, enforce only enrolled ADS students
                if (cleanCourseCode.contains("22UISE521") || cleanCourseCode.contains("ADS")) {
                    Optional<StudentProfile> sp = studentProfileRepository.findByUsn(usn);
                    if (sp.isPresent() && !"ADS".equalsIgnoreCase(sp.get().getElectiveCourse())) {
                        continue; // skip students not enrolled in ADS
                    }
                }
                // If course is HCI, enforce only enrolled HCI students
                if (cleanCourseCode.contains("22UISE522") || cleanCourseCode.contains("HCI")) {
                    Optional<StudentProfile> sp = studentProfileRepository.findByUsn(usn);
                    if (sp.isPresent() && !"HCI".equalsIgnoreCase(sp.get().getElectiveCourse())) {
                        continue; // skip students not enrolled in HCI
                    }
                }

                // Check for existing record for this student, course, date, and hour period (idempotent update)
                Optional<AttendanceRecord> existingOpt = attendanceRecordRepository
                        .findByStudentUsnIgnoreCaseAndCourseCodeIgnoreCaseAndSessionDateAndHourPeriod(
                                usn, cleanCourseCode, sessionDate, period);

                AttendanceRecord record;
                if (existingOpt.isPresent()) {
                    record = existingOpt.get();
                    record.setPresent(attended);
                    record.setCourseName(courseName);
                    record.setMarkedBy(markedBy);
                } else {
                    record = AttendanceRecord.builder()
                            .courseCode(cleanCourseCode)
                            .courseName(courseName)
                            .studentUsn(usn)
                            .sessionDate(sessionDate)
                            .hourPeriod(period)
                            .isPresent(attended)
                            .markedBy(markedBy)
                            .build();
                }

                records.add(record);
            }
            return attendanceRecordRepository.saveAll(records);
        }
        return Collections.emptyList();
    }

    @Transactional(readOnly = true)
    public Map<String, Object> getStudentAttendanceSummary(String studentUsn) {
        String usn = studentUsn != null ? studentUsn.trim().toUpperCase() : "";
        List<AttendanceRecord> records = attendanceRecordRepository.findByStudentUsnIgnoreCase(usn);

        Map<String, List<AttendanceRecord>> byCourse = new LinkedHashMap<>();
        for (AttendanceRecord r : records) {
            String cCode = r.getCourseCode() != null ? r.getCourseCode().trim().toUpperCase() : "GENERAL";
            byCourse.computeIfAbsent(cCode, k -> new ArrayList<>()).add(r);
        }

        List<Map<String, Object>> courseSummaries = new ArrayList<>();
        long totalConducted = 0;
        long totalAttended = 0;

        for (Map.Entry<String, List<AttendanceRecord>> entry : byCourse.entrySet()) {
            String cCode = entry.getKey();
            List<AttendanceRecord> cRecords = entry.getValue();
            long conducted = cRecords.size();
            long attended = cRecords.stream().filter(AttendanceRecord::isPresent).count();
            double pct = conducted > 0 ? ((double) attended / conducted) * 100.0 : 0.0;
            double roundedPct = Math.round(pct * 10.0) / 10.0;

            totalConducted += conducted;
            totalAttended += attended;

            String cName = cRecords.get(0).getCourseName();
            if (cName == null || cName.isBlank()) {
                cName = resolveCourseName(cCode);
            }

            Map<String, Object> cMap = new LinkedHashMap<>();
            cMap.put("courseCode", cCode);
            cMap.put("courseName", cName);
            cMap.put("credits", getCourseCredits(cCode));
            cMap.put("totalClasses", conducted);
            cMap.put("conducted", conducted);
            cMap.put("attended", attended);
            cMap.put("percentage", roundedPct);
            cMap.put("status", roundedPct >= 75.0 ? "Satisfactory" : "Shortage Warning");

            courseSummaries.add(cMap);
        }

        double overallPct = totalConducted > 0 ? ((double) totalAttended / totalConducted) * 100.0 : 0.0;
        double roundedOverall = Math.round(overallPct * 10.0) / 10.0;

        Map<String, Object> result = new LinkedHashMap<>();
        result.put("studentUsn", usn);
        result.put("overallPercentage", roundedOverall);
        result.put("totalConducted", totalConducted);
        result.put("totalAttended", totalAttended);
        result.put("courses", courseSummaries);

        return result;
    }

    @Transactional(readOnly = true)
    public Map<String, Object> getCourseAttendanceOverview(String courseCode, User requestingUser) {
        String cleanCourseCode = courseCode != null ? courseCode.trim().toUpperCase() : "";
        if (!isFacultyAuthorizedForCourse(requestingUser, cleanCourseCode)) {
            throw new AccessDeniedException("Unauthorized to view attendance overview for this course.");
        }

        // 1. Resolve enrolled students
        List<StudentProfile> enrolledProfiles;
        if (cleanCourseCode.contains("22UISE521") || cleanCourseCode.contains("ADS")) {
            enrolledProfiles = studentProfileRepository.findByElectiveCourseIgnoreCase("ADS");
        } else if (cleanCourseCode.contains("22UISE522") || cleanCourseCode.contains("HCI")) {
            enrolledProfiles = studentProfileRepository.findByElectiveCourseIgnoreCase("HCI");
        } else {
            enrolledProfiles = studentProfileRepository.findBySemesterAndSection(5, "A");
            if (enrolledProfiles.isEmpty()) {
                enrolledProfiles = studentProfileRepository.findAll();
            }
        }

        // Sort students by USN
        enrolledProfiles.sort(Comparator.comparing(StudentProfile::getUsn));

        // 2. Fetch all attendance records for this course
        List<AttendanceRecord> records = attendanceRecordRepository.findByCourseCodeIgnoreCase(cleanCourseCode);

        // Map records by uppercase USN
        Map<String, List<AttendanceRecord>> recordsByStudent = new HashMap<>();
        Set<String> distinctSessions = new HashSet<>();
        for (AttendanceRecord r : records) {
            String u = r.getStudentUsn() != null ? r.getStudentUsn().trim().toUpperCase() : "";
            recordsByStudent.computeIfAbsent(u, k -> new ArrayList<>()).add(r);
            String sessionKey = (r.getSessionDate() != null ? r.getSessionDate().toString() : "") + "_" + (r.getHourPeriod() != null ? r.getHourPeriod() : "");
            distinctSessions.add(sessionKey);
        }

        int maxConductedAcross = distinctSessions.size();
        if (maxConductedAcross == 0) {
            maxConductedAcross = getTotalClassesForCourse(cleanCourseCode);
        }

        List<Map<String, Object>> studentList = new ArrayList<>();
        long totalAttendedSum = 0;
        long totalPossibleSum = 0;

        for (StudentProfile sp : enrolledProfiles) {
            String usn = sp.getUsn().trim().toUpperCase();
            String name = sp.getUser() != null ? sp.getUser().getFullName() : usn;
            List<AttendanceRecord> sRecords = recordsByStudent.getOrDefault(usn, Collections.emptyList());

            long attended = sRecords.stream().filter(AttendanceRecord::isPresent).count();
            long conducted = sRecords.size();
            if (conducted < maxConductedAcross && maxConductedAcross > 0) {
                conducted = maxConductedAcross;
            }

            double pct = conducted > 0 ? ((double) attended / conducted) * 100.0 : 0.0;
            double roundedPct = Math.round(pct * 10.0) / 10.0;

            totalAttendedSum += attended;
            totalPossibleSum += conducted;

            Map<String, Object> item = new LinkedHashMap<>();
            item.put("usn", usn);
            item.put("fullName", name);
            item.put("attended", attended);
            item.put("conducted", conducted);
            item.put("percentage", roundedPct);
            item.put("status", roundedPct >= 75.0 ? "Satisfactory" : (roundedPct >= 60.0 ? "Eligible with Fine" : "Critical Shortage"));
            item.put("mentorName", sp.getMentorName());
            item.put("elective", sp.getElectiveCourse());

            studentList.add(item);
        }

        double courseAveragePct = totalPossibleSum > 0 ? ((double) totalAttendedSum / totalPossibleSum) * 100.0 : 0.0;

        Map<String, Object> result = new LinkedHashMap<>();
        result.put("courseCode", cleanCourseCode);
        result.put("courseName", resolveCourseName(cleanCourseCode));
        result.put("credits", getCourseCredits(cleanCourseCode));
        result.put("totalClasses", maxConductedAcross);
        result.put("totalEnrolled", enrolledProfiles.size());
        result.put("totalSessionsConducted", maxConductedAcross);
        result.put("averageAttendancePercentage", Math.round(courseAveragePct * 10.0) / 10.0);
        result.put("students", studentList);

        return result;
    }
}
