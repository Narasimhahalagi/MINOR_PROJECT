package com.sdmcet.ise.repository;

import com.sdmcet.ise.model.StudentProfile;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;
import java.util.Optional;

@Repository
public interface StudentProfileRepository extends JpaRepository<StudentProfile, Long> {
    Optional<StudentProfile> findByUsn(String usn);
    Optional<StudentProfile> findByUserId(Long userId);
    List<StudentProfile> findBySemester(Integer semester);
    List<StudentProfile> findBySemesterAndSection(Integer semester, String section);
    List<StudentProfile> findBySemesterAndSectionAndElectiveCourseIgnoreCase(Integer semester, String section, String electiveCourse);
    List<StudentProfile> findByElectiveCourseIgnoreCase(String electiveCourse);
}
