package com.sdmcet.ise.controller;

import com.sdmcet.ise.model.Resource;
import com.sdmcet.ise.model.User;
import com.sdmcet.ise.service.AuthService;
import com.sdmcet.ise.service.ResourceService;
import lombok.RequiredArgsConstructor;
import org.springframework.core.io.ByteArrayResource;
import org.springframework.http.ContentDisposition;
import org.springframework.http.HttpHeaders;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/resources")
@RequiredArgsConstructor
public class ResourceController {

    private final ResourceService resourceService;
    private final AuthService authService;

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
            @RequestParam(value = "file", required = false) MultipartFile file,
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
        return resourceService.loadResourceForDownload(fileName)
                .map(this::buildDownloadResponse)
                .orElseGet(() -> ResponseEntity.notFound().build());
    }

    @GetMapping("/file/{id}")
    public ResponseEntity<org.springframework.core.io.Resource> downloadFileById(@PathVariable Long id) {
        return resourceService.loadResourceByIdForDownload(id)
                .map(this::buildDownloadResponse)
                .orElseGet(() -> ResponseEntity.notFound().build());
    }

    private ResponseEntity<org.springframework.core.io.Resource> buildDownloadResponse(ResourceService.DownloadPayload payload) {
        ByteArrayResource resource = new ByteArrayResource(payload.data());
        MediaType mediaType;
        try {
            mediaType = MediaType.parseMediaType(payload.contentType());
        } catch (Exception ex) {
            mediaType = MediaType.APPLICATION_OCTET_STREAM;
        }

        String safeHeaderName = payload.fileName().replaceAll("[\\r\\n\"]", "_");
        ContentDisposition disposition = ContentDisposition.attachment()
                .filename(safeHeaderName, StandardCharsets.UTF_8)
                .build();

        return ResponseEntity.ok()
                .contentType(mediaType)
                .contentLength(payload.data().length)
                .header(HttpHeaders.CONTENT_DISPOSITION, disposition.toString())
                .body(resource);
    }

    @DeleteMapping("/{id}")
    @PreAuthorize("hasAnyRole('FACULTY', 'HOD', 'ADMIN')")
    public ResponseEntity<Map<String, String>> deleteResource(@PathVariable Long id) {
        resourceService.deleteResource(id);
        return ResponseEntity.ok(Map.of("message", "Resource deleted successfully"));
    }
}
