package com.sdmcet.ise.service;

import com.sdmcet.ise.dto.FeedbackRequest;
import com.sdmcet.ise.model.CourseFeedback;
import com.sdmcet.ise.model.Role;
import com.sdmcet.ise.model.User;
import com.sdmcet.ise.repository.CourseFeedbackRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;

import java.util.List;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
class FeedbackServiceTest {

    @Mock
    private CourseFeedbackRepository feedbackRepository;

    @InjectMocks
    private FeedbackService feedbackService;

    private User hodUser;
    private User anitaDixitUser;
    private CourseFeedback dixitFeedback;
    private CourseFeedback aratiFeedback;

    @BeforeEach
    void setUp() {
        hodUser = User.builder()
                .id(1L)
                .username("jagadeesh")
                .fullName("Dr. Jagadeesh Pujari")
                .role(Role.ROLE_HOD)
                .build();

        anitaDixitUser = User.builder()
                .id(7L)
                .username("anita")
                .fullName("Dr. Anita Dixit")
                .role(Role.ROLE_FACULTY)
                .build();

        dixitFeedback = CourseFeedback.builder()
                .id(101L)
                .courseCode("22UISC502")
                .facultyName("Dr. Anita Dixit")
                .facultyUsername("anita")
                .studentSemester(5)
                .contentRating(5)
                .deliveryRating(5)
                .labRating(5)
                .comments("Excellent DBMS coverage")
                .build();

        aratiFeedback = CourseFeedback.builder()
                .id(102L)
                .courseCode("22UISE521")
                .facultyName("Prof. Arati S. Nayak")
                .facultyUsername("arati")
                .studentSemester(5)
                .contentRating(4)
                .deliveryRating(5)
                .labRating(4)
                .comments("Great ADS insights")
                .build();
    }

    @Test
    void testResolveFacultyUsername() {
        assertEquals("anita", FeedbackService.resolveFacultyUsername("Dr. Anita Dixit", "22UISC502"));
        assertEquals("anita", FeedbackService.resolveFacultyUsername(null, "22UISC502"));
        assertEquals("arati", FeedbackService.resolveFacultyUsername("Prof. Arati S. Nayak", "22UISE521"));
        assertEquals("varsha", FeedbackService.resolveFacultyUsername("Dr. Varsha S Jadhav", "22UISE522"));
        assertEquals("sachidanand", FeedbackService.resolveFacultyUsername("Dr. Sachidanand S. Joshi", "22URMK506"));
    }

    @Test
    void testSubmitFeedbackNormalizesUsername() {
        FeedbackRequest request = new FeedbackRequest();
        request.setCourseCode("22UISC502");
        request.setFacultyName("Dr. Anita Dixit");
        request.setContentRating(5);
        request.setDeliveryRating(5);
        request.setLabRating(5);
        request.setComments("Super clear lecture");

        when(feedbackRepository.save(any(CourseFeedback.class))).thenAnswer(inv -> inv.getArgument(0));

        CourseFeedback saved = feedbackService.submitFeedback(request);
        assertNotNull(saved);
        assertEquals("anita", saved.getFacultyUsername());
        assertEquals("Dr. Anita Dixit", saved.getFacultyName());
    }

    @Test
    void testHODCanViewAllFeedback() {
        when(feedbackRepository.findAllByOrderByCreatedAtDesc()).thenReturn(List.of(dixitFeedback, aratiFeedback));

        List<CourseFeedback> result = feedbackService.getFeedbackForUser(hodUser);
        assertEquals(2, result.size());
    }

    @Test
    void testAnitaDixitViewsOnlyHerOwnFeedback() {
        when(feedbackRepository.findByFacultyUsernameIgnoreCaseOrderByCreatedAtDesc("anita"))
                .thenReturn(List.of(dixitFeedback));

        List<CourseFeedback> result = feedbackService.getFeedbackForUser(anitaDixitUser);
        assertEquals(1, result.size());
        assertEquals("anita", result.get(0).getFacultyUsername());
        assertEquals("Dr. Anita Dixit", result.get(0).getFacultyName());
    }
}
