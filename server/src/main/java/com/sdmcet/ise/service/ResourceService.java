package com.sdmcet.ise.service;

import com.sdmcet.ise.model.Resource;
import com.sdmcet.ise.model.User;
import com.sdmcet.ise.repository.ResourceRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.multipart.MultipartFile;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.List;
import java.util.Optional;
import java.util.UUID;

@Service
@RequiredArgsConstructor
@Slf4j
public class ResourceService {

    private final ResourceRepository resourceRepository;

    @Value("${app.upload.dir:./uploads}")
    private String uploadDir;

    public record DownloadPayload(byte[] data, String fileName, String contentType) {}

    @Transactional(readOnly = true)
    public List<Resource> getAllResources() {
        return resourceRepository.findAllByOrderByCreatedAtDesc();
    }

    @Transactional(readOnly = true)
    public List<Resource> getByCourseCode(String courseCode) {
        return resourceRepository.findByCourseCodeOrderByCreatedAtDesc(courseCode);
    }

    @Transactional(readOnly = true)
    public List<Resource> getBySemester(Integer semester) {
        return resourceRepository.findBySemesterOrderByCreatedAtDesc(semester);
    }

    @Transactional
    public Resource uploadResource(String title,
                                   String courseCode,
                                   String courseName,
                                   Integer semester,
                                   String moduleNumber,
                                   MultipartFile file,
                                   User user) throws IOException {

        if (file == null || file.isEmpty()) {
            throw new IllegalArgumentException("Please attach a valid non-empty document file (PDF, PPTX, DOCX).");
        }

        String cleanTitle = title != null ? title.trim() : "";
        if (cleanTitle.isEmpty()) {
            throw new IllegalArgumentException("Study material title is required.");
        }

        String rawName = file.getOriginalFilename();
        String originalFilename = (rawName != null && !rawName.isBlank())
                ? Paths.get(rawName).getFileName().toString()
                : "study_material.pdf";

        String fileType = "PDF";
        if (originalFilename.contains(".")) {
            fileType = originalFilename.substring(originalFilename.lastIndexOf(".") + 1).toUpperCase();
        }

        // Strict URL-safe filename so paths never break with spaces, #, ?, or %
        String sanitizedBase = originalFilename.replaceAll("[^A-Za-z0-9._-]", "_");
        if (sanitizedBase.isBlank()) {
            sanitizedBase = "study_material.pdf";
        }
        String storedFileName = UUID.randomUUID() + "_" + sanitizedBase;

        byte[] fileBytes = file.getBytes();
        long bytes = fileBytes.length;
        String fileSizeStr = bytes >= (1024 * 1024)
                ? String.format("%.1f MB", (double) bytes / (1024 * 1024))
                : String.format("%d KB", Math.max(1, bytes / 1024));

        String resolvedContentType = resolveContentType(originalFilename, file.getContentType());

        // Best-effort disk copy alongside primary database BLOB storage
        try {
            Path uploadPath = Paths.get(uploadDir).toAbsolutePath().normalize();
            if (!Files.exists(uploadPath)) {
                Files.createDirectories(uploadPath);
            }
            Path targetLocation = uploadPath.resolve(storedFileName).normalize();
            if (targetLocation.startsWith(uploadPath)) {
                Files.write(targetLocation, fileBytes);
            }
        } catch (Exception ex) {
            log.warn("Could not mirror uploaded file {} to local disk ({}); serving from DB storage.", storedFileName, ex.getMessage());
        }

        Resource resource = Resource.builder()
                .title(cleanTitle)
                .courseCode(courseCode != null ? courseCode.trim().toUpperCase() : "GENERAL")
                .courseName(courseName != null && !courseName.isBlank() ? courseName.trim() : courseCode)
                .semester(semester != null ? semester : 5)
                .moduleNumber(moduleNumber)
                .fileName(originalFilename)
                .storedFileName(storedFileName)
                .fileUrl("/api/resources/download/" + storedFileName)
                .contentType(resolvedContentType)
                .fileData(fileBytes)
                .fileType(fileType)
                .fileSize(fileSizeStr)
                .uploadedBy(user)
                .authorName(user != null ? user.getFullName() : "SDMCET ISE Faculty")
                .downloadsCount(0)
                .build();

        return resourceRepository.save(resource);
    }

    @Transactional
    public Optional<DownloadPayload> loadResourceForDownload(String requestedFileName) {
        if (requestedFileName == null || requestedFileName.isBlank()) {
            return Optional.empty();
        }
        String safeRequested = Paths.get(requestedFileName).getFileName().toString();

        // 1. Primary lookup from database storage (works across ephemeral container restarts)
        Optional<Resource> dbMatch = resourceRepository.findFirstByStoredFileName(safeRequested);
        if (dbMatch.isEmpty()) {
            // Legacy fallback by trailing URL segment
            String suffix = "/download/" + safeRequested;
            dbMatch = resourceRepository.findAllByOrderByCreatedAtDesc().stream()
                    .filter(r -> r.getFileUrl() != null && r.getFileUrl().endsWith(suffix))
                    .findFirst();
        }

        if (dbMatch.isPresent()) {
            Resource res = dbMatch.get();
            byte[] data = res.getFileData();
            if (data == null || data.length == 0) {
                data = readDiskFallback(safeRequested);
            }
            if (data != null && data.length > 0) {
                res.setDownloadsCount((res.getDownloadsCount() != null ? res.getDownloadsCount() : 0) + 1);
                resourceRepository.save(res);
                String outName = res.getFileName() != null && !res.getFileName().isBlank() ? res.getFileName() : safeRequested;
                String outType = res.getContentType() != null && !res.getContentType().isBlank()
                        ? res.getContentType()
                        : resolveContentType(outName, null);
                return Optional.of(new DownloadPayload(data, outName, outType));
            }
        }

        // 2. Direct disk fallback for orphaned uploads
        byte[] diskBytes = readDiskFallback(safeRequested);
        if (diskBytes != null && diskBytes.length > 0) {
            return Optional.of(new DownloadPayload(diskBytes, safeRequested, resolveContentType(safeRequested, null)));
        }

        return Optional.empty();
    }

    @Transactional
    public Optional<DownloadPayload> loadResourceByIdForDownload(Long id) {
        if (id == null) return Optional.empty();
        Optional<Resource> opt = resourceRepository.findById(id);
        if (opt.isEmpty()) return Optional.empty();

        Resource res = opt.get();
        byte[] data = res.getFileData();
        if ((data == null || data.length == 0) && res.getStoredFileName() != null) {
            data = readDiskFallback(res.getStoredFileName());
        }
        if (data == null || data.length == 0) {
            return Optional.empty();
        }

        res.setDownloadsCount((res.getDownloadsCount() != null ? res.getDownloadsCount() : 0) + 1);
        resourceRepository.save(res);

        String outName = res.getFileName() != null && !res.getFileName().isBlank() ? res.getFileName() : "material.pdf";
        String outType = res.getContentType() != null && !res.getContentType().isBlank()
                ? res.getContentType()
                : resolveContentType(outName, null);
        return Optional.of(new DownloadPayload(data, outName, outType));
    }

    private byte[] readDiskFallback(String fileName) {
        try {
            Path base = Paths.get(uploadDir).toAbsolutePath().normalize();
            Path filePath = base.resolve(fileName).normalize();
            if (filePath.startsWith(base) && Files.exists(filePath) && Files.isRegularFile(filePath)) {
                return Files.readAllBytes(filePath);
            }
        } catch (IOException ex) {
            log.warn("Failed disk read for {}: {}", fileName, ex.getMessage());
        }
        return null;
    }

    private String resolveContentType(String fileName, String rawContentType) {
        String lower = fileName != null ? fileName.toLowerCase() : "";
        if (lower.endsWith(".pdf")) return "application/pdf";
        if (lower.endsWith(".pptx")) return "application/vnd.openxmlformats-officedocument.presentationml.presentation";
        if (lower.endsWith(".ppt")) return "application/vnd.ms-powerpoint";
        if (lower.endsWith(".docx")) return "application/vnd.openxmlformats-officedocument.wordprocessingml.document";
        if (lower.endsWith(".doc")) return "application/msword";
        if (lower.endsWith(".txt")) return "text/plain";
        if (lower.endsWith(".png")) return "image/png";
        if (lower.endsWith(".jpg") || lower.endsWith(".jpeg")) return "image/jpeg";
        if (rawContentType != null && !rawContentType.isBlank()) return rawContentType;
        return "application/octet-stream";
    }

    @Transactional
    public void incrementDownloadCount(Long id) {
        resourceRepository.findById(id).ifPresent(res -> {
            res.setDownloadsCount(res.getDownloadsCount() + 1);
            resourceRepository.save(res);
        });
    }

    @Transactional
    public void deleteResource(Long id) {
        resourceRepository.findById(id).ifPresent(res -> {
            if (res.getStoredFileName() != null) {
                try {
                    Path base = Paths.get(uploadDir).toAbsolutePath().normalize();
                    Path filePath = base.resolve(res.getStoredFileName()).normalize();
                    if (filePath.startsWith(base)) {
                        Files.deleteIfExists(filePath);
                    }
                } catch (IOException ex) {
                    log.warn("Failed to remove file from disk during delete: {}", ex.getMessage());
                }
            }
            resourceRepository.delete(res);
        });
    }
}
