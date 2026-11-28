package com.sdmcet.ise.controller;

import com.sdmcet.ise.dto.JwtAuthResponse;
import com.sdmcet.ise.dto.LoginRequest;
import com.sdmcet.ise.model.Role;
import com.sdmcet.ise.model.User;
import com.sdmcet.ise.repository.FacultyProfileRepository;
import com.sdmcet.ise.repository.StudentProfileRepository;
import com.sdmcet.ise.service.AttendanceService;
import com.sdmcet.ise.service.AuthService;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.HashMap;
import java.util.Map;

@RestController
@RequestMapping("/auth")
@RequiredArgsConstructor
public class AuthController {

    private final AuthService authService;
    private final StudentProfileRepository studentProfileRepository;
    private final FacultyProfileRepository facultyProfileRepository;
    private final AttendanceService attendanceService;

    @PostMapping("/login")
    public ResponseEntity<JwtAuthResponse> login(@Valid @RequestBody LoginRequest loginRequest) {
        JwtAuthResponse response = authService.authenticateUser(loginRequest);
        return ResponseEntity.ok(response);
    }

    @GetMapping("/me")
    public ResponseEntity<Map<String, Object>> getCurrentUser() {
        User user = authService.getCurrentAuthenticatedUser();
        if (user == null) {
            return ResponseEntity.status(401).body(Map.of("error", "Not authenticated"));
        }

        Map<String, Object> response = new HashMap<>();
        response.put("id", user.getId());
        response.put("username", user.getUsername());
        response.put("fullName", user.getFullName());
        response.put("email", user.getEmail());
        response.put("phone", user.getPhone());
        response.put("role", user.getRole().name());

        if (user.getRole() == Role.ROLE_STUDENT) {
            studentProfileRepository.findByUserId(user.getId()).ifPresent(profile -> {
                response.put("usn", profile.getUsn());
                response.put("semester", profile.getSemester());
                response.put("section", profile.getSection());
                response.put("cgpa", profile.getCgpa());
                response.put("mentorName", profile.getMentorName());
            });
        } else if (user.getRole() == Role.ROLE_FACULTY || user.getRole() == Role.ROLE_HOD || user.getRole() == Role.ROLE_ADMIN) {
            response.put("facultyId", user.getUsername());
            response.put("assignedSubjects", attendanceService.getAssignedSubjectsForUser(user));
            facultyProfileRepository.findByUserId(user.getId()).ifPresent(profile -> {
                response.put("facultyId", profile.getEmployeeId());
                response.put("employeeId", profile.getEmployeeId());
                response.put("designation", profile.getDesignation());
                response.put("qualification", profile.getQualification());
                response.put("specialization", profile.getSpecialization());
                response.put("experience", profile.getExperience());
                response.put("areaOfExpertise", profile.getAreaOfExpertise());
                response.put("cabin", profile.getCabin());
                response.put("imageUrl", profile.getImageUrl());
            });
        }

        return ResponseEntity.ok(response);
    }
}
