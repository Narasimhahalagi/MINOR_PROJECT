package com.sdmcet.ise.controller;

import com.sdmcet.ise.model.FacultyProfile;
import com.sdmcet.ise.model.StudentProfile;
import com.sdmcet.ise.repository.FacultyProfileRepository;
import com.sdmcet.ise.repository.StudentProfileRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/faculty")
@RequiredArgsConstructor
public class FacultyController {

    private final FacultyProfileRepository facultyProfileRepository;
    private final StudentProfileRepository studentProfileRepository;

    @GetMapping
    public ResponseEntity<List<Map<String, Object>>> getAllFaculty() {
        List<FacultyProfile> profiles = facultyProfileRepository.findAll();
        List<Map<String, Object>> result = new ArrayList<>();

        for (FacultyProfile fp : profiles) {
            Map<String, Object> map = new HashMap<>();
            map.put("id", fp.getId());
            map.put("name", fp.getUser() != null ? fp.getUser().getFullName() : "");
            map.put("email", fp.getUser() != null ? fp.getUser().getEmail() : "");
            map.put("phone", fp.getUser() != null ? fp.getUser().getPhone() : "");
            map.put("employeeId", fp.getEmployeeId());
            map.put("designation", fp.getDesignation());
            map.put("qualification", fp.getQualification());
            map.put("specialization", fp.getSpecialization());
            map.put("experience", fp.getExperience());
            map.put("areaOfExpertise", fp.getAreaOfExpertise());
            map.put("about", fp.getAbout());
            map.put("cabin", fp.getCabin());
            map.put("imageUrl", fp.getImageUrl());
            map.put("publicationsCount", fp.getPublicationsCount());
            result.add(map);
        }

        return ResponseEntity.ok(result);
    }

    @GetMapping("/students")
    public ResponseEntity<List<Map<String, Object>>> getStudents(
            @RequestParam(required = false) Integer semester,
            @RequestParam(required = false) String section,
            @RequestParam(required = false) String courseCode) {

        List<StudentProfile> list;
        if (semester != null && section != null) {
            list = studentProfileRepository.findBySemesterAndSection(semester, section);
        } else if (semester != null) {
            list = studentProfileRepository.findBySemester(semester);
        } else {
            list = studentProfileRepository.findAll();
        }

        // Elective course filtering (ADS vs HCI)
        if (courseCode != null && !courseCode.isBlank()) {
            String upper = courseCode.toUpperCase();
            if (upper.contains("22UISE521") || upper.contains("ADS")) {
                list = list.stream()
                        .filter(s -> "ADS".equalsIgnoreCase(s.getElectiveCourse()))
                        .toList();
            } else if (upper.contains("22UISE522") || upper.contains("HCI")) {
                list = list.stream()
                        .filter(s -> "HCI".equalsIgnoreCase(s.getElectiveCourse()))
                        .toList();
            }
        }

        List<Map<String, Object>> result = new ArrayList<>();
        for (StudentProfile sp : list) {
            Map<String, Object> map = new HashMap<>();
            map.put("id", sp.getId());
            map.put("usn", sp.getUsn());
            map.put("fullName", sp.getUser() != null ? sp.getUser().getFullName() : "");
            map.put("email", sp.getUser() != null ? sp.getUser().getEmail() : "");
            map.put("semester", sp.getSemester());
            map.put("section", sp.getSection());
            map.put("cgpa", sp.getCgpa());
            map.put("mentorName", sp.getMentorName());
            map.put("electiveCourse", sp.getElectiveCourse());
            map.put("electiveCode", sp.getElectiveCode());
            map.put("electiveTeacher", sp.getElectiveTeacher());
            result.add(map);
        }

        return ResponseEntity.ok(result);
    }
}
