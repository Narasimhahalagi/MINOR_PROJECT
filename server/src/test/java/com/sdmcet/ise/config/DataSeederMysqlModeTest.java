package com.sdmcet.ise.config;

import com.sdmcet.ise.repository.AttendanceRecordRepository;
import com.sdmcet.ise.repository.CieMarkRepository;
import com.sdmcet.ise.repository.ResourceRepository;
import com.sdmcet.ise.repository.UserRepository;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

@SpringBootTest(properties = {
        "spring.datasource.url=jdbc:h2:mem:fresh_mysql_seed;MODE=MySQL;DATABASE_TO_LOWER=TRUE;DB_CLOSE_DELAY=-1",
        "spring.datasource.driver-class-name=org.h2.Driver",
        "spring.datasource.username=sa",
        "spring.datasource.password=",
        "spring.jpa.hibernate.ddl-auto=create-drop"
})
class DataSeederMysqlModeTest {

    @Autowired
    private AttendanceRecordRepository attendanceRecordRepository;

    @Autowired
    private CieMarkRepository cieMarkRepository;

    @Autowired
    private UserRepository userRepository;

    @Autowired
    private ResourceRepository resourceRepository;

    @Test
    void seedsEmptyMysqlCompatDatabaseViaBatchUpdate() {
        long attendanceCount = attendanceRecordRepository.count();
        long marksCount = cieMarkRepository.count();

        assertTrue(userRepository.count() >= 80, "Expected faculty and student users seeded");
        assertTrue(userRepository.findByUsername("anita").isPresent(), "Expected first-name faculty login seeded");
        assertEquals(17940L, attendanceCount, "Expected full batch-seeded attendance count");
        assertEquals(552L, marksCount, "Expected full batch-seeded CIE marks count");
        assertEquals(0L, resourceRepository.count(), "Notes repository starts empty until faculty uploads");
    }
}
