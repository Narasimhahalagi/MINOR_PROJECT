package com.sdmcet.ise.model;

import jakarta.persistence.*;
import lombok.*;

import java.time.LocalDateTime;

@Entity
@Table(name = "cie_marks")
@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class CieMark {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false, length = 50)
    private String courseCode;

    @Column(length = 150)
    private String courseName;

    @Column(nullable = false, length = 30)
    private String studentUsn;

    private Integer semester;

    // Evaluated out of 20 marks each (strictly integer)
    private Integer ia1; // Max 20
    private Integer ia2; // Max 20
    private Integer ia3; // Max 20

    // IA-1 Sub-questions: Q1 Choice (1a+1b), Q2 Choice (2a+2b), Q3 Compulsory (3a+3b)
    @Column(name = "ia1_q1a")
    private Integer ia1Q1a;
    @Column(name = "ia1_q1b")
    private Integer ia1Q1b;
    @Column(name = "ia1_q2a")
    private Integer ia1Q2a;
    @Column(name = "ia1_q2b")
    private Integer ia1Q2b;
    @Column(name = "ia1_q3a")
    private Integer ia1Q3a;
    @Column(name = "ia1_q3b")
    private Integer ia1Q3b;

    // IA-2 Sub-questions
    @Column(name = "ia2_q1a")
    private Integer ia2Q1a;
    @Column(name = "ia2_q1b")
    private Integer ia2Q1b;
    @Column(name = "ia2_q2a")
    private Integer ia2Q2a;
    @Column(name = "ia2_q2b")
    private Integer ia2Q2b;
    @Column(name = "ia2_q3a")
    private Integer ia2Q3a;
    @Column(name = "ia2_q3b")
    private Integer ia2Q3b;

    // IA-3 Sub-questions
    @Column(name = "ia3_q1a")
    private Integer ia3Q1a;
    @Column(name = "ia3_q1b")
    private Integer ia3Q1b;
    @Column(name = "ia3_q2a")
    private Integer ia3Q2a;
    @Column(name = "ia3_q2b")
    private Integer ia3Q2b;
    @Column(name = "ia3_q3a")
    private Integer ia3Q3a;
    @Column(name = "ia3_q3b")
    private Integer ia3Q3b;

    // Best of 2 IAs (out of 40 marks)
    private Integer bestOfTwoIa; // Max 40

    // Course Total Assessment (CTA) evaluated out of 10 marks
    private Integer cta; // Max 10

    // Total CIE = Best of 2 IAs (out of 40) + CTA (out of 10) = 50 marks
    private Integer totalCie; // Max 50

    @Column(name = "updated_at")
    private LocalDateTime updatedAt;

    @PrePersist
    @PreUpdate
    protected void onUpdate() {
        this.updatedAt = LocalDateTime.now();
    }
}
