package com.sdmcet.ise.controller;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.sdmcet.ise.model.User;
import com.sdmcet.ise.repository.CourseFeedbackRepository;
import com.sdmcet.ise.repository.UserRepository;
import com.sdmcet.ise.security.JwtTokenProvider;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.MvcResult;

import static org.hamcrest.Matchers.*;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.*;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;

@SpringBootTest
@AutoConfigureMockMvc
public class PortalWorkflowIntegrationTest {

    @Autowired
    private MockMvc mockMvc;

    @Autowired
    private ObjectMapper objectMapper;

    @Autowired
    private UserRepository userRepository;

    @Autowired
    private CourseFeedbackRepository feedbackRepository;

    @Autowired
    private JwtTokenProvider jwtTokenProvider;

    private String hodToken;
    private String facultyAdToken;
    private String facultyTshToken;
    private String studentToken;

    @BeforeEach
    void setUp() {
        User hod = userRepository.findByUsernameIgnoreCase("jagadeesh").orElseThrow();
        hodToken = jwtTokenProvider.generateTokenForUser(hod.getUsername(), hod.getId(), hod.getRole().name());

        User ad = userRepository.findByUsernameIgnoreCase("anita").orElseThrow();
        facultyAdToken = jwtTokenProvider.generateTokenForUser(ad.getUsername(), ad.getId(), ad.getRole().name());

        User tsh = userRepository.findByUsernameIgnoreCase("tanweer").orElseThrow();
        facultyTshToken = jwtTokenProvider.generateTokenForUser(tsh.getUsername(), tsh.getId(), tsh.getRole().name());

        User student = userRepository.findByUsernameIgnoreCase("2SD24IS001").orElseThrow();
        studentToken = jwtTokenProvider.generateTokenForUser(student.getUsername(), student.getId(), student.getRole().name());
    }

    @Test
    void testAnnouncementLifecycleAndCleanup() throws Exception {
        String noticeJson = """
            {
              "title": "IA-2 Timetable Notice",
              "content": "IA-2 begins next week for 5th Semester ISE.",
              "category": "Examination",
              "urgency": "High"
            }
            """;

        MvcResult createRes = mockMvc.perform(post("/announcements")
                        .header("Authorization", "Bearer " + hodToken)
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(noticeJson))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.title", is("IA-2 Timetable Notice")))
                .andReturn();

        long id = objectMapper.readTree(createRes.getResponse().getContentAsString()).get("id").asLong();

        mockMvc.perform(get("/announcements"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$[?(@.id==" + id + ")].title", hasItem("IA-2 Timetable Notice")));

        mockMvc.perform(delete("/announcements/" + id)
                        .header("Authorization", "Bearer " + hodToken))
                .andExpect(status().isOk());
    }

    @Test
    void testFeedbackRbacAndReplyValidation() throws Exception {
        String fbJson = """
            {
              "courseCode": "22UISC502",
              "facultyName": "Dr. Anita Dixit",
              "facultyUsername": "anita",
              "studentSemester": 5,
              "contentRating": 5,
              "deliveryRating": 5,
              "labRating": 4,
              "comments": "Very clear SQL joins explanation."
            }
            """;

        MvcResult submitRes = mockMvc.perform(post("/feedback/submit")
                        .header("Authorization", "Bearer " + studentToken)
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(fbJson))
                .andExpect(status().isOk())
                .andReturn();

        long fbId = objectMapper.readTree(submitRes.getResponse().getContentAsString()).get("id").asLong();

        try {
            // Dr. Anita Dixit sees her feedback; Prof. Tanweer does not
            mockMvc.perform(get("/feedback/all")
                            .header("Authorization", "Bearer " + facultyAdToken))
                    .andExpect(status().isOk())
                    .andExpect(jsonPath("$[?(@.id==" + fbId + ")].courseCode", hasItem("22UISC502")));

            mockMvc.perform(get("/feedback/all")
                            .header("Authorization", "Bearer " + facultyTshToken))
                    .andExpect(status().isOk())
                    .andExpect(jsonPath("$[?(@.id==" + fbId + ")]").isEmpty());

            // Blank reply rejected cleanly with 400
            mockMvc.perform(post("/feedback/" + fbId + "/respond")
                            .header("Authorization", "Bearer " + facultyAdToken)
                            .contentType(MediaType.APPLICATION_JSON)
                            .content("{\"response\": \"   \"}"))
                    .andExpect(status().isBadRequest());

            // Valid reply saved
            mockMvc.perform(post("/feedback/" + fbId + "/respond")
                            .header("Authorization", "Bearer " + facultyAdToken)
                            .contentType(MediaType.APPLICATION_JSON)
                            .content("{\"response\": \"Thank you for the feedback!\"}"))
                    .andExpect(status().isOk())
                    .andExpect(jsonPath("$.facultyResponse", is("Thank you for the feedback!")));
        } finally {
            feedbackRepository.deleteById(fbId);
        }
    }
}
