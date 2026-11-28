package com.sdmcet.ise.model;

import com.fasterxml.jackson.annotation.JsonIgnore;
import com.fasterxml.jackson.annotation.JsonProperty;
import jakarta.persistence.*;
import lombok.*;

import java.time.LocalDate;
import java.time.LocalDateTime;

@Entity
@Table(name = "attendance_records")
@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class AttendanceRecord {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false, length = 50)
    private String courseCode;

    @Column(length = 150)
    private String courseName;

    @Column(nullable = false, length = 30)
    private String studentUsn;

    @Column(nullable = false)
    private LocalDate sessionDate;

    @Column(length = 50)
    private String hourPeriod; // e.g. "Hour 1 (09:00 - 10:00 AM)"

    @Column(name = "is_present", nullable = false)
    @JsonProperty("isPresent")
    private boolean isPresent;

    @JsonIgnore
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "marked_by_user_id")
    private User markedBy;

    @Column(name = "created_at")
    private LocalDateTime createdAt;

    public boolean isPresent() {
        return this.isPresent;
    }

    public void setPresent(boolean present) {
        this.isPresent = present;
    }

    @JsonProperty("present")
    public boolean getPresent() {
        return this.isPresent;
    }

    @JsonProperty("status")
    public String getStatus() {
        return this.isPresent ? "PRESENT" : "ABSENT";
    }

    @PrePersist
    protected void onCreate() {
        this.createdAt = LocalDateTime.now();
    }
}
