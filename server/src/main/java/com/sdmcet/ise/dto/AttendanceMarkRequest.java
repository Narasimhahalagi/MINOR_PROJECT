package com.sdmcet.ise.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import com.fasterxml.jackson.annotation.JsonSetter;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotEmpty;
import lombok.Data;

import java.time.LocalDate;
import java.util.List;

@Data
public class AttendanceMarkRequest {

    @NotBlank(message = "Course code is required")
    private String courseCode;

    private String courseName;
    private LocalDate sessionDate;
    private String hourPeriod;

    @NotEmpty(message = "Student records list cannot be empty")
    private List<StudentAttendanceItem> studentRecords;

    @Data
    public static class StudentAttendanceItem {
        private String usn;

        @JsonProperty("isPresent")
        private Boolean isPresent;

        private Boolean present;
        private String status;

        @JsonSetter("isPresent")
        public void setIsPresent(Boolean isPresent) {
            this.isPresent = isPresent;
        }

        @JsonSetter("present")
        public void setPresent(Boolean present) {
            this.present = present;
            if (this.isPresent == null) {
                this.isPresent = present;
            }
        }

        @JsonSetter("status")
        public void setStatus(String status) {
            this.status = status;
            if (this.isPresent == null && status != null) {
                this.isPresent = "PRESENT".equalsIgnoreCase(status.trim()) || "P".equalsIgnoreCase(status.trim());
            }
        }

        public boolean isPresent() {
            if (isPresent != null) return isPresent;
            if (present != null) return present;
            if (status != null) return "PRESENT".equalsIgnoreCase(status.trim()) || "P".equalsIgnoreCase(status.trim());
            return false;
        }
    }
}
