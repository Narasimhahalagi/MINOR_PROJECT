package com.sdmcet.ise.controller;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.sdmcet.ise.dto.LoginRequest;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;

import static org.hamcrest.Matchers.*;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

@SpringBootTest
@AutoConfigureMockMvc
public class AuthSecurityIntegrationTest {

    @Autowired
    private MockMvc mockMvc;

    @Autowired
    private ObjectMapper objectMapper;

    @Test
    void testValidLoginAnitaDixit() throws Exception {
        LoginRequest req = new LoginRequest();
        req.setUsername("ad");
        req.setPassword("a");

        mockMvc.perform(post("/auth/login")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(req)))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.token").isString())
                .andExpect(jsonPath("$.username", is("ad")))
                .andExpect(jsonPath("$.fullName", is("Dr. Anita Dixit")))
                .andExpect(jsonPath("$.role", is("ROLE_FACULTY")));
    }

    @Test
    void testValidLoginHODSir() throws Exception {
        LoginRequest req = new LoginRequest();
        req.setUsername("jdp");
        req.setPassword("a");

        mockMvc.perform(post("/auth/login")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(req)))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.token").isString())
                .andExpect(jsonPath("$.username", is("jdp")))
                .andExpect(jsonPath("$.fullName", is("Dr. Jagadeesh Pujari")))
                .andExpect(jsonPath("$.role", is("ROLE_HOD")))
                .andExpect(jsonPath("$.facultyId", is("jdp")))
                .andExpect(jsonPath("$.assignedSubjects", hasSize(9)));
    }

    @Test
    void testValidLoginFacultyCaseInsensitive() throws Exception {
        for (String[] pair : new String[][]{{"AD", "ad", "ROLE_FACULTY"}, {"JDP", "jdp", "ROLE_HOD"}, {"Saj", "saj", "ROLE_FACULTY"}, {"TSH", "tsh", "ROLE_FACULTY"}}) {
            LoginRequest req = new LoginRequest();
            req.setUsername("  " + pair[0] + " ");
            req.setPassword("a");

            mockMvc.perform(post("/auth/login")
                            .contentType(MediaType.APPLICATION_JSON)
                            .content(objectMapper.writeValueAsString(req)))
                    .andExpect(status().isOk())
                    .andExpect(jsonPath("$.token").isString())
                    .andExpect(jsonPath("$.username", is(pair[1])))
                    .andExpect(jsonPath("$.role", is(pair[2])))
                    .andExpect(jsonPath("$.assignedSubjects", not(empty())));
        }
    }

    @Test
    void testValidLoginStudentCaseInsensitive() throws Exception {
        LoginRequest req = new LoginRequest();
        req.setUsername("2sd24is001");
        req.setPassword("a");

        mockMvc.perform(post("/auth/login")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(req)))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.token").isString())
                .andExpect(jsonPath("$.username", is("2SD24IS001")))
                .andExpect(jsonPath("$.role", is("ROLE_STUDENT")));
    }

    @Test
    void testRejectNonExistentStudentUSN() throws Exception {
        LoginRequest req = new LoginRequest();
        req.setUsername("2sd24is090"); // non-existent USN
        req.setPassword("a");

        mockMvc.perform(post("/auth/login")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(req)))
                .andExpect(status().isUnauthorized())
                .andExpect(jsonPath("$.message", containsString("Invalid User ID or Password")));
    }

    @Test
    void testRejectWrongPasswordCaseSensitive() throws Exception {
        LoginRequest req = new LoginRequest();
        req.setUsername("ad");
        req.setPassword("A"); // Uppercase 'A' must be rejected (password is lowercase 'a')

        mockMvc.perform(post("/auth/login")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(req)))
                .andExpect(status().isUnauthorized())
                .andExpect(jsonPath("$.message", containsString("Invalid User ID or Password")));
    }

    @Test
    void testRejectUnknownUser() throws Exception {
        LoginRequest req = new LoginRequest();
        req.setUsername("fakeUser999");
        req.setPassword("a");

        mockMvc.perform(post("/auth/login")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(req)))
                .andExpect(status().isUnauthorized())
                .andExpect(jsonPath("$.message", containsString("Invalid User ID or Password")));
    }
}
