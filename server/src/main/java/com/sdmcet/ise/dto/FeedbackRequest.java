package com.sdmcet.ise.dto;

import jakarta.validation.constraints.Max;
import jakarta.validation.constraints.Min;
import jakarta.validation.constraints.NotBlank;
import lombok.Data;

@Data
public class FeedbackRequest {

    @NotBlank(message = "Course code is required")
    private String courseCode;

    private String facultyName;
    private String facultyUsername;
    private Integer studentSemester;

    @Min(1) @Max(5)
    private Integer contentRating;

    @Min(1) @Max(5)
    private Integer deliveryRating;

    @Min(1) @Max(5)
    private Integer labRating;

    private String comments;
}
