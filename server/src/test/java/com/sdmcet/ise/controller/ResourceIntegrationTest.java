package com.sdmcet.ise.controller;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.sdmcet.ise.model.User;
import com.sdmcet.ise.repository.UserRepository;
import com.sdmcet.ise.security.JwtTokenProvider;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.http.MediaType;
import org.springframework.mock.web.MockMultipartFile;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.MvcResult;

import java.nio.charset.StandardCharsets;

import static org.hamcrest.Matchers.*;
import static org.junit.jupiter.api.Assertions.*;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.*;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;

@SpringBootTest
@AutoConfigureMockMvc
public class ResourceIntegrationTest {

    @Autowired
    private MockMvc mockMvc;

    @Autowired
    private ObjectMapper objectMapper;

    @Autowired
    private UserRepository userRepository;

    @Autowired
    private JwtTokenProvider jwtTokenProvider;

    private String facultyToken;
    private String studentToken;

    @BeforeEach
    void setUp() {
        User dixit = userRepository.findByUsernameIgnoreCase("anita").orElseThrow();
        facultyToken = jwtTokenProvider.generateTokenForUser(dixit.getUsername(), dixit.getId(), dixit.getRole().name());

        User student = userRepository.findByUsernameIgnoreCase("2SD24IS001").orElseThrow();
        studentToken = jwtTokenProvider.generateTokenForUser(student.getUsername(), student.getId(), student.getRole().name());
    }

    @Test
    void testUploadDownloadListAndDeleteRealNotes() throws Exception {
        byte[] samplePdfBytes = "%PDF-1.4\n1 0 obj\n<< /Type /Catalog >>\nendobj\n%%EOF\n".getBytes(StandardCharsets.UTF_8);
        MockMultipartFile file = new MockMultipartFile(
                "file",
                "DBMS Module 1 (Notes) #2.pdf",
                MediaType.APPLICATION_PDF_VALUE,
                samplePdfBytes
        );

        // 1. Faculty uploads study material with special characters in filename
        MvcResult uploadResult = mockMvc.perform(multipart("/resources/upload")
                        .file(file)
                        .param("title", "DBMS Normalization Notes")
                        .param("courseCode", "22UISC502")
                        .param("courseName", "Database Management System")
                        .param("semester", "5")
                        .param("moduleNumber", "Module 1")
                        .header("Authorization", "Bearer " + facultyToken))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.title", is("DBMS Normalization Notes")))
                .andExpect(jsonPath("$.courseCode", is("22UISC502")))
                .andExpect(jsonPath("$.fileName", is("DBMS Module 1 (Notes) #2.pdf")))
                .andExpect(jsonPath("$.fileUrl", startsWith("/api/resources/download/")))
                .andExpect(jsonPath("$.fileData").doesNotExist())
                .andReturn();

        JsonNode uploadedJson = objectMapper.readTree(uploadResult.getResponse().getContentAsString());
        long resourceId = uploadedJson.get("id").asLong();
        String fileUrl = uploadedJson.get("fileUrl").asText();
        String controllerPath = fileUrl.replaceFirst("^/api", "");

        assertFalse(controllerPath.contains(" "), "Download URL must be sanitized with no spaces");
        assertFalse(controllerPath.contains("#"), "Download URL must be sanitized with no # character");

        // 2. Student lists semester 5 notes
        mockMvc.perform(get("/resources?semester=5")
                        .header("Authorization", "Bearer " + studentToken))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$[?(@.id==" + resourceId + ")].title", hasItem("DBMS Normalization Notes")))
                .andExpect(jsonPath("$[?(@.id==" + resourceId + ")].fileData").isEmpty());

        // 3. Student downloads via fileUrl (and ID endpoint) -> must return 200 OK + exact bytes
        MvcResult downloadRes = mockMvc.perform(get(controllerPath))
                .andExpect(status().isOk())
                .andExpect(content().contentType(MediaType.APPLICATION_PDF))
                .andExpect(header().string("Content-Disposition", containsString("attachment")))
                .andReturn();
        assertArrayEquals(samplePdfBytes, downloadRes.getResponse().getContentAsByteArray());

        MvcResult downloadByIdRes = mockMvc.perform(get("/resources/file/" + resourceId))
                .andExpect(status().isOk())
                .andReturn();
        assertArrayEquals(samplePdfBytes, downloadByIdRes.getResponse().getContentAsByteArray());

        // 4. Clean up (delete resource) -> download must then return 404
        mockMvc.perform(delete("/resources/" + resourceId)
                        .header("Authorization", "Bearer " + facultyToken))
                .andExpect(status().isOk());

        mockMvc.perform(get(controllerPath))
                .andExpect(status().isNotFound());
    }

    @Test
    void testRejectEmptyUploadAndStudentUpload() throws Exception {
        MockMultipartFile emptyFile = new MockMultipartFile("file", "empty.pdf", MediaType.APPLICATION_PDF_VALUE, new byte[0]);

        // Empty file rejected with 400
        mockMvc.perform(multipart("/resources/upload")
                        .file(emptyFile)
                        .param("title", "Empty Note")
                        .param("courseCode", "22UISC502")
                        .header("Authorization", "Bearer " + facultyToken))
                .andExpect(status().isBadRequest());

        // Student upload blocked with 403
        MockMultipartFile validFile = new MockMultipartFile("file", "note.pdf", MediaType.APPLICATION_PDF_VALUE, "hello".getBytes());
        mockMvc.perform(multipart("/resources/upload")
                        .file(validFile)
                        .param("title", "Student Upload")
                        .param("courseCode", "22UISC502")
                        .header("Authorization", "Bearer " + studentToken))
                .andExpect(status().isForbidden());
    }
}
