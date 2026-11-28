package com.sdmcet.ise.model;

import jakarta.persistence.*;
import lombok.*;

import java.time.LocalDateTime;

@Entity
@Table(name = "course_feedback")
@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class CourseFeedback {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false, length = 50)
    private String courseCode;

    @Column(length = 150)
    private String facultyName;

    @Column(name = "faculty_username", length = 50)
    private String facultyUsername;

    private Integer studentSemester;

    private Integer contentRating; // 1 to 5
    private Integer deliveryRating; // 1 to 5
    private Integer labRating; // 1 to 5

    @Column(columnDefinition = "TEXT")
    private String comments;

    @Column(length = 255)
    private String facultyResponse;

    @Column(name = "created_at")
    private LocalDateTime createdAt;

    @PrePersist
    protected void onCreate() {
        this.createdAt = LocalDateTime.now();
    }
}
