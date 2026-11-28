package com.sdmcet.ise.model;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import jakarta.persistence.*;
import lombok.*;

@Entity
@Table(name = "faculty_profiles")
@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class FacultyProfile {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @OneToOne(fetch = FetchType.EAGER)
    @JoinColumn(name = "user_id", nullable = false, unique = true)
    @JsonIgnoreProperties({"hibernateLazyInitializer", "handler"})
    private User user;

    @Column(length = 50)
    private String employeeId;

    @Column(nullable = false, length = 150)
    private String designation;

    @Column(length = 150)
    private String qualification;

    @Column(length = 255)
    private String specialization;

    @Column(length = 100)
    private String experience;

    @Column(length = 255)
    private String areaOfExpertise;

    @Column(columnDefinition = "TEXT")
    private String about;

    @Column(length = 100)
    private String cabin;

    @Column(length = 500)
    private String imageUrl;

    @Builder.Default
    private Integer publicationsCount = 0;
}
