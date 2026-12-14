package com.sdmcet.ise.controller;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.sdmcet.ise.dto.AttendanceMarkRequest;
import com.sdmcet.ise.model.User;
import com.sdmcet.ise.repository.AttendanceRecordRepository;
import com.sdmcet.ise.repository.UserRepository;
import com.sdmcet.ise.security.JwtTokenProvider;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;

import java.time.LocalDate;
import java.util.List;

import static org.hamcrest.Matchers.*;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

@SpringBootTest
@AutoConfigureMockMvc
public class AttendanceIntegrationTest {

    @Autowired
    private MockMvc mockMvc;

    @Autowired
    private ObjectMapper objectMapper;

    @Autowired
    private AttendanceRecordRepository attendanceRecordRepository;

    @Autowired
    private UserRepository userRepository;

    @Autowired
    private JwtTokenProvider jwtTokenProvider;

    private String facultyToken;
    private String studentToken;

    @BeforeEach
    void setUp() {
        attendanceRecordRepository.deleteAll();

        User dixit = userRepository.findByUsernameIgnoreCase("anita").orElseThrow();
        facultyToken = jwtTokenProvider.generateTokenForUser(dixit.getUsername(), dixit.getId(), dixit.getRole().name());

        User student = userRepository.findByUsernameIgnoreCase("2SD24IS001").orElseThrow();
        studentToken = jwtTokenProvider.generateTokenForUser(student.getUsername(), student.getId(), student.getRole().name());
    }

    @Test
    void testJacksonDeserializationIsPresent() throws Exception {
        String json1 = "{\"usn\":\"2SD24IS001\",\"isPresent\":true}";
        AttendanceMarkRequest.StudentAttendanceItem item1 = objectMapper.readValue(json1, AttendanceMarkRequest.StudentAttendanceItem.class);
        assertTrue(item1.isPresent(), "isPresent:true should deserialize to true");

        String json2 = "{\"usn\":\"2SD24IS001\",\"present\":true}";
        AttendanceMarkRequest.StudentAttendanceItem item2 = objectMapper.readValue(json2, AttendanceMarkRequest.StudentAttendanceItem.class);
        assertTrue(item2.isPresent(), "present:true should deserialize to true");

        String json3 = "{\"usn\":\"2SD24IS001\",\"status\":\"PRESENT\"}";
        AttendanceMarkRequest.StudentAttendanceItem item3 = objectMapper.readValue(json3, AttendanceMarkRequest.StudentAttendanceItem.class);
        assertTrue(item3.isPresent(), "status:PRESENT should deserialize to true");
    }

    @Test
    void testMarkAttendanceAndFetchStudentSummary() throws Exception {
        String requestJson = """
            {
              "courseCode": "22UISC502",
              "courseName": "Database Management System",
              "sessionDate": "%s",
              "hourPeriod": "Hour 1 (09:00 - 10:00 AM)",
              "studentRecords": [
                {
                  "usn": "2sd24is001",
                  "isPresent": true
                }
              ]
            }
            """.formatted(LocalDate.now());

        // 1. Faculty marks student present
        mockMvc.perform(post("/attendance/mark")
                        .header("Authorization", "Bearer " + facultyToken)
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(requestJson))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.message", containsString("Attendance marked successfully")))
                .andExpect(jsonPath("$.count", is(1)));

        // 2. Student fetches their attendance with uppercase USN
        mockMvc.perform(get("/attendance/student/2SD24IS001")
                        .header("Authorization", "Bearer " + studentToken))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.studentUsn", is("2SD24IS001")))
                .andExpect(jsonPath("$.overallPercentage", is(100.0)))
                .andExpect(jsonPath("$.totalConducted", is(1)))
                .andExpect(jsonPath("$.totalAttended", is(1)))
                .andExpect(jsonPath("$.courses", hasSize(1)))
                .andExpect(jsonPath("$.courses[0].courseCode", is("22UISC502")))
                .andExpect(jsonPath("$.courses[0].attended", is(1)))
                .andExpect(jsonPath("$.courses[0].conducted", is(1)))
                .andExpect(jsonPath("$.courses[0].percentage", is(100.0)))
                .andExpect(jsonPath("$.courses[0].status", is("Satisfactory")));

        // 3. Student fetches with lowercase USN (case-insensitive check)
        mockMvc.perform(get("/attendance/student/2sd24is001")
                        .header("Authorization", "Bearer " + studentToken))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.overallPercentage", is(100.0)))
                .andExpect(jsonPath("$.totalAttended", is(1)));

        // 4. Faculty fetches course attendance overview
        mockMvc.perform(get("/attendance/course/22UISC502")
                        .header("Authorization", "Bearer " + facultyToken))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.courseCode", is("22UISC502")))
                .andExpect(jsonPath("$.students", notNullValue()));
    }
}
