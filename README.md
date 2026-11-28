# 🏛️ SDMCET ISE Department Portal

> **Information Science & Engineering Department Website**  
> S.D.M. College of Engineering & Technology, Dharwad — Full-Stack Production Portal

---

## 📐 Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React 19 + Vite + Tailwind CSS v4 |
| Backend | Spring Boot 3.3.5 (Java 21/24) |
| Database | H2 Embedded (default) / MySQL 8+ (optional) |
| Auth | JWT (jjwt 0.12.5) + Spring Security |
| ORM | Spring Data JPA + Hibernate |

---

## 🗂️ Project Structure

```
d:\MINOR_PROJECT\
├── client/              ← React Frontend (Vite + Tailwind CSS v4)
│   ├── src/
│   │   ├── components/  ← Navbar, Footer, Dashboards, PublicShowcase, LoginModal
│   │   ├── data/        ← sdmcetData.js  (Real SDMCET ISE scraped data)
│   │   ├── services/    ← api.js  (Axios client + offline fallback)
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── main.jsx
│   │   └── index.css
│   ├── vite.config.js
│   └── package.json
│
├── server/              ← Spring Boot Backend
│   ├── src/main/java/com/sdmcet/ise/
│   │   ├── config/      ← SecurityConfig, CorsConfig, DataSeeder
│   │   ├── controllers/ ← Auth, Faculty, Attendance, Marks, Resources, Announcements, Feedback
│   │   ├── dto/         ← Request/Response DTOs
│   │   ├── models/      ← JPA Entities (User, Faculty/StudentProfile, Attendance, CIE, etc.)
│   │   ├── repositories/← Spring Data JPA Repos
│   │   ├── security/    ← JWT Provider, Filter, UserDetails
│   │   └── services/    ← Business logic layer
│   └── src/main/resources/
│       ├── application.properties
│       ├── schema.sql   ← MySQL DDL (auto-run if MySQL profile active)
│       └── data.sql     ← MySQL seed (auto-run if MySQL profile active)
│
├── schema.sql           ← MySQL schema (8 tables)
├── data.sql             ← Pre-populated real SDMCET ISE data
└── README.md            ← This file
```

---

## 🚀 Quick Start (Zero-Setup — H2 Embedded Database)

### 1. Start Backend (Spring Boot)

```powershell
cd d:\MINOR_PROJECT\server
mvn spring-boot:run
```

> Backend starts at **http://localhost:8080/api**  
> H2 Console available at **http://localhost:8080/api/h2-console** (JDBC URL: `jdbc:h2:file:./data/isedb`)  
> Database auto-seeds with **11 real SDMCET ISE faculty + 10 sample students** on first run.

### 2. Start Frontend (React + Vite)

```powershell
cd d:\MINOR_PROJECT\client
npm install      # first time only
npm run dev
```

> Frontend starts at **http://localhost:5173**  
> API requests to `/api/*` are automatically proxied to `http://localhost:8080` (no CORS needed)

---

## 🔐 Demo Login Credentials

| Role | Username / USN | Password | Access Level |
|------|---------------|----------|-------------|
| **HOD** | `TCH101` | `sdmcet@123` | Full admin — attendance, marks, notes, announcements, feedback |
| **Faculty** | `TCH102` to `TCH111` | `sdmcet@123` | Same as HOD (faculty features) |
| **Student** | `2SD21IS024` | `sdmcet@student` | View-only — attendance, marks, notes, notice board, feedback form |
| **Student** | `2SD21IS001` to `2SD21IS010` | `sdmcet@student` | Same as above |

---

## 🗄️ MySQL Setup (Optional — Production-Grade)

### Step 1: Create Database

```sql
CREATE DATABASE ise_dept_portal CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'ise_admin'@'localhost' IDENTIFIED BY 'sdmcet@mysql';
GRANT ALL PRIVILEGES ON ise_dept_portal.* TO 'ise_admin'@'localhost';
FLUSH PRIVILEGES;
```

### Step 2: Run SQL Scripts

```powershell
# From d:\MINOR_PROJECT\
mysql -u ise_admin -p ise_dept_portal < schema.sql
mysql -u ise_admin -p ise_dept_portal < data.sql
```

### Step 3: Switch Backend to MySQL

Open `server/src/main/resources/application.properties` and **comment out** the H2 block and **uncomment** the MySQL block:

```properties
# --- COMMENT THIS OUT ---
# spring.datasource.url=jdbc:h2:file:./data/isedb;AUTO_SERVER=TRUE
# spring.datasource.driver-class-name=org.h2.Driver
# spring.jpa.database-platform=org.hibernate.dialect.H2Dialect

# --- UNCOMMENT THIS ---
spring.datasource.url=jdbc:mysql://localhost:3306/ise_dept_portal?useSSL=false&serverTimezone=IST&allowPublicKeyRetrieval=true
spring.datasource.username=ise_admin
spring.datasource.password=sdmcet@mysql
spring.datasource.driver-class-name=com.mysql.cj.jdbc.Driver
spring.jpa.database-platform=org.hibernate.dialect.MySQLDialect
spring.jpa.hibernate.ddl-auto=validate
```

Then restart the backend:

```powershell
cd d:\MINOR_PROJECT\server
mvn spring-boot:run
```

---

## 🌐 API Endpoints Reference

### Public Endpoints (No Auth Required)

| Method | URL | Description |
|--------|-----|-------------|
| `GET` | `/api/health` | Backend health check |
| `POST` | `/api/auth/login` | Login — returns JWT token |
| `GET` | `/api/announcements` | All department announcements |
| `GET` | `/api/announcements?category=Exam` | Filter by category |
| `GET` | `/api/faculty` | Faculty directory |
| `GET` | `/api/resources?semester=5` | Study materials by semester |

### Protected Endpoints (Bearer JWT Required)

| Method | URL | Required Role | Description |
|--------|-----|--------------|-------------|
| `GET` | `/api/auth/me` | Any | Current user info |
| `GET` | `/api/attendance/student/{usn}` | STUDENT or FACULTY | Student attendance |
| `POST` | `/api/attendance/mark` | FACULTY / HOD | Mark attendance |
| `GET` | `/api/marks/student/{usn}` | STUDENT or FACULTY | Student CIE marks |
| `POST` | `/api/marks/entry` | FACULTY / HOD | Enter/update marks |
| `POST` | `/api/resources/upload` | FACULTY / HOD | Upload notes |
| `POST` | `/api/announcements` | FACULTY / HOD | Post announcement |
| `DELETE` | `/api/announcements/{id}` | HOD / ADMIN | Delete announcement |
| `POST` | `/api/feedback/submit` | STUDENT | Submit course feedback |
| `GET` | `/api/feedback/all` | FACULTY / HOD | View all feedback |
| `GET` | `/api/feedback/course/{code}` | FACULTY / HOD | View feedback by course |
| `POST` | `/api/feedback/{id}/respond` | FACULTY / HOD | Respond to feedback |
| `GET` | `/api/faculty/students` | FACULTY / HOD | Student roster |

---

## 🎨 Design System

| Element | Value |
|---------|-------|
| Primary Green | `#047857` / `#065F46` (Emerald-700/800) |
| Background | `#FAFAF9` (Stone-50) |
| Dark Text | `#18181B` / `#27272A` (Zinc-900/800) |
| Accent/Badge | `#F59E0B` (Amber-400) |
| Fonts | Plus Jakarta Sans (headings), Inter (body) |
| **NO BLUE** | Zero blue colors anywhere in UI ✅ |

---

## 📋 Features Implemented

### Public Portal
- [x] **Hero Section** — Department highlights, quick stats, announcement ticker
- [x] **Vision & Mission** — Real SDMCET ISE text in visual cards
- [x] **PEOs, POs & PSOs** — 3 PEOs, 12 POs, 3 PSOs in interactive accordions
- [x] **Faculty Directory** — 11 real SDMCET ISE faculty with photos, search, bio modal
- [x] **Syllabus & Timetable** — I-IV year sections, PDF download links
- [x] **Facilities & Labs** — Department infrastructure details

### Authentication
- [x] **Unified Login Portal** — USN or Staff ID, JWT-based
- [x] **Role Detection** — Auto-routes HOD/FACULTY/STUDENT to their dashboard
- [x] **Demo Autofill Buttons** — One-click demo credential population
- [x] **Persistent Sessions** — JWT stored in localStorage, restored on page reload

### Faculty Dashboard
- [x] **Mark Attendance** — Roster-based toggle, All Present/Absent shortcuts
- [x] **CIE Marks Entry** — IA1, IA2, IA3, Assignment, Lab Quiz fields
- [x] **Upload Notes** — Form with course code, title, module, file upload
- [x] **Post Announcements** — Title, content, category, urgency selection
- [x] **Review Feedback** — View student ratings and comments, write responses

### Student Dashboard
- [x] **Attendance Status** — Overall % KPI, subject-wise breakdown with progress bars
- [x] **CIE Score Sheet** — IA1/IA2/IA3/Assign/Lab totals in a clean table
- [x] **Lecture Notes** — Download/view materials uploaded by faculty
- [x] **Notice Board** — All department announcements with urgency labels
- [x] **Submit Feedback** — 5-star rating form (Content, Delivery, Lab), anonymous

---

## 🛡️ Security Architecture

```
Client Request
     │
     ▼
JwtAuthenticationFilter (reads Bearer token from Authorization header)
     │
     ▼
JwtTokenProvider.validateToken() → extract username
     │
     ▼
CustomUserDetailsService.loadUserByUsername()
     │
     ▼
SecurityContextHolder (sets authenticated principal)
     │
     ▼
@PreAuthorize("hasAnyRole('FACULTY', 'HOD')") — method-level RBAC
```

---

## 🏫 Real SDMCET ISE Faculty Data

All 11 faculty profiles scraped from [sdmcet.ac.in](https://sdmcet.ac.in/ug/information-science-engineering/):

| Staff ID | Name | Designation |
|----------|------|------------|
| TCH101 | Dr. Jagadeesh Pujari | HOD & Professor |
| TCH102 | Dr. Sangappa Ramachandra Biradar | Professor |
| TCH103 | Dr. Pushpalatha S. Nikkam | Associate Professor |
| TCH104 | Dr. Anita Dixit | Associate Professor |
| TCH105 | Dr. Deepa Bendigeri | Associate Professor |
| TCH106 | Dr. Sachidanand S. Joshi | Associate Professor |
| TCH107 | Prof. Tanweer Ahmed | Assistant Professor |
| TCH108 | Prof. Sachin A. Hiremath | Assistant Professor |
| TCH109 | Prof. Pratibha A. Nadiger | Assistant Professor |
| TCH110 | Prof. Rashmi Ramesh | Assistant Professor |
| TCH111 | Prof. Deepthi Dinesh | Assistant Professor |

---

## 🐛 Known Issues & Workarounds

| Issue | Status | Workaround |
|-------|--------|-----------|
| Faculty images from sdmcet.ac.in may not load (Cloudflare CDN) | Known | Fallback avatar shown; replace image URLs with locally hosted photos when available |
| File upload to backend stores locally in `/uploads/` dir | Dev only | Use cloud storage (S3/GCS) for production |
| H2 console shows all data for debugging | Dev only | Disable H2 console in production profile |

---

## 📦 Build for Production

### Frontend

```powershell
cd d:\MINOR_PROJECT\client
npm run build        # Outputs to client/dist/
```

### Backend

```powershell
cd d:\MINOR_PROJECT\server
mvn clean package -DskipTests    # Outputs to server/target/ise-department-portal-*.jar
java -jar target/ise-department-portal-0.0.1-SNAPSHOT.jar
```

---

*Built for SDMCET ISE Department • NAAC 'A++' Accredited • NBA Accredited Programs*
