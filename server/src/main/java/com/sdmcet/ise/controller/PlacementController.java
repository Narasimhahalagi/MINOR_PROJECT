package com.sdmcet.ise.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.*;

@RestController
@RequestMapping("/placements")
public class PlacementController {

    @GetMapping
    public ResponseEntity<Map<String, Object>> getPlacementData() {
        Map<String, Object> response = new LinkedHashMap<>();

        // 1. Overall College Placement Statistics (from datas/ISE PLACEMENTS RECORDS.docx)
        List<Map<String, Object>> collegeStats = new ArrayList<>();
        collegeStats.add(createCollegeStat("2020-21", 131, 591, 5.06, 40.0, 368, false));
        collegeStats.add(createCollegeStat("2021-22", 129, 1120, 5.52, 23.4, 558, false));
        collegeStats.add(createCollegeStat("2022-23", 105, 685, 5.90, 41.0, 447, false));
        collegeStats.add(createCollegeStat("2023-24", 106, 565, 5.29, 43.94, 397, false));
        collegeStats.add(createCollegeStat("2024-25", 93, 530, 3.08, 16.0, 380, false));
        collegeStats.add(createCollegeStat("2025-26*", 76, 532, 4.37, 32.02, 413, true));
        response.put("collegeStats", collegeStats);

        // 2. Filtered Information Science & Engineering (ISE) Offers
        List<Map<String, Object>> iseOffers = new ArrayList<>();
        iseOffers.add(createIseOffer("2020-2021", 78, 591, 13.2, "Solid baseline with 78 ISE offers across top IT recruiters", false));
        iseOffers.add(createIseOffer("2021-2022", 138, 1120, 12.3, "All-time departmental peak: 138 total offers secured by ISE students", false));
        iseOffers.add(createIseOffer("2022-2023", 91, 686, 13.3, "Strong recruitment season with 91 offers across product and tech services", false));
        iseOffers.add(createIseOffer("2023-2024", 79, 565, 14.0, "Peak percentage share: 14.0% of all college offers secured by ISE", false));
        iseOffers.add(createIseOffer("2024-2025", 53, 530, 10.0, "53 competitive offers secured amid selective tech market", false));
        iseOffers.add(createIseOffer("2025-2026*", 49, 532, 9.2, "Current ongoing placement drive with 49 offers already registered", true));
        response.put("iseOffers", iseOffers);

        // 3. Filtered Information Science & Engineering (ISE) Placed Students
        List<Map<String, Object>> isePlaced = new ArrayList<>();
        isePlaced.add(createIsePlaced("2020-2021", 50, 368, 13.6, "Completed", "50 individual ISE graduates placed across tier-1 technology firms", false));
        isePlaced.add(createIsePlaced("2021-2022", 66, 558, 11.8, "Completed", "Record 66 individual ISE students placed (Department highest count)", false));
        isePlaced.add(createIsePlaced("2022-2023", 56, 447, 12.5, "Completed", "56 ISE students successfully placed with competitive compensation", false));
        isePlaced.add(createIsePlaced("2023-2024", 46, 397, 11.6, "Completed", "46 ISE students placed, including candidates with highest package (43.94 LPA)", false));
        isePlaced.add(createIsePlaced("2024-2025", 37, 380, 9.7, "Completed", "37 ISE engineers recruited across core engineering & software domains", false));
        isePlaced.add(createIsePlaced("2025-2026*", 43, 413, 10.4, "In Progress", "Ongoing placement drive with 43 ISE students already placed so far", true));
        response.put("isePlaced", isePlaced);

        // 4. Summary Key Highlights
        Map<String, Object> summary = new LinkedHashMap<>();
        summary.put("totalCollegeOffers", 4023);
        summary.put("totalCollegePlaced", 2563);
        summary.put("totalIseOffers", 488);
        summary.put("totalIsePlaced", 298);
        summary.put("highestPackageLpa", 43.94);
        summary.put("avgPackageLpa", 4.87);
        summary.put("totalCompaniesVisited", 640);
        response.put("summary", summary);

        return ResponseEntity.ok(response);
    }

    private Map<String, Object> createCollegeStat(String year, int companies, int offers, double avgPkg, double maxPkg, int placed, boolean isOngoing) {
        Map<String, Object> m = new LinkedHashMap<>();
        m.put("year", year);
        m.put("companiesVisited", companies);
        m.put("offersCount", offers);
        m.put("avgPackageLpa", avgPkg);
        m.put("highestPackageLpa", maxPkg);
        m.put("studentsPlaced", placed);
        m.put("isOngoing", isOngoing);
        return m;
    }

    private Map<String, Object> createIseOffer(String year, int iseOffers, int collegeOffers, double sharePct, String highlight, boolean isOngoing) {
        Map<String, Object> m = new LinkedHashMap<>();
        m.put("year", year);
        m.put("iseOffers", iseOffers);
        m.put("collegeTotalOffers", collegeOffers);
        m.put("iseSharePct", sharePct);
        m.put("highlight", highlight);
        m.put("isOngoing", isOngoing);
        return m;
    }

    private Map<String, Object> createIsePlaced(String year, int isePlaced, int collegePlaced, double sharePct, String status, String notes, boolean isOngoing) {
        Map<String, Object> m = new LinkedHashMap<>();
        m.put("year", year);
        m.put("isePlaced", isePlaced);
        m.put("collegeTotalPlaced", collegePlaced);
        m.put("iseSharePct", sharePct);
        m.put("status", status);
        m.put("notes", notes);
        m.put("isOngoing", isOngoing);
        return m;
    }
}
