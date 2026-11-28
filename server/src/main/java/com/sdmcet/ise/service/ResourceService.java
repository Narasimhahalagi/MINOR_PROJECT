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
import java.nio.file.StandardCopyOption;
import java.util.List;
import java.util.UUID;

@Service
@RequiredArgsConstructor
@Slf4j
public class ResourceService {

    private final ResourceRepository resourceRepository;

    @Value("${app.upload.dir:./uploads}")
    private String uploadDir;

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

        Path uploadPath = Paths.get(uploadDir);
        if (!Files.exists(uploadPath)) {
            Files.createDirectories(uploadPath);
        }

        String originalFilename = file != null && !file.isEmpty() ? file.getOriginalFilename() : "study_material.pdf";
        String fileType = "PDF";
        if (originalFilename != null && originalFilename.contains(".")) {
            fileType = originalFilename.substring(originalFilename.lastIndexOf(".") + 1).toUpperCase();
        }

        String storedFileName = UUID.randomUUID() + "_" + originalFilename;
        String fileSizeStr = "1.5 MB";

        if (file != null && !file.isEmpty()) {
            Path targetLocation = uploadPath.resolve(storedFileName);
            Files.copy(file.getInputStream(), targetLocation, StandardCopyOption.REPLACE_EXISTING);
            long bytes = file.getSize();
            fileSizeStr = bytes > (1024 * 1024)
                    ? String.format("%.1f MB", (double) bytes / (1024 * 1024))
                    : String.format("%d KB", bytes / 1024);
        }

        Resource resource = Resource.builder()
                .title(title)
                .courseCode(courseCode)
                .courseName(courseName != null ? courseName : courseCode)
                .semester(semester != null ? semester : 5)
                .moduleNumber(moduleNumber)
                .fileName(originalFilename)
                .fileUrl("/api/resources/download/" + storedFileName)
                .fileType(fileType)
                .fileSize(fileSizeStr)
                .uploadedBy(user)
                .authorName(user != null ? user.getFullName() : "SDMCET ISE Faculty")
                .downloadsCount(0)
                .build();

        return resourceRepository.save(resource);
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
        resourceRepository.deleteById(id);
    }
}
