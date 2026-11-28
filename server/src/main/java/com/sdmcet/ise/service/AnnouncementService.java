package com.sdmcet.ise.service;

import com.sdmcet.ise.dto.AnnouncementRequest;
import com.sdmcet.ise.model.Announcement;
import com.sdmcet.ise.model.User;
import com.sdmcet.ise.repository.AnnouncementRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

@Service
@RequiredArgsConstructor
public class AnnouncementService {

    private final AnnouncementRepository announcementRepository;

    @Transactional(readOnly = true)
    public List<Announcement> getAllAnnouncements() {
        return announcementRepository.findAllByOrderByCreatedAtDesc();
    }

    @Transactional(readOnly = true)
    public List<Announcement> getByCategory(String category) {
        if (category == null || category.equalsIgnoreCase("All")) {
            return announcementRepository.findAllByOrderByCreatedAtDesc();
        }
        return announcementRepository.findByCategoryOrderByCreatedAtDesc(category);
    }

    @Transactional
    public Announcement createAnnouncement(AnnouncementRequest request, User user) {
        Announcement announcement = Announcement.builder()
                .title(request.getTitle())
                .content(request.getContent())
                .category(request.getCategory() != null ? request.getCategory() : "Academic")
                .urgency(request.getUrgency() != null ? request.getUrgency() : "Normal")
                .authorName(user != null ? user.getFullName() : "HOD / Department Office")
                .postedBy(user)
                .attachmentName(request.getAttachmentName())
                .attachmentUrl(request.getAttachmentUrl())
                .build();

        return announcementRepository.save(announcement);
    }

    @Transactional
    public void deleteAnnouncement(Long id) {
        announcementRepository.deleteById(id);
    }
}
