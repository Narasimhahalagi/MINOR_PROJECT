package com.sdmcet.ise.service;

import com.sdmcet.ise.dto.FeedbackRequest;
import com.sdmcet.ise.model.CourseFeedback;
import com.sdmcet.ise.model.Role;
import com.sdmcet.ise.model.User;
import com.sdmcet.ise.repository.CourseFeedbackRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.Collections;
import java.util.List;

@Service
@RequiredArgsConstructor
public class FeedbackService {

    private final CourseFeedbackRepository feedbackRepository;

    public static String resolveFacultyUsername(String facultyName, String courseCode) {
        String name = facultyName != null ? facultyName.toLowerCase() : "";
        String code = courseCode != null ? courseCode.toUpperCase() : "";

        if (name.contains("dixit") || name.contains("anita") || code.contains("22UISC502")) return "anita";
        if (name.contains("arati") || name.contains("arti") || name.contains("nayak") || code.contains("22UISE521")) return "arati";
        if (name.contains("varsha") || name.contains("jadhav") || code.contains("22UISE522")) return "varsha";
        if (name.contains("biradar") || name.contains("sangappa") || code.contains("22UISC500")) return "sangappa";
        if (name.contains("nadiger") || name.contains("pratibha") || code.contains("22UISC501")) return "pratibha";
        if (name.contains("joshi") || name.contains("sachidanand") || code.contains("22URMK506")) return "sachidanand";
        if (name.contains("tanweer") || name.contains("tanwir") || name.contains("ahmed") || code.contains("22UESK507")) return "tanweer";
        if (name.contains("pujari") || name.contains("jagadeesh")) return "jagadeesh";
        if (name.contains("nikkam") || name.contains("pushpa")) return "pushpalatha";
        if (name.contains("bendigeri") || name.contains("deepa")) return "deepa";
        if (name.contains("rajashekarappa")) return "rajashekarappa";

        return null;
    }

    public static String resolveFacultyName(String username) {
        if (username == null) return null;
        switch (username.toLowerCase().trim()) {
            case "anita": case "ad": return "Dr. Anita Dixit";
            case "arati": case "an": return "Prof. Arati S. Nayak";
            case "varsha": case "vsh": return "Dr. Varsha S Jadhav";
            case "sangappa": case "srb": return "Dr. Sangappa Ramachandra Biradar";
            case "pratibha": case "pan": return "Prof. Pratibha A. Nadiger";
            case "sachidanand": case "saj": return "Dr. Sachidanand S. Joshi";
            case "tanweer": case "tsh": return "Prof. Tanweer Ahmed";
            case "jagadeesh": case "jdp": case "isedept01": return "Dr. Jagadeesh Pujari";
            case "pushpalatha": case "psn": return "Dr. Pushpalatha S. Nikkam";
            case "deepa": case "db": return "Dr. Deepa Bendigeri";
            case "rajashekarappa": case "rk": return "Dr. Rajashekarappa";
            default: return null;
        }
    }

    @Transactional
    public CourseFeedback submitFeedback(FeedbackRequest request) {
        String username = request.getFacultyUsername();
        if (username == null || username.isBlank()) {
            username = resolveFacultyUsername(request.getFacultyName(), request.getCourseCode());
        } else {
            username = username.toLowerCase().trim();
        }

        String facultyName = request.getFacultyName();
        if ((facultyName == null || facultyName.isBlank()) && username != null) {
            facultyName = resolveFacultyName(username);
        }

        CourseFeedback feedback = CourseFeedback.builder()
                .courseCode(request.getCourseCode() != null ? request.getCourseCode().trim() : "")
                .facultyName(facultyName)
                .facultyUsername(username)
                .studentSemester(request.getStudentSemester())
                .contentRating(request.getContentRating())
                .deliveryRating(request.getDeliveryRating())
                .labRating(request.getLabRating())
                .comments(request.getComments())
                .build();

        return feedbackRepository.save(feedback);
    }

    @Transactional
    public CourseFeedback respondToFeedback(Long id, String response) {
        if (response == null || response.isBlank()) {
            throw new IllegalArgumentException("Feedback response cannot be empty.");
        }
        CourseFeedback fb = feedbackRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Feedback not found with id: " + id));
        fb.setFacultyResponse(response.trim());
        return feedbackRepository.save(fb);
    }

    @Transactional(readOnly = true)
    public List<CourseFeedback> getFeedbackForUser(User user) {
        if (user == null) {
            return Collections.emptyList();
        }

        // HOD (ROLE_HOD or jagadeesh) has department-wide audit access to view ALL feedback
        if (user.getRole() == Role.ROLE_HOD || "jagadeesh".equalsIgnoreCase(user.getUsername())) {
            return feedbackRepository.findAllByOrderByCreatedAtDesc();
        }

        // Regular faculty can ONLY view feedback submitted specifically for themselves
        String username = user.getUsername() != null ? user.getUsername().toLowerCase().trim() : "";
        String fullName = user.getFullName() != null ? user.getFullName().toLowerCase().trim() : "";

        // First attempt: direct database query by normalized faculty_username
        List<CourseFeedback> directMatches = feedbackRepository.findByFacultyUsernameIgnoreCaseOrderByCreatedAtDesc(username);
        if (!directMatches.isEmpty()) {
            return directMatches;
        }

        // Fallback: match by full name or name fragments for any legacy records
        List<CourseFeedback> all = feedbackRepository.findAllByOrderByCreatedAtDesc();
        return all.stream()
                .filter(fb -> {
                    if (fb.getFacultyUsername() != null && fb.getFacultyUsername().equalsIgnoreCase(username)) {
                        return true;
                    }
                    String target = fb.getFacultyName() != null ? fb.getFacultyName().toLowerCase() : "";
                    if (target.contains(username) || (!fullName.isEmpty() && target.contains(fullName))) {
                        return true;
                    }
                    if (username.equals("anita") || fullName.contains("dixit")) return target.contains("dixit") || target.contains("anita");
                    if (username.equals("arati") || fullName.contains("arati") || fullName.contains("arti")) return target.contains("arati") || target.contains("arti");
                    if (username.equals("varsha") || fullName.contains("varsha")) return target.contains("varsha") || target.contains("jadhav");
                    if (username.equals("sangappa") || fullName.contains("biradar")) return target.contains("biradar") || target.contains("sangappa");
                    if (username.equals("pushpalatha") || fullName.contains("nikkam") || fullName.contains("pushpa")) return target.contains("nikkam") || target.contains("pushpa");
                    if (username.equals("deepa") || fullName.contains("bendigeri") || fullName.contains("deepa")) return target.contains("bendigeri") || target.contains("deepa");
                    if (username.equals("sachidanand") || fullName.contains("joshi") || fullName.contains("sachidanand")) return target.contains("joshi") || target.contains("sachidanand");
                    if (username.equals("rajashekarappa") || fullName.contains("rajashekarappa")) return target.contains("rajashekarappa");
                    if (username.equals("pratibha") || fullName.contains("nadiger") || fullName.contains("pratibha")) return target.contains("nadiger") || target.contains("pratibha");
                    if (username.equals("tanweer") || fullName.contains("tanweer") || fullName.contains("tanwir")) return target.contains("tanweer") || target.contains("tanwir");
                    return false;
                })
                .toList();
    }

    @Transactional(readOnly = true)
    public List<CourseFeedback> getFeedbackForCourse(String courseCode) {
        return feedbackRepository.findByCourseCode(courseCode);
    }

    @Transactional(readOnly = true)
    public List<CourseFeedback> getAllFeedback() {
        return feedbackRepository.findAllByOrderByCreatedAtDesc();
    }
}