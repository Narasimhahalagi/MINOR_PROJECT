package com.sdmcet.ise.controller;

import com.sdmcet.ise.model.User;
import com.sdmcet.ise.repository.UserRepository;
import com.sdmcet.ise.security.JwtTokenProvider;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;

import static org.hamcrest.Matchers.*;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

@SpringBootTest
@AutoConfigureMockMvc
public class MarksIntegrationTest {

    @Autowired
    private MockMvc mockMvc;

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
    void testSaveQuestionWiseMarksAndCtaAndFetchAsStudent() throws Exception {
        // Faculty enters IA3 sub-questions: Q1 = 4+5 = 9, Q2 = 3+4 = 7, Q3 = 5+4 = 9 -> Max(9,7) + 9 = 18
        String ia3Payload = """
            {
              "courseCode": "22uisc502",
              "courseName": "Database Management System",
              "semester": 5,
              "assessmentType": "IA3",
              "studentScores": [
                {
                  "usn": "2sd24is001",
                  "score": 18,
                  "q1a": 4, "q1b": 5,
                  "q2a": 3, "q2b": 4,
                  "q3a": 5, "q3b": 4
                }
              ]
            }
            """;

        mockMvc.perform(post("/marks/entry")
                        .header("Authorization", "Bearer " + facultyToken)
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(ia3Payload))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.message", containsString("CIE Marks saved successfully")))
                .andExpect(jsonPath("$.count", is(1)));

        // Faculty updates CTA = 7 (even if legacy q1a..q3b fields are present, CTA must save 7, not 10!)
        String ctaPayload = """
            {
              "courseCode": "22UISC502",
              "semester": 5,
              "assessmentType": "CTA",
              "studentScores": [
                {
                  "usn": "2SD24IS001",
                  "score": 7,
                  "q1a": 4, "q1b": 4, "q2a": 4, "q2b": 4, "q3a": 4, "q3b": 4
                }
              ]
            }
            """;

        mockMvc.perform(post("/marks/entry")
                        .header("Authorization", "Bearer " + facultyToken)
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(ctaPayload))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.count", is(1)));

        // Student fetches updated marks and sees IA3 = 18, CTA = 7
        mockMvc.perform(get("/marks/student/2sd24is001")
                        .header("Authorization", "Bearer " + studentToken))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$[?(@.courseCode=='22UISC502')].ia3", hasItem(18)))
                .andExpect(jsonPath("$[?(@.courseCode=='22UISC502')].ia3Q1a", hasItem(4)))
                .andExpect(jsonPath("$[?(@.courseCode=='22UISC502')].ia3Q3a", hasItem(5)))
                .andExpect(jsonPath("$[?(@.courseCode=='22UISC502')].cta", hasItem(7)));

        // Unauthorized teacher (tanweer - Environmental Studies) must be blocked from editing DBMS (22UISC502)
        User tsh = userRepository.findByUsernameIgnoreCase("tanweer").orElseThrow();
        String tshToken = jwtTokenProvider.generateTokenForUser(tsh.getUsername(), tsh.getId(), tsh.getRole().name());
        mockMvc.perform(post("/marks/entry")
                        .header("Authorization", "Bearer " + tshToken)
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(ctaPayload))
                .andExpect(status().isForbidden());
    }

    @Test
    void testOneCreditCoursesSaveDirectScoreOutOf20WithoutSubQuestionSplit() throws Exception {
        User tanweer = userRepository.findByUsernameIgnoreCase("tanweer").orElseThrow();
        String tanweerToken = jwtTokenProvider.generateTokenForUser(tanweer.getUsername(), tanweer.getId(), tanweer.getRole().name());

        String esDirectIa1Payload = """
            {
              "courseCode": "22UESK507",
              "courseName": "Environmental Studies",
              "semester": 5,
              "assessmentType": "IA1",
              "studentScores": [
                {
                  "usn": "2SD24IS001",
                  "score": 19,
                  "q1a": 2, "q1b": 2
                }
              ]
            }
            """;

        mockMvc.perform(post("/marks/entry")
                        .header("Authorization", "Bearer " + tanweerToken)
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(esDirectIa1Payload))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.count", is(1)));

        mockMvc.perform(get("/marks/student/2SD24IS001")
                        .header("Authorization", "Bearer " + studentToken))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$[?(@.courseCode=='22UESK507')].ia1", hasItem(19)))
                .andExpect(jsonPath("$[?(@.courseCode=='22UESK507')].ia1Q1a", hasItem(nullValue())))
                .andExpect(jsonPath("$[?(@.courseCode=='22UESK507')].ia1Q2a", hasItem(nullValue())));
    }
}
