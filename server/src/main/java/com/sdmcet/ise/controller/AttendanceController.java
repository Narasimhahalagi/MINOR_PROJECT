package com.sdmcet.ise.controller;

import com.sdmcet.ise.dto.AttendanceMarkRequest;
import com.sdmcet.ise.model.AttendanceRecord;
import com.sdmcet.ise.model.User;
import com.sdmcet.ise.service.AttendanceService;
import com.sdmcet.ise.service.AuthService;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/attendance")
@RequiredArgsConstructor
public class AttendanceController {

    private final AttendanceService attendanceService;
    private final AuthService authService;

    @PostMapping("/mark")
    @PreAuthorize("hasAnyRole('FACULTY', 'HOD', 'ADMIN')")
    public ResponseEntity<Map<String, Object>> markAttendance(@Valid @RequestBody AttendanceMarkRequest request) {
        User user = authService.getCurrentAuthenticatedUser();
        List<AttendanceRecord> savedRecords = attendanceService.markAttendance(request, user);
        return ResponseEntity.ok(Map.of(
                "message", "Attendance marked successfully",
                "count", savedRecords.size()
        ));
    }

    @GetMapping("/student/{usn}")
    public ResponseEntity<Map<String, Object>> getStudentAttendance(@PathVariable String usn) {
        Map<String, Object> summary = attendanceService.getStudentAttendanceSummary(usn);
        return ResponseEntity.ok(summary);
    }

    @GetMapping("/course/{courseCode}")
    @PreAuthorize("hasAnyRole('FACULTY', 'HOD', 'ADMIN')")
    public ResponseEntity<Map<String, Object>> getCourseAttendanceOverview(@PathVariable String courseCode) {
        User user = authService.getCurrentAuthenticatedUser();
        Map<String, Object> overview = attendanceService.getCourseAttendanceOverview(courseCode, user);
        return ResponseEntity.ok(overview);
    }
}
