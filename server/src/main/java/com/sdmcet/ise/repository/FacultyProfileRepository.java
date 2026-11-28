package com.sdmcet.ise.repository;

import com.sdmcet.ise.model.FacultyProfile;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.Optional;

@Repository
public interface FacultyProfileRepository extends JpaRepository<FacultyProfile, Long> {
    Optional<FacultyProfile> findByUserId(Long userId);
    Optional<FacultyProfile> findByEmployeeId(String employeeId);
    Optional<FacultyProfile> findByEmployeeIdIgnoreCase(String employeeId);
}
