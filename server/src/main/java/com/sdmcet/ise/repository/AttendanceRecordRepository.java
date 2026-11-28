package com.sdmcet.ise.repository;

import com.sdmcet.ise.model.AttendanceRecord;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.time.LocalDate;
import java.util.List;
import java.util.Optional;

@Repository
public interface AttendanceRecordRepository extends JpaRepository<AttendanceRecord, Long> {
    List<AttendanceRecord> findByStudentUsn(String studentUsn);
    List<AttendanceRecord> findByStudentUsnIgnoreCase(String studentUsn);
    List<AttendanceRecord> findByCourseCode(String courseCode);
    List<AttendanceRecord> findByCourseCodeIgnoreCase(String courseCode);
    List<AttendanceRecord> findByCourseCodeAndSessionDate(String courseCode, LocalDate sessionDate);

    Optional<AttendanceRecord> findByStudentUsnIgnoreCaseAndCourseCodeIgnoreCaseAndSessionDateAndHourPeriod(
            String studentUsn, String courseCode, LocalDate sessionDate, String hourPeriod);
}
