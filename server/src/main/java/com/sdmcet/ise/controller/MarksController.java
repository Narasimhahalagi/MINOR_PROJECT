package com.sdmcet.ise.controller;

import com.sdmcet.ise.dto.CieMarkEntryRequest;
import com.sdmcet.ise.model.CieMark;
import com.sdmcet.ise.model.User;
import com.sdmcet.ise.service.AuthService;
import com.sdmcet.ise.service.MarksService;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/marks")
@RequiredArgsConstructor
public class MarksController {

    private final MarksService marksService;
    private final AuthService authService;

    @PostMapping("/entry")
    @PreAuthorize("hasAnyRole('FACULTY', 'HOD', 'ADMIN')")
    public ResponseEntity<Map<String, Object>> saveMarks(@Valid @RequestBody CieMarkEntryRequest request) {
        User user = authService.getCurrentAuthenticatedUser();
        List<CieMark> updated = marksService.saveOrUpdateMarks(request, user);
        return ResponseEntity.ok(Map.of(
                "message", "CIE Marks saved successfully",
                "count", updated.size()
        ));
    }

    @GetMapping("/student/{usn}")
    public ResponseEntity<List<CieMark>> getStudentMarks(@PathVariable String usn) {
        return ResponseEntity.ok(marksService.getStudentMarks(usn));
    }

    @GetMapping("/course/{courseCode}")
    @PreAuthorize("hasAnyRole('FACULTY', 'HOD', 'ADMIN')")
    public ResponseEntity<List<CieMark>> getCourseMarks(@PathVariable String courseCode) {
        User user = authService.getCurrentAuthenticatedUser();
        return ResponseEntity.ok(marksService.getCourseMarks(courseCode, user));
    }
}
