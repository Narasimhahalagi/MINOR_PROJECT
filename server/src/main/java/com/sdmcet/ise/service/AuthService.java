package com.sdmcet.ise.service;

import com.sdmcet.ise.dto.JwtAuthResponse;
import com.sdmcet.ise.dto.LoginRequest;
import com.sdmcet.ise.model.Role;
import com.sdmcet.ise.model.User;
import com.sdmcet.ise.repository.FacultyProfileRepository;
import com.sdmcet.ise.repository.StudentProfileRepository;
import com.sdmcet.ise.repository.UserRepository;
import com.sdmcet.ise.security.JwtTokenProvider;
import com.sdmcet.ise.security.UserPrincipal;
import lombok.RequiredArgsConstructor;
import org.springframework.security.authentication.AuthenticationManager;
import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;
import org.springframework.security.core.Authentication;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.security.core.userdetails.UsernameNotFoundException;
import org.springframework.stereotype.Service;

import java.util.Collections;
import java.util.List;

@Service
@RequiredArgsConstructor
public class AuthService {

    private final AuthenticationManager authenticationManager;
    private final JwtTokenProvider tokenProvider;
    private final UserRepository userRepository;
    private final FacultyProfileRepository facultyProfileRepository;
    private final StudentProfileRepository studentProfileRepository;
    private final AttendanceService attendanceService;

    public JwtAuthResponse authenticateUser(LoginRequest loginRequest) {
        String cleanUsername = loginRequest.getUsername() != null ? loginRequest.getUsername().trim() : "";
        String cleanPassword = loginRequest.getPassword() != null ? loginRequest.getPassword() : "";

        // Authenticate strictly with AuthenticationManager (DaoAuthenticationProvider + BCrypt)
        Authentication authentication = authenticationManager.authenticate(
                new UsernamePasswordAuthenticationToken(
                        cleanUsername,
                        cleanPassword
                )
        );

        SecurityContextHolder.getContext().setAuthentication(authentication);
        String jwt = tokenProvider.generateToken(authentication);

        UserPrincipal userPrincipal = (UserPrincipal) authentication.getPrincipal();
        User user = userRepository.findByUsernameIgnoreCase(userPrincipal.getUsername())
                .orElseGet(() -> userRepository.findById(userPrincipal.getId())
                        .orElseThrow(() -> new UsernameNotFoundException("User not found: " + userPrincipal.getUsername())));

        JwtAuthResponse.JwtAuthResponseBuilder builder = JwtAuthResponse.builder()
                .token(jwt)
                .type("Bearer")
                .id(user.getId())
                .username(user.getUsername())
                .fullName(user.getFullName())
                .email(user.getEmail())
                .role(user.getRole().name());

        if (user.getRole() == Role.ROLE_STUDENT) {
            studentProfileRepository.findByUserId(user.getId())
                    .ifPresent(sp -> builder.usn(sp.getUsn()));
            builder.assignedSubjects(Collections.emptyList());
        } else {
            facultyProfileRepository.findByUserId(user.getId()).ifPresentOrElse(fp -> {
                builder.facultyId(fp.getEmployeeId());
                builder.designation(fp.getDesignation());
            }, () -> builder.facultyId(user.getUsername()));
            List<String> subjects = attendanceService.getAssignedSubjectsForUser(user);
            builder.assignedSubjects(subjects);
        }

        return builder.build();
    }

    public User getCurrentAuthenticatedUser() {
        Authentication authentication = SecurityContextHolder.getContext().getAuthentication();
        if (authentication == null || !authentication.isAuthenticated() || "anonymousUser".equals(authentication.getPrincipal())) {
            return null;
        }

        UserPrincipal userPrincipal = (UserPrincipal) authentication.getPrincipal();
        return userRepository.findById(userPrincipal.getId())
                .orElseThrow(() -> new UsernameNotFoundException("User not found with id: " + userPrincipal.getId()));
    }
}
