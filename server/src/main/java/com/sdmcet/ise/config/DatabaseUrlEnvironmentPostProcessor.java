package com.sdmcet.ise.config;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.env.EnvironmentPostProcessor;
import org.springframework.core.Ordered;
import org.springframework.core.env.ConfigurableEnvironment;
import org.springframework.core.env.MapPropertySource;

import java.net.URI;
import java.net.URLDecoder;
import java.nio.charset.StandardCharsets;
import java.util.HashMap;
import java.util.Map;

/**
 * Normalizes DATABASE_URL / SPRING_DATASOURCE_URL so Render PostgreSQL, Neon,
 * Aiven/Railway MySQL URIs (postgres://, postgresql://, mysql://) work seamlessly
 * alongside standard jdbc: URLs and local H2 fallback.
 */
public class DatabaseUrlEnvironmentPostProcessor implements EnvironmentPostProcessor, Ordered {

    @Override
    public int getOrder() {
        return Ordered.HIGHEST_PRECEDENCE;
    }

    @Override
    public void postProcessEnvironment(ConfigurableEnvironment environment, SpringApplication application) {
        String rawUrl = firstNonBlank(
                environment.getProperty("SPRING_DATASOURCE_URL"),
                environment.getProperty("DATABASE_URL"),
                environment.getProperty("MYSQL_URL")
        );
        if (rawUrl == null) {
            return;
        }

        Map<String, Object> overrides = buildOverrides(
                rawUrl.trim(),
                environment.getProperty("SPRING_DATASOURCE_USERNAME"),
                environment.getProperty("SPRING_DATASOURCE_PASSWORD"),
                environment.getProperty("SPRING_DATASOURCE_DRIVER_CLASS_NAME")
        );

        if (!overrides.isEmpty()) {
            environment.getPropertySources().addFirst(new MapPropertySource("normalizedDatasourceConfig", overrides));
        }
    }

    private static String enhanceJdbcUrl(String jdbcUrl) {
        boolean isMysql = jdbcUrl.startsWith("jdbc:mysql://");
        boolean isPostgres = jdbcUrl.startsWith("jdbc:postgresql://");
        if (!isMysql && !isPostgres) {
            return jdbcUrl;
        }

        int qIdx = jdbcUrl.indexOf('?');
        String base = qIdx >= 0 ? jdbcUrl.substring(0, qIdx) : jdbcUrl;
        String query = qIdx >= 0 ? jdbcUrl.substring(qIdx + 1) : "";
        if (isMysql && !query.isEmpty()) {
            query = query.replace("ssl-mode=", "sslMode=");
        }

        java.util.List<String> params = new java.util.ArrayList<>();
        java.util.Set<String> keysLower = new java.util.HashSet<>();
        if (!query.isBlank()) {
            for (String part : query.split("&")) {
                if (part.isBlank()) {
                    continue;
                }
                params.add(part);
                int eqIdx = part.indexOf('=');
                String key = (eqIdx >= 0 ? part.substring(0, eqIdx) : part).trim().toLowerCase(java.util.Locale.ROOT);
                keysLower.add(key);
            }
        }

        if (isMysql) {
            if (!keysLower.contains("rewritebatchedstatements")) {
                params.add("rewriteBatchedStatements=true");
            }
            if (!keysLower.contains("allowpublickeyretrieval")) {
                params.add("allowPublicKeyRetrieval=true");
            }
        } else if (isPostgres) {
            if (!keysLower.contains("rewritebatchedinserts")) {
                params.add("reWriteBatchedInserts=true");
            }
        }

        return params.isEmpty() ? base : base + "?" + String.join("&", params);
    }

    public static Map<String, Object> buildOverrides(String rawUrl,
                                                     String explicitUser,
                                                     String explicitPass,
                                                     String explicitDriver) {
        Map<String, Object> props = new HashMap<>();
        if (rawUrl == null || rawUrl.isBlank()) {
            return props;
        }

        String normalized = rawUrl.trim();
        if (normalized.length() >= 2
                && ((normalized.startsWith("\"") && normalized.endsWith("\""))
                || (normalized.startsWith("'") && normalized.endsWith("'")))) {
            normalized = normalized.substring(1, normalized.length() - 1).trim();
        }
        if (normalized.startsWith("jdbc:")) {
            String enhancedUrl = enhanceJdbcUrl(normalized);
            props.put("spring.datasource.url", enhancedUrl);
            if (isBlank(explicitDriver)) {
                String inferred = inferDriver(enhancedUrl);
                if (inferred != null) {
                    props.put("spring.datasource.driver-class-name", inferred);
                }
            } else {
                props.put("spring.datasource.driver-class-name", explicitDriver.trim());
            }
            return props;
        }

        if (normalized.startsWith("postgres://") || normalized.startsWith("postgresql://") || normalized.startsWith("mysql://")) {
            boolean isMysql = normalized.startsWith("mysql://");
            String parseable = normalized.startsWith("postgres://")
                    ? "postgresql://" + normalized.substring("postgres://".length())
                    : normalized;

            URI uri = URI.create(parseable);
            String host = uri.getHost();
            int port = uri.getPort();
            String path = uri.getRawPath();
            String query = uri.getRawQuery();

            StringBuilder jdbcUrl = new StringBuilder(isMysql ? "jdbc:mysql://" : "jdbc:postgresql://");
            jdbcUrl.append(host != null ? host : "localhost");
            if (port > 0) {
                jdbcUrl.append(":").append(port);
            }
            jdbcUrl.append((path == null || path.isEmpty()) ? "/" : path);

            if (query != null && !query.isBlank()) {
                jdbcUrl.append("?").append(query);
            }

            props.put("spring.datasource.url", enhanceJdbcUrl(jdbcUrl.toString()));

            String userInfo = uri.getRawUserInfo();
            if (userInfo != null && !userInfo.isBlank()) {
                int colon = userInfo.indexOf(':');
                String parsedUser = colon >= 0 ? userInfo.substring(0, colon) : userInfo;
                String parsedPass = colon >= 0 ? userInfo.substring(colon + 1) : "";
                if (isBlank(explicitUser)) {
                    props.put("spring.datasource.username", decode(parsedUser));
                }
                if (isBlank(explicitPass)) {
                    props.put("spring.datasource.password", decode(parsedPass));
                }
            }

            if (isBlank(explicitDriver)) {
                props.put("spring.datasource.driver-class-name",
                        isMysql ? "com.mysql.cj.jdbc.Driver" : "org.postgresql.Driver");
            }
        }

        return props;
    }

    private static String inferDriver(String jdbcUrl) {
        String lower = jdbcUrl.toLowerCase();
        if (lower.startsWith("jdbc:postgresql:")) return "org.postgresql.Driver";
        if (lower.startsWith("jdbc:mysql:")) return "com.mysql.cj.jdbc.Driver";
        if (lower.startsWith("jdbc:h2:")) return "org.h2.Driver";
        return null;
    }

    private static String decode(String s) {
        return URLDecoder.decode(s, StandardCharsets.UTF_8);
    }

    private static boolean isBlank(String s) {
        return s == null || s.isBlank();
    }

    private static String firstNonBlank(String... values) {
        for (String v : values) {
            if (!isBlank(v)) return v;
        }
        return null;
    }
}
