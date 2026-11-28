package com.sdmcet.ise.model;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import jakarta.persistence.*;
import lombok.*;

@Entity
@Table(name = "student_profiles")
@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class StudentProfile {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @OneToOne(fetch = FetchType.EAGER)
    @JoinColumn(name = "user_id", nullable = false, unique = true)
    @JsonIgnoreProperties({"hibernateLazyInitializer", "handler"})
    private User user;

    @Column(nullable = false, unique = true, length = 30)
    private String usn;

    @Column(nullable = false)
    private Integer semester;

    @Column(length = 10)
    private String section;

    private Double cgpa;

    @Column(length = 150)
    private String mentorName;

    @Column(length = 50)
    private String electiveCourse; // "ADS" or "HCI"

    @Column(length = 50)
    private String electiveCode; // "22UISE521" or "22UISE522"

    @Column(length = 150)
    private String electiveTeacher; // "Prof. Arati S. Nayak" or "Dr. Varsha S Jadhav"
}
