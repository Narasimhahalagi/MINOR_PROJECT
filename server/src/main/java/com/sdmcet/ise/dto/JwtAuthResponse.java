package com.sdmcet.ise.dto;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class JwtAuthResponse {
    private String token;
    private String type;
    private Long id;
    private String username;
    private String fullName;
    private String email;
    private String role;
    private String facultyId;
    private String designation;
    private String usn;
    private List<String> assignedSubjects;
}
