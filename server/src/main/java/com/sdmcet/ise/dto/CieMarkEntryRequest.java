package com.sdmcet.ise.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotEmpty;
import lombok.Data;

import java.util.List;

@Data
public class CieMarkEntryRequest {

    @NotBlank(message = "Course code is required")
    private String courseCode;

    private String courseName;
    private Integer semester;
    private String assessmentType; // "IA1", "IA2", "IA3", "Assignment", "LabQuiz"

    @NotEmpty(message = "Student scores list cannot be empty")
    private List<StudentMarkItem> studentScores;

    @Data
    public static class StudentMarkItem {
        private String usn;
        private Double score;

        // Sub-question integer marks (0-5 each)
        private Integer q1a;
        private Integer q1b;
        private Integer q2a;
        private Integer q2b;
        private Integer q3a;
        private Integer q3b;
    }
}
