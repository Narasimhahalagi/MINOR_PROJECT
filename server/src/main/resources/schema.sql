-- ===================================================================
-- SDMCET Dharwad - Department of Information Science & Engineering
-- Database Schema Definition (MySQL 8.0+)
-- Database: sdmcet_ise
-- ===================================================================

CREATE DATABASE IF NOT EXISTS sdmcet_ise CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE sdmcet_ise;

SET FOREIGN_KEY_CHECKS = 0;

DROP TABLE IF EXISTS course_feedback;
DROP TABLE IF EXISTS cie_marks;
DROP TABLE IF EXISTS attendance_records;
DROP TABLE IF EXISTS resources;
DROP TABLE IF EXISTS announcements;
DROP TABLE IF EXISTS student_profiles;
DROP TABLE IF EXISTS faculty_profiles;
DROP TABLE IF EXISTS users;

SET FOREIGN_KEY_CHECKS = 1;

-- 1. Users Table (Role-based access: ROLE_STUDENT, ROLE_FACULTY, ROLE_HOD, ROLE_ADMIN)
CREATE TABLE users (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) NOT NULL UNIQUE COMMENT 'Teacher ID (e.g. TCH101) or Student USN (e.g. 2SD21IS001)',
    password VARCHAR(255) NOT NULL COMMENT 'BCrypt Hashed Password',
    full_name VARCHAR(150) NOT NULL,
    email VARCHAR(150) NULL,
    phone VARCHAR(30) NULL,
    role VARCHAR(30) NOT NULL COMMENT 'ROLE_STUDENT, ROLE_FACULTY, ROLE_HOD, ROLE_ADMIN',
    active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 2. Faculty Profiles Table (Real SDMCET ISE Faculty data)
CREATE TABLE faculty_profiles (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id BIGINT NOT NULL UNIQUE,
    employee_id VARCHAR(50) NOT NULL,
    designation VARCHAR(150) NOT NULL,
    qualification VARCHAR(150) NULL,
    specialization VARCHAR(255) NULL,
    experience VARCHAR(100) NULL,
    area_of_expertise VARCHAR(255) NULL,
    about TEXT NULL,
    cabin VARCHAR(100) NULL,
    image_url VARCHAR(500) NULL,
    publications_count INT DEFAULT 0,
    CONSTRAINT fk_faculty_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 3. Student Profiles Table
CREATE TABLE student_profiles (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id BIGINT NOT NULL UNIQUE,
    usn VARCHAR(30) NOT NULL UNIQUE,
    semester INT NOT NULL DEFAULT 5,
    section VARCHAR(10) DEFAULT 'A',
    cgpa DOUBLE DEFAULT 0.0,
    mentor_name VARCHAR(150) NULL,
    CONSTRAINT fk_student_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 4. Announcements / Circulars Table
CREATE TABLE announcements (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    content TEXT NOT NULL,
    category VARCHAR(50) DEFAULT 'Academic' COMMENT 'Academic, Examination, Placement, Event',
    urgency VARCHAR(30) DEFAULT 'Normal' COMMENT 'Normal, High, Urgent',
    author_name VARCHAR(150) NULL,
    posted_by_user_id BIGINT NULL,
    attachment_name VARCHAR(255) NULL,
    attachment_url VARCHAR(500) NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_announcement_user FOREIGN KEY (posted_by_user_id) REFERENCES users(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 5. Notes & Study Materials Table
CREATE TABLE resources (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    course_code VARCHAR(50) NOT NULL,
    course_name VARCHAR(150) NOT NULL,
    semester INT NOT NULL,
    module_number VARCHAR(100) NULL,
    file_name VARCHAR(255) NOT NULL,
    file_url VARCHAR(500) NULL,
    file_type VARCHAR(50) DEFAULT 'PDF',
    file_size VARCHAR(50) DEFAULT '1.5 MB',
    author_name VARCHAR(150) NULL,
    uploaded_by_user_id BIGINT NULL,
    downloads_count INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_resource_user FOREIGN KEY (uploaded_by_user_id) REFERENCES users(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 6. Attendance Records Table
CREATE TABLE attendance_records (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    course_code VARCHAR(50) NOT NULL,
    course_name VARCHAR(150) NULL,
    student_usn VARCHAR(30) NOT NULL,
    session_date DATE NOT NULL,
    hour_period VARCHAR(50) DEFAULT 'Hour 1',
    is_present BOOLEAN NOT NULL DEFAULT TRUE,
    marked_by_user_id BIGINT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_att_usn (student_usn),
    INDEX idx_att_course (course_code),
    CONSTRAINT fk_att_marked_by FOREIGN KEY (marked_by_user_id) REFERENCES users(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 7. Continuous Internal Evaluation (CIE) Marks Table
CREATE TABLE cie_marks (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    course_code VARCHAR(50) NOT NULL,
    course_name VARCHAR(150) NULL,
    student_usn VARCHAR(30) NOT NULL,
    semester INT DEFAULT 5,
    ia1 DOUBLE NULL,
    ia2 DOUBLE NULL,
    ia3 DOUBLE NULL,
    assignment DOUBLE NULL,
    lab_quiz DOUBLE NULL,
    total_cie DOUBLE NULL,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE KEY uk_course_student (course_code, student_usn)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 8. Course Feedback Table
CREATE TABLE course_feedback (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    course_code VARCHAR(50) NOT NULL,
    faculty_name VARCHAR(150) NULL,
    faculty_username VARCHAR(50) NULL,
    student_semester INT DEFAULT 5,
    content_rating INT NOT NULL CHECK (content_rating BETWEEN 1 AND 5),
    delivery_rating INT NOT NULL CHECK (delivery_rating BETWEEN 1 AND 5),
    lab_rating INT NOT NULL CHECK (lab_rating BETWEEN 1 AND 5),
    comments TEXT NULL,
    faculty_response VARCHAR(255) NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_feedback_username (faculty_username)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
