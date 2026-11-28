package com.sdmcet.ise.controller;

import com.sdmcet.ise.model.Resource;
import com.sdmcet.ise.model.User;
import com.sdmcet.ise.service.AuthService;
import com.sdmcet.ise.service.ResourceService;
import lombok.RequiredArgsConstructor;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.core.io.FileSystemResource;
import org.springframework.http.HttpHeaders;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.io.File;
import java.io.IOException;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/resources")
@RequiredArgsConstructor
public class ResourceController {

    private final ResourceService resourceService;
    private final AuthService authService;

    @Value("${app.upload.dir:./uploads}")
    private String uploadDir;

    @GetMapping
    public ResponseEntity<List<Resource>> getResources(
            @RequestParam(required = false) Integer semester,
            @RequestParam(required = false) String courseCode) {
        if (courseCode != null && !courseCode.isEmpty()) {
            return ResponseEntity.ok(resourceService.getByCourseCode(courseCode));
        } else if (semester != null) {
            return ResponseEntity.ok(resourceService.getBySemester(semester));
        }
        return ResponseEntity.ok(resourceService.getAllResources());
    }

    @PostMapping(value = "/upload", consumes = MediaType.MULTIPART_FORM_DATA_VALUE)
    @PreAuthorize("hasAnyRole('FACULTY', 'HOD', 'ADMIN')")
    public ResponseEntity<Resource> uploadResource(
            @RequestParam("file") MultipartFile file,
            @RequestParam("title") String title,
            @RequestParam("courseCode") String courseCode,
            @RequestParam(value = "courseName", required = false) String courseName,
            @RequestParam(value = "semester", required = false) Integer semester,
            @RequestParam(value = "moduleNumber", required = false) String moduleNumber) throws IOException {

        User user = authService.getCurrentAuthenticatedUser();
        Resource resource = resourceService.uploadResource(
                title, courseCode, courseName, semester, moduleNumber, file, user);

        return ResponseEntity.ok(resource);
    }

    @GetMapping("/download/{fileName:.+}")
    public ResponseEntity<org.springframework.core.io.Resource> downloadFile(@PathVariable String fileName) {
        Path filePath = Paths.get(uploadDir).resolve(fileName).normalize();
        File file = filePath.toFile();

        if (!file.exists()) {
            return ResponseEntity.notFound().build();
        }

        FileSystemResource resource = new FileSystemResource(file);
        return ResponseEntity.ok()
                .contentType(MediaType.APPLICATION_OCTET_STREAM)
                .header(HttpHeaders.CONTENT_DISPOSITION, "attachment; filename=\"" + file.getName() + "\"")
                .body(resource);
    }

    @DeleteMapping("/{id}")
    @PreAuthorize("hasAnyRole('FACULTY', 'HOD', 'ADMIN')")
    public ResponseEntity<Map<String, String>> deleteResource(@PathVariable Long id) {
        resourceService.deleteResource(id);
        return ResponseEntity.ok(Map.of("message", "Resource deleted successfully"));
    }
}
