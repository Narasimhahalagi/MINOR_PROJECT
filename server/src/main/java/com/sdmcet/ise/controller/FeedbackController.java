package com.sdmcet.ise.controller;

import com.sdmcet.ise.dto.FeedbackRequest;
import com.sdmcet.ise.model.CourseFeedback;
import com.sdmcet.ise.model.User;
import com.sdmcet.ise.service.AuthService;
import com.sdmcet.ise.service.FeedbackService;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/feedback")
@RequiredArgsConstructor
public class FeedbackController {

    private final FeedbackService feedbackService;
    private final AuthService authService;

    @PostMapping("/submit")
    public ResponseEntity<Map<String, Object>> submitFeedback(@Valid @RequestBody FeedbackRequest request) {
        CourseFeedback saved = feedbackService.submitFeedback(request);
        return ResponseEntity.ok(Map.of(
                "message", "Feedback submitted successfully. Thank you for your evaluation!",
                "id", saved.getId()
        ));
    }

    @GetMapping("/course/{courseCode}")
    @PreAuthorize("hasAnyRole('FACULTY', 'HOD', 'ADMIN')")
    public ResponseEntity<List<CourseFeedback>> getCourseFeedback(@PathVariable String courseCode) {
        return ResponseEntity.ok(feedbackService.getFeedbackForCourse(courseCode));
    }

    @GetMapping("/all")
    @PreAuthorize("hasAnyRole('FACULTY', 'HOD', 'ADMIN')")
    public ResponseEntity<List<CourseFeedback>> getAllFeedback() {
        User user = authService.getCurrentAuthenticatedUser();
        return ResponseEntity.ok(feedbackService.getFeedbackForUser(user));
    }

    @GetMapping("/my")
    @PreAuthorize("hasAnyRole('FACULTY', 'HOD', 'ADMIN')")
    public ResponseEntity<List<CourseFeedback>> getMyFeedback() {
        User user = authService.getCurrentAuthenticatedUser();
        return ResponseEntity.ok(feedbackService.getFeedbackForUser(user));
    }

    @PostMapping("/{id}/respond")
    @PreAuthorize("hasAnyRole('FACULTY', 'HOD', 'ADMIN')")
    public ResponseEntity<CourseFeedback> respondFeedback(@PathVariable Long id, @RequestBody Map<String, String> body) {
        String responseText = body.get("response");
        return ResponseEntity.ok(feedbackService.respondToFeedback(id, responseText));
    }
}
