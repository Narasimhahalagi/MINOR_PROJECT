package com.sdmcet.ise.model;

import com.fasterxml.jackson.annotation.JsonIgnore;
import jakarta.persistence.*;
import lombok.*;
import org.hibernate.annotations.JdbcTypeCode;
import org.hibernate.type.SqlTypes;

import java.time.LocalDateTime;

@Entity
@Table(name = "resources")
@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class Resource {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false, length = 255)
    private String title;

    @Column(nullable = false, length = 50)
    private String courseCode;

    @Column(nullable = false, length = 150)
    private String courseName;

    @Column(nullable = false)
    private Integer semester;

    @Column(length = 100)
    private String moduleNumber;

    @Column(nullable = false, length = 255)
    private String fileName;

    @Column(length = 300)
    private String storedFileName;

    @Column(length = 500)
    private String fileUrl;

    @Column(length = 120)
    private String contentType;

    @JdbcTypeCode(SqlTypes.LONG32VARBINARY)
    @Basic(fetch = FetchType.LAZY)
    @JsonIgnore
    private byte[] fileData;

    @Column(length = 50)
    private String fileType; // PDF, PPTX, DOCX

    @Column(length = 50)
    private String fileSize;

    @JsonIgnore
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "uploaded_by_user_id")
    private User uploadedBy;

    @Column(length = 150)
    private String authorName;

    @Column(nullable = false)
    @Builder.Default
    private Integer downloadsCount = 0;

    @Column(name = "created_at")
    private LocalDateTime createdAt;

    @PrePersist
    protected void onCreate() {
        this.createdAt = LocalDateTime.now();
    }
}
