package com.sdmcet.ise.controller;

import com.sdmcet.ise.dto.AnnouncementRequest;
import com.sdmcet.ise.model.Announcement;
import com.sdmcet.ise.model.User;
import com.sdmcet.ise.service.AnnouncementService;
import com.sdmcet.ise.service.AuthService;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/announcements")
@RequiredArgsConstructor
public class AnnouncementController {

    private final AnnouncementService announcementService;
    private final AuthService authService;

    @GetMapping
    public ResponseEntity<List<Announcement>> getAnnouncements(@RequestParam(required = false) String category) {
        if (category != null && !category.isEmpty()) {
            return ResponseEntity.ok(announcementService.getByCategory(category));
        }
        return ResponseEntity.ok(announcementService.getAllAnnouncements());
    }

    @PostMapping
    @PreAuthorize("hasAnyRole('FACULTY', 'HOD', 'ADMIN')")
    public ResponseEntity<Announcement> createAnnouncement(@Valid @RequestBody AnnouncementRequest request) {
        User user = authService.getCurrentAuthenticatedUser();
        Announcement created = announcementService.createAnnouncement(request, user);
        return ResponseEntity.ok(created);
    }

    @DeleteMapping("/{id}")
    @PreAuthorize("hasAnyRole('FACULTY', 'HOD', 'ADMIN')")
    public ResponseEntity<Map<String, String>> deleteAnnouncement(@PathVariable Long id) {
        announcementService.deleteAnnouncement(id);
        return ResponseEntity.ok(Map.of("message", "Announcement deleted successfully"));
    }
}
