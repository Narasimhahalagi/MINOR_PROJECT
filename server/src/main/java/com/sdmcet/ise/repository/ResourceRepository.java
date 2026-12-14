package com.sdmcet.ise.repository;

import com.sdmcet.ise.model.Resource;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;
import java.util.Optional;

@Repository
public interface ResourceRepository extends JpaRepository<Resource, Long> {
    List<Resource> findBySemesterOrderByCreatedAtDesc(Integer semester);
    List<Resource> findByCourseCodeOrderByCreatedAtDesc(String courseCode);
    List<Resource> findAllByOrderByCreatedAtDesc();
    Optional<Resource> findFirstByStoredFileName(String storedFileName);
}
