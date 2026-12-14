package com.sdmcet.ise.config;

import org.junit.jupiter.api.Test;

import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;

class DatabaseUrlEnvironmentPostProcessorTest {

    @Test
    void testRenderPostgresUriConversion() {
        Map<String, Object> out = DatabaseUrlEnvironmentPostProcessor.buildOverrides(
                "postgresql://ise_user:sec%40123@dpg-xyz.oregon-postgres.render.com/ise_portal?sslmode=require",
                null,
                null,
                null
        );
        assertEquals("jdbc:postgresql://dpg-xyz.oregon-postgres.render.com/ise_portal?sslmode=require&reWriteBatchedInserts=true",
                out.get("spring.datasource.url"));
        assertEquals("ise_user", out.get("spring.datasource.username"));
        assertEquals("sec@123", out.get("spring.datasource.password"));
        assertEquals("org.postgresql.Driver", out.get("spring.datasource.driver-class-name"));
    }

    @Test
    void testPostgresShortSchemeConversion() {
        Map<String, Object> out = DatabaseUrlEnvironmentPostProcessor.buildOverrides(
                "postgres://u1:p1@db.neon.tech:5432/neondb",
                null,
                null,
                null
        );
        assertEquals("jdbc:postgresql://db.neon.tech:5432/neondb?reWriteBatchedInserts=true", out.get("spring.datasource.url"));
        assertEquals("org.postgresql.Driver", out.get("spring.datasource.driver-class-name"));
    }

    @Test
    void testAivenMysqlUriConversion() {
        Map<String, Object> out = DatabaseUrlEnvironmentPostProcessor.buildOverrides(
                "mysql://avnadmin:pass123@mysql-demo.aivencloud.com:21000/defaultdb?ssl-mode=REQUIRED",
                null,
                null,
                null
        );
        assertEquals("jdbc:mysql://mysql-demo.aivencloud.com:21000/defaultdb?sslMode=REQUIRED&rewriteBatchedStatements=true&allowPublicKeyRetrieval=true",
                out.get("spring.datasource.url"));
        assertEquals("avnadmin", out.get("spring.datasource.username"));
        assertEquals("pass123", out.get("spring.datasource.password"));
        assertEquals("com.mysql.cj.jdbc.Driver", out.get("spring.datasource.driver-class-name"));
    }

    @Test
    void testExplicitJdbcUrlInfersDriver() {
        Map<String, Object> out = DatabaseUrlEnvironmentPostProcessor.buildOverrides(
                "jdbc:mysql://localhost:3306/sdmcet_ise",
                null,
                null,
                null
        );
        assertEquals("jdbc:mysql://localhost:3306/sdmcet_ise?rewriteBatchedStatements=true&allowPublicKeyRetrieval=true",
                out.get("spring.datasource.url"));
        assertEquals("com.mysql.cj.jdbc.Driver", out.get("spring.datasource.driver-class-name"));
    }

    @Test
    void testQuotedUriStripsQuotesAndPreservesExplicitBatchFlag() {
        Map<String, Object> out = DatabaseUrlEnvironmentPostProcessor.buildOverrides(
                "\"mysql://u:p@mysql-host.aivencloud.com:25060/defaultdb?sslMode=VERIFY_CA&rewriteBatchedStatements=false\"",
                null,
                null,
                null
        );
        assertEquals("jdbc:mysql://mysql-host.aivencloud.com:25060/defaultdb?sslMode=VERIFY_CA&rewriteBatchedStatements=false&allowPublicKeyRetrieval=true",
                out.get("spring.datasource.url"));
        assertEquals("u", out.get("spring.datasource.username"));
        assertEquals("p", out.get("spring.datasource.password"));
    }
}
