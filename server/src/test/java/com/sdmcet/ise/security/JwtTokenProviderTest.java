package com.sdmcet.ise.security;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.test.util.ReflectionTestUtils;

import static org.junit.jupiter.api.Assertions.*;

class JwtTokenProviderTest {

    private JwtTokenProvider tokenProvider;

    @BeforeEach
    void setUp() {
        tokenProvider = new JwtTokenProvider();
        ReflectionTestUtils.setField(tokenProvider, "jwtSecret", "sdmcet-ise-department-portal-cryptographic-secure-secret-token-key-2026-vtu-autonomous");
        ReflectionTestUtils.setField(tokenProvider, "jwtExpirationInMs", 86400000L);
    }

    @Test
    void testValidateToken_InvalidAndMalformedTokens_DoNotThrow() {
        assertFalse(tokenProvider.validateToken(null));
        assertFalse(tokenProvider.validateToken(""));
        assertFalse(tokenProvider.validateToken("   "));
        assertFalse(tokenProvider.validateToken("null"));
        assertFalse(tokenProvider.validateToken("undefined"));
        assertFalse(tokenProvider.validateToken("Bearer "));
        assertFalse(tokenProvider.validateToken("token-with-zero-periods"));
        assertFalse(tokenProvider.validateToken("token.with.one.period.too.many.segments"));
    }

    @Test
    void testGenerateTokenForUser_ValidCompactTokenGenerated() {
        String token = tokenProvider.generateTokenForUser("2SD24IS001", 100L, "ROLE_STUDENT");
        assertNotNull(token);
        
        // Must contain exactly 2 periods (3 parts: header.payload.signature)
        long dotCount = token.chars().filter(ch -> ch == '.').count();
        assertEquals(2, dotCount);

        assertTrue(tokenProvider.validateToken(token));
        assertEquals("2SD24IS001", tokenProvider.getUsernameFromJWT(token));
    }
}
