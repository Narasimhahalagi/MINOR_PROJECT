package com.sdmcet.ise.repository;

import com.sdmcet.ise.model.CieMark;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;
import java.util.Optional;

@Repository
public interface CieMarkRepository extends JpaRepository<CieMark, Long> {
    List<CieMark> findByStudentUsn(String studentUsn);
    List<CieMark> findByStudentUsnIgnoreCase(String studentUsn);
    List<CieMark> findByCourseCode(String courseCode);
    List<CieMark> findByCourseCodeIgnoreCase(String courseCode);
    Optional<CieMark> findByCourseCodeAndStudentUsn(String courseCode, String studentUsn);
    Optional<CieMark> findByCourseCodeIgnoreCaseAndStudentUsnIgnoreCase(String courseCode, String studentUsn);
    List<CieMark> findBySemester(Integer semester);
}
