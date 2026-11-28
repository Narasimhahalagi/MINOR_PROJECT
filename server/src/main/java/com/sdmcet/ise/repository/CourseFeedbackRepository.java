package com.sdmcet.ise.repository;

import com.sdmcet.ise.model.CourseFeedback;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface CourseFeedbackRepository extends JpaRepository<CourseFeedback, Long> {
    List<CourseFeedback> findByCourseCode(String courseCode);
    List<CourseFeedback> findByFacultyUsernameIgnoreCaseOrderByCreatedAtDesc(String facultyUsername);
    List<CourseFeedback> findAllByOrderByCreatedAtDesc();
}
