package com.sdmcet.ise.dto;

import jakarta.validation.constraints.NotBlank;
import lombok.Data;

@Data
public class AnnouncementRequest {

    @NotBlank(message = "Title is required")
    private String title;

    @NotBlank(message = "Content is required")
    private String content;

    private String category; // Academic, Examination, Placement, Event
    private String urgency;  // Normal, High, Urgent
    private String attachmentName;
    private String attachmentUrl;
}
