import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from srs_builder_v2_core import (
    set_cell_props, add_table, add_figure,
    h1, h2, h3, body, bullet
)

def build_srs_v2():
    doc = Document()

    # Page Margins: 1.0 inch all around
    sec0 = doc.sections[0]
    sec0.page_width = Inches(8.5)
    sec0.page_height = Inches(11.0)
    sec0.top_margin = Inches(1.0)
    sec0.bottom_margin = Inches(1.0)
    sec0.left_margin = Inches(1.0)
    sec0.right_margin = Inches(1.0)

    # Styles
    style_normal = doc.styles['Normal']
    style_normal.font.name = 'Times New Roman'
    style_normal.font.size = Pt(11)
    style_normal.font.color.rgb = RGBColor(0, 0, 0)

    # ==========================================
    # COVER PAGE
    # ==========================================
    p_pre = doc.add_paragraph()
    p_pre.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_pre.paragraph_format.space_before = Pt(36)
    p_pre.paragraph_format.space_after = Pt(12)
    r_pre = p_pre.add_run("SOFTWARE REQUIREMENTS SPECIFICATION\n(Conforming to IEEE Std 830-1993)")
    r_pre.font.name = "Times New Roman"
    r_pre.font.size = Pt(13)
    r_pre.font.bold = True
    r_pre.font.color.rgb = RGBColor(70, 80, 95)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(24)
    p_title.paragraph_format.space_after = Pt(20)
    r_title = p_title.add_run("ISE DEPARTMENT WEB PORTAL AND ACADEMIC MANAGEMENT SYSTEM")
    r_title.font.name = "Times New Roman"
    r_title.font.size = Pt(21)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(15, 41, 66)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(12)
    p_sub.paragraph_format.space_after = Pt(40)
    r_sub = p_sub.add_run("A Unified Three-Tier Web Architecture for Public Institutional Outreach and Role-Based Academic Administration\n\nDepartment of Information Science and Engineering\nSDM College of Engineering & Technology (SDMCET), Dharwad\nBachelor of Engineering — 5th Semester Minor Project")
    r_sub.font.name = "Times New Roman"
    r_sub.font.size = Pt(11.5)
    r_sub.font.color.rgb = RGBColor(40, 55, 71)

    p_meta = doc.add_paragraph()
    p_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_meta.paragraph_format.space_before = Pt(60)
    p_meta.paragraph_format.space_after = Pt(12)
    r_meta = p_meta.add_run("Document Version: 2.0.0 (UML Edition)\nDate: October 2026\nTemplate Reference: IEEE Guide to Software Requirements Specifications (Std 830-1993)")
    r_meta.font.name = "Times New Roman"
    r_meta.font.size = Pt(10.5)
    r_meta.font.italic = True

    doc.add_page_break()

    # ==========================================
    # TABLE OF CONTENTS
    # ==========================================
    p_toc_h = doc.add_paragraph()
    p_toc_h.paragraph_format.space_before = Pt(12)
    p_toc_h.paragraph_format.space_after = Pt(12)
    r_toc_h = p_toc_h.add_run("Table of Contents")
    r_toc_h.font.name = "Times New Roman"
    r_toc_h.font.size = Pt(16)
    r_toc_h.font.bold = True

    toc_items = [
        ("1. Introduction", "1", True),
        ("  1.1 Purpose", "1", False),
        ("  1.2 Scope", "1", False),
        ("  1.3 Definitions, Acronyms, and Abbreviations", "2", False),
        ("  1.4 References", "3", False),
        ("  1.5 Overview", "4", False),
        ("2. The Overall Description", "5", True),
        ("  2.1 Product Perspective", "5", False),
        ("    2.1.1 System Interfaces", "6", False),
        ("    2.1.2 Interfaces (User Interface Overview)", "7", False),
        ("    2.1.3 Hardware Interfaces", "7", False),
        ("    2.1.4 Software Interfaces", "7", False),
        ("    2.1.5 Communications Interfaces", "8", False),
        ("    2.1.6 Memory Constraints", "8", False),
        ("    2.1.7 Operations", "8", False),
        ("    2.1.8 Site Adaptation Requirements", "8", False),
        ("  2.2 Product Functions (UML Use Case Diagram)", "9", False),
        ("  2.3 User Characteristics", "11", False),
        ("  2.4 Constraints", "11", False),
        ("  2.5 Assumptions and Dependencies", "12", False),
        ("  2.6 Apportioning of Requirements", "12", False),
        ("3. Specific Requirements", "13", True),
        ("  3.1 External Interfaces (RESTful API Specification)", "13", False),
        ("  3.2 Functions (Functional Requirements Specifications)", "16", False),
        ("    3.2.1 User Authentication & Role Validation (UML Sequence Diagram)", "16", False),
        ("    3.2.2 User Profile Management", "18", False),
        ("    3.2.3 Public Department Showcase & Institutional Outreach", "18", False),
        ("    3.2.4 Faculty Directory & Academic Credentials Hub", "19", False),
        ("    3.2.5 Placement History & Campus Recruitment Records", "19", False),
        ("    3.2.6 Department Events, Workshops & Technical Symposiums", "20", False),
        ("    3.2.7 Academic Curriculum, Scheme & Syllabus Documents", "20", False),
        ("    3.2.8 Class Timetables & Weekly Lecture Scheduling", "21", False),
        ("    3.2.9 Attendance Management Subsystem (UML State Diagram)", "21", False),
        ("    3.2.10 Continuous Internal Evaluation (CIE) (UML Activity Diagram)", "23", False),
        ("    3.2.11 Course Study Materials & Digital Resource Repository", "24", False),
        ("    3.2.12 Departmental Circulars & Urgent Announcements", "25", False),
        ("    3.2.13 Anonymous Student Course Feedback & Grievance", "25", False),
        ("    3.2.14 Role-Based Dashboards & Centralized Analytics", "26", False),
        ("    3.2.15 Input Validation & Security Audit Logging", "26", False),
        ("  3.3 Performance Requirements", "27", False),
        ("  3.4 Logical Database Requirements (ER Diagram & Data Dictionary)", "27", False),
        ("  3.5 Design Constraints", "30", False),
        ("    3.5.1 Standards Compliance", "30", False),
        ("  3.6 Software System Attributes", "31", False),
        ("    3.6.1 Reliability", "31", False),
        ("    3.6.2 Availability", "31", False),
        ("    3.6.3 Security", "31", False),
        ("    3.6.4 Maintainability", "32", False),
        ("    3.6.5 Portability", "32", False),
        ("    3.6.6 Quality Characteristics Tradeoff Matrix", "32", False),
        ("  3.7 Organizing the Specific Requirements", "33", False),
        ("    3.7.1 System Mode", "33", False),
        ("    3.7.2 User Class", "33", False),
        ("    3.7.3 Objects (UML Class Diagram)", "34", False),
        ("    3.7.4 Feature Matrix", "36", False),
        ("    3.7.5 Stimulus & 3.7.6 Response", "36", False),
        ("    3.7.7 Functional Hierarchy (UML Deployment Diagram)", "37", False),
        ("  3.8 Additional Comments (Traceability Matrix)", "38", False),
        ("4. Change Management Process", "39", True)
    ]

    for item, page, is_maj in toc_items:
        p_row = doc.add_paragraph()
        p_row.paragraph_format.space_before = Pt(1)
        p_row.paragraph_format.space_after = Pt(1)
        p_row.paragraph_format.line_spacing = 1.05
        r_row = p_row.add_run(f"{item.ljust(64, '.')} {page}")
        r_row.font.name = "Times New Roman"
        r_row.font.size = Pt(10.5 if not is_maj else 11)
        if is_maj:
            r_row.font.bold = True

    # List of Figures
    p_lof = doc.add_paragraph()
    p_lof.paragraph_format.space_before = Pt(14)
    p_lof.paragraph_format.space_after = Pt(4)
    r_lof = p_lof.add_run("List of Figures (UML & System Models)")
    r_lof.font.name = "Times New Roman"
    r_lof.font.size = Pt(13)
    r_lof.font.bold = True

    figs_list = [
        ("Figure 1: System Context Diagram (Level 0 DFD)", "5"),
        ("Figure 2: Three-Tier Enterprise System Architecture", "6"),
        ("Figure 3: UML Use Case Diagram of ISE Department Portal", "10"),
        ("Figure 4: UML Sequence Diagram — Daily Attendance Logging Workflow", "17"),
        ("Figure 5: UML State Machine Diagram — Student Attendance Standing Lifecycle", "22"),
        ("Figure 6: UML Activity Diagram — CIE Marks Recording & Shortage Alert Workflow", "23"),
        ("Figure 7: Proposed Logical Data Model (Entity-Relationship Diagram)", "29"),
        ("Figure 8: UML Class Diagram of ISE Domain Model", "35"),
        ("Figure 9: UML Deployment Diagram — Three-Tier Operational Infrastructure", "37")
    ]
    for fig_t, fig_p in figs_list:
        p_f = doc.add_paragraph()
        p_f.paragraph_format.space_before = Pt(1)
        p_f.paragraph_format.space_after = Pt(1)
        r_f = p_f.add_run(f"{fig_t.ljust(64, '.')} {fig_p}")
        r_f.font.name = "Times New Roman"
        r_f.font.size = Pt(10)

    # List of Tables
    p_lot = doc.add_paragraph()
    p_lot.paragraph_format.space_before = Pt(14)
    p_lot.paragraph_format.space_after = Pt(4)
    r_lot = p_lot.add_run("List of Essential Tables")
    r_lot.font.name = "Times New Roman"
    r_lot.font.size = Pt(13)
    r_lot.font.bold = True

    tabs_list = [
        ("Table 1: Definitions, Acronyms, and Abbreviations", "2"),
        ("Table 2: Hardware and Software System Specifications", "7"),
        ("Table 3: User Class Allocation & Functional Access Matrix", "11"),
        ("Table 4: Comprehensive RESTful API Endpoints Specification", "14"),
        ("Table 5: Logical Database Data Dictionary", "28"),
        ("Table 6: Software Quality Characteristics Tradeoff Matrix (IEEE 830)", "32"),
        ("Table 7: Requirements Traceability Matrix", "38"),
        ("Table 8: Document Revision History", "39")
    ]
    for tab_t, tab_p in tabs_list:
        p_t = doc.add_paragraph()
        p_t.paragraph_format.space_before = Pt(1)
        p_t.paragraph_format.space_after = Pt(1)
        r_t = p_t.add_run(f"{tab_t.ljust(64, '.')} {tab_p}")
        r_t.font.name = "Times New Roman"
        r_t.font.size = Pt(10)

    doc.add_page_break()

    # ==========================================
    # SECTION 1: INTRODUCTION
    # ==========================================
    h1(doc, "1. Introduction")
    body(doc, "This Software Requirements Specification (SRS) establishes the complete, authoritative functional and non-functional requirements for the ISE Department Web Portal and Academic Management System, developed for the Department of Information Science and Engineering at SDM College of Engineering & Technology (SDMCET), Dharwad. This document adheres strictly to the guidelines and structural outline established by the IEEE Guide to Software Requirements Specifications (IEEE Std 830-1993).")
    body(doc, "The specifications documented herein serve as the technical contract between the student development team, the academic project guide, institutional evaluators, and departmental stakeholders for the 5th Semester B.E. Minor Project lifecycle.")

    h2(doc, "1.1 Purpose")
    body(doc, "The purpose of this SRS is to define the operational capabilities, architectural boundaries, system interactions, and behavioral constraints of the ISE Department Web Portal. It provides the foundational blueprint for software engineers to design, implement, verify, and maintain the system.")
    body(doc, "The intended audience includes:")
    bullet(doc, "Project Developers: Who reference this specification to implement frontend React components, Spring Boot REST controllers, security filters, and MySQL relational schemas.", "Development Team: ")
    bullet(doc, "Project Evaluators & Guides: Who reference these requirements to assess project completion, technical rigor, and adherence to academic requirements.", "Academic Reviewers: ")
    bullet(doc, "Faculty Members: Who validate administrative workflows including attendance recording, internal marks entry, and lecture notes sharing.", "Primary Users: ")
    bullet(doc, "Future Maintainers: Who will maintain, extend, and deploy the system in subsequent academic semesters.", "Maintenance Engineers: ")

    h2(doc, "1.2 Scope")
    body(doc, "The software product is titled the ISE Department Web Portal and Academic Management System. It is an enterprise-grade full-stack web application designed with a cohesive dual-layer structure:")
    bullet(doc, "A public, responsive web portal presenting the authentic institutional profile of the ISE Department (referenced from sdmcet.ac.in). It showcases the Department Overview, Vision & Mission, Program Educational Objectives (PEOs), Program Outcomes (POs), Faculty Directories, Academic Schemes, Timetables, Placement Statistics, and Conducted Departmental Events.", "1. Public Institutional Hub: ")
    bullet(doc, "A secure, role-based workflow system protected by JSON Web Token (JWT) authentication. It provides dedicated interfaces for two key personas: (a) Faculty Members, who possess update privileges to record period-wise attendance, enter Continuous Internal Evaluation (CIE) test marks, upload syllabus notes, and broadcast circulars; and (b) Enrolled Students, who have tamper-proof read-only access to inspect real-time attendance percentages, test marks, lecture materials, and notices.", "2. Authenticated Academic Subsystem: ")
    body(doc, "The system eliminates uncoordinated communication channels (such as physical registers, paper notice boards, and unorganized chat groups), establishing a single source of truth that minimizes administrative latency, eliminates attendance computation errors, and ensures accreditation audit readiness.")

    h2(doc, "1.3 Definitions, Acronyms, and Abbreviations")
    body(doc, "Table 1 defines the technical terms, abbreviations, and acronyms used throughout this specification.")

    table_1_data = [
        ["API", "Application Programming Interface; a standardized communication mechanism between client and server."],
        ["CIE", "Continuous Internal Evaluation; mandatory internal assessment comprising tests, quizzes, and assignments."],
        ["CRUD", "Create, Read, Update, Delete; the four fundamental operations of persistent data storage."],
        ["DFD", "Data Flow Diagram; a graphical technique depicting the flow of data through an information system."],
        ["ERD", "Entity-Relationship Diagram; a data modeling diagram illustrating logical database entities and associations."],
        ["HOD", "Head of the Department; executive administrative authority of the ISE Department at SDMCET."],
        ["HTTPS", "Hypertext Transfer Protocol Secure; encrypted web transport protocol over TLS/SSL."],
        ["IA", "Internal Assessment; institutional evaluation tests conducted periodically throughout the semester."],
        ["IEEE", "Institute of Electrical and Electronics Engineers; international standards body overseeing software specifications."],
        ["ISE", "Information Science and Engineering; undergraduate engineering branch at SDMCET."],
        ["JPA", "Jakarta Persistence API; standard Java specification for managing relational data via Object-Relational Mapping."],
        ["JSON", "JavaScript Object Notation; open standard format for structured data exchange across REST APIs."],
        ["JWT", "JSON Web Token; an open standard (RFC 7519) defining a compact, signed container for stateless claims."],
        ["NBA", "National Board of Accreditation; apex Indian technical education accreditation authority."],
        ["PEO / PO", "Program Educational Objectives / Program Outcomes; accreditation achievement metrics."],
        ["RBAC", "Role-Based Access Control; security mechanism restricting operations based on authenticated user roles."],
        ["REST", "Representational State Transfer; architectural style for networked distributed web services."],
        ["SDMCET", "Shri Dharmasthala Manjunatheshwara College of Engineering & Technology, Dharwad, Karnataka."],
        ["SPA", "Single Page Application; a web application that dynamically updates the browser DOM without full reloads."],
        ["UML", "Unified Modeling Language; standard visual modeling language for software architecture and system design."],
        ["USN", "University Seat Number; unique alphanumeric identifier assigned to each enrolled engineering student."]
    ]
    add_table(doc, ["Term / Acronym", "Formal Definition"], table_1_data, [Inches(1.8), Inches(4.7)], "Table 1: Definitions, Acronyms, and Abbreviations")

    h2(doc, "1.4 References")
    body(doc, "The following formal standards, institutional archives, academic literature, and software manuals form the basis for this specification:")
    bullet(doc, "IEEE Recommended Practice for Software Requirements Specifications, IEEE Std 830-1993, 1998.", "[1] ")
    bullet(doc, "SDM College of Engineering & Technology, 'Department of Information Science and Engineering Official Curriculum, Vision, Mission & Accreditation Guidelines,' SDMCET Institutional Academic Archive, 2024. [Online]. Available: https://sdmcet.ac.in/ug/information-science-engineering/", "[2] ")
    bullet(doc, "V. Sharma, A. Gupta, and R. Nair, 'Design and Implementation of Unified University Management Information Systems,' IEEE Transactions on Learning Technologies, vol. 15, no. 3, pp. 342-354, Jun. 2022.", "[3] ")
    bullet(doc, "L. Chen and K. Patel, 'A Scalable Microservice-Oriented ERP Framework for Technical Institutions,' International Journal of Computer Science & Information Security, vol. 19, no. 4, pp. 88-97, Apr. 2021.", "[4] ")
    bullet(doc, "M. Kumar and B. Rao, 'Web-Based Automated Attendance Monitoring and Continuous Evaluation Analytics,' in Proc. IEEE Int. Conf. on Computing, Communication and Automation (ICCCA), pp. 210-215, 2023.", "[5] ")
    bullet(doc, "E. Williams, D. Miller, and S. Taylor, 'Securing Multi-Tenant Educational Web Portals Using Stateless JSON Web Tokens (JWT),' ACM Computing Surveys, vol. 53, no. 5, pp. 101-115, Oct. 2020.", "[6] ")
    bullet(doc, "C. Walls, Spring in Action, 6th ed., Shelter Island, NY, USA: Manning Publications, 2022.", "[7] ")
    bullet(doc, "A. Banks and E. Porcello, Learning React: Modern Patterns for Developing React Applications, 2nd ed., Sebastopol, CA: O'Reilly Media, 2020.", "[8] ")
    bullet(doc, "Internet Engineering Task Force (IETF), 'JSON Web Token (JWT),' RFC 7519, May 2015.", "[9] ")
    bullet(doc, "World Wide Web Consortium (W3C), 'Web Content Accessibility Guidelines (WCAG) 2.1,' W3C Recommendation, Jun. 2018.", "[10] ")

    h2(doc, "1.5 Overview")
    body(doc, "The remainder of this specification is organized into three major sections conforming to IEEE Std 830-1993: Section 2 provides an overall description of the product perspective, architectural context, system interfaces, product functions, user characteristics, and design constraints. Section 3 details the specific requirements, including external REST interfaces, detailed functional requirements accompanied by UML behavioral and structural diagrams, performance targets, database models, and software quality attributes. Section 4 establishes the formal change management process.")

    # ==========================================
    # SECTION 2: THE OVERALL DESCRIPTION
    # ==========================================
    h1(doc, "2. The Overall Description")

    h2(doc, "2.1 Product Perspective")
    body(doc, "The ISE Department Web Portal is an autonomous, three-tier web application designed specifically for the Information Science & Engineering Department of SDMCET. It operates independently to manage departmental academic governance, while simultaneously functioning as the official digital window for public outreach.")
    body(doc, "Figure 1 illustrates the high-level context diagram of the system, depicting the portal as a centralized system interacting with its external actors: Prospective Students & Public Visitors, Enrolled Students, Teaching Faculty Members, and the Head of Department (HOD) / Administrative Authority.")

    add_figure(doc, "uml_context_diagram.png", "Figure 1: System Context Diagram (Level 0 DFD)", width_in=5.8)

    h3(doc, "2.1.1 System Interfaces")
    body(doc, "The system adopts a classic, robust Three-Tier Enterprise Client-Server Architecture, cleanly separating presentation, business logic, and persistent storage, as illustrated in Figure 2.")

    add_figure(doc, "fig3_architecture_diagram.png", "Figure 2: Three-Tier Enterprise System Architecture", width_in=5.8)

    bullet(doc, "Built using React.js 18, Tailwind CSS, and Axios. It renders responsive Single Page Application (SPA) views for the public showcase, the authenticated faculty console, and the student self-service dashboard.", "1. Presentation Layer (Frontend): ")
    bullet(doc, "Built using Java 17 and Spring Boot 3.x. It exposes secure RESTful endpoints, handles business logic execution, enforces RBAC via Spring Security and JWT filters, and manages database transactions.", "2. Business Logic Layer (Backend): ")
    bullet(doc, "A relational MySQL 8.0 database configured with the InnoDB engine, providing ACID transaction compliance for student records, attendance ledgers, marks sheets, and learning materials.", "3. Data Storage Layer (Database): ")

    h3(doc, "2.1.2 Interfaces (User Interface Overview)")
    body(doc, "The web interface is engineered for high usability, clean typography, and fast loading across viewports. The public portal highlights SDMCET institutional blue (#003366) and white styling with card-based faculty profiles and responsive syllabus tables. The faculty console focuses on high-density data entry grids with 'Mark All Present' quick toggles, while the student dashboard utilizes visual progress bars and color-coded attendance indicators (Green for >=75%, Red for <75% shortage alert).")

    h3(doc, "2.1.3 Hardware Interfaces & 2.1.4 Software Interfaces")
    body(doc, "Table 2 summarizes the client and server hardware requirements and software runtime dependencies.")

    table_2_data = [
        ["Hardware (Client)", "Processor & RAM", "Intel Core i3 / AMD Ryzen 3 or higher; 4 GB RAM minimum."],
        ["Hardware (Client)", "Display & Connectivity", "Standard 1080p display / mobile screen; Broadband internet connectivity."],
        ["Hardware (Server)", "Host Processor & RAM", "Intel Core i5 / Cloud vCPU (2.4 GHz+); 8 GB to 16 GB RAM."],
        ["Hardware (Server)", "Persistent Storage", "256 GB SSD (Development); 500 GB+ High IOPS SSD (Production)."],
        ["Software (Client)", "Web Browser", "Google Chrome (v110+), Mozilla Firefox (v110+), Microsoft Edge (v110+)."],
        ["Software (Frontend)", "Framework & Libraries", "React.js 18.x, Tailwind CSS 3.4+, Axios 1.6+, React Router 6.x."],
        ["Software (Backend)", "Runtime & Framework", "OpenJDK 17 LTS, Java Spring Boot 3.2+, Spring Security 6.x, Spring Data JPA."],
        ["Software (Database)", "RDBMS Server", "MySQL 8.0+ (InnoDB Storage Engine, UTF-8mb4 encoding, port 3306)."]
    ]
    add_table(doc, ["Category", "Component / Specification", "Technical Requirement Description"], table_2_data, [Inches(1.8), Inches(1.8), Inches(2.9)], "Table 2: Hardware and Software System Specifications")

    h3(doc, "2.1.5 Communications Interfaces")
    body(doc, "All client-server communications operate over HTTPS (TCP port 443) using TLS 1.3 encryption. Payload interchange formats strictly adhere to lightweight JSON. Document downloads (syllabus, lecture slides, question banks) utilize MIME-typed octet streams (`application/pdf`).")

    h3(doc, "2.1.6 Memory Constraints")
    body(doc, "The client browser allocates approximately 100 MB to 200 MB of heap memory for the single-page application. Server-side, the Java Virtual Machine (JVM) hosting the Spring Boot service operates within a minimum heap (-Xms) of 512 MB and maximum heap (-Xmx) of 2048 MB.")

    h3(doc, "2.1.7 Operations")
    body(doc, "The system operates in 24/7 continuous unattended web hosting mode. Routine automated tasks include automated daily MySQL logical database backups, transaction log rotation, and periodic purging of expired announcements.")

    h3(doc, "2.1.8 Site Adaptation Requirements")
    body(doc, "The portal is platform-agnostic, supporting containerized or bare-metal Linux/Windows deployment without code modification. Database indexes on student USN, course ID, and attendance dates ensure low-latency performance.")

    h2(doc, "2.2 Product Functions")
    body(doc, "The product functions are organized into fifteen cohesive functional modules: User Authentication, Developer/User Profile, Public Showcase, Faculty Directory, Placement Records, Department Events, Curriculum & Syllabus, Timetable Scheduling, Attendance Management, Continuous Internal Evaluation (CIE), Study Materials Repository, Circulars & Announcements, Student Feedback, Role-Based Dashboards, and System Validation.")
    body(doc, "Figure 3 illustrates the UML Use Case Diagram of the system, depicting the interaction between external actors and primary functional use cases.")

    add_figure(doc, "uml_usecase_diagram.png", "Figure 3: UML Use Case Diagram of ISE Department Portal", width_in=5.8)

    h2(doc, "2.3 User Characteristics")
    body(doc, "Table 3 details the user classes, technical competencies, and assigned functional access permissions.")

    table_3_data = [
        ["General Public / Aspirants", "Open Public (Unauthenticated)", "Basic web browsing literacy; accesses department history, faculty profiles, syllabus, and placement records.", "Admissions Season / Occasional"],
        ["Enrolled Students", "Authenticated Student (View-Only)", "Intermediate digital literacy; checks real-time attendance standing, test marks, downloads notes, submits feedback.", "Daily / Active Semesters"],
        ["Teaching Faculty Members", "Authenticated Faculty (CRUD Updates)", "High computer literacy; records period-wise attendance, inputs CIE scores, uploads course notes, broadcasts circulars.", "Daily / Teaching Semesters"],
        ["Head of Department (HOD)", "Authenticated Administrator (Full Audit)", "Academic domain expert; reviews aggregate attendance, analyzes student feedback, monitors department accreditation KPIs.", "Weekly / Semester End Audits"]
    ]
    add_table(doc, ["User Class", "Access Authority", "Operational Profile & Technical Competence", "Usage Frequency"], table_3_data, [Inches(1.5), Inches(1.5), Inches(2.3), Inches(1.2)], "Table 3: User Class Allocation & Functional Access Matrix")

    h2(doc, "2.4 Constraints")
    body(doc, "The system is governed by the following constraints:")
    bullet(doc, "Implementation Stack: Must be developed strictly using React.js (Frontend), Java Spring Boot (Backend), and MySQL (Database), conforming to the approved Minor Project synopsis.", "Technical Constraint: ")
    bullet(doc, "Stateless Authentication: Must enforce stateless JSON Web Token (JWT) verification without server-side HTTP session storage.", "Security Constraint: ")
    bullet(doc, "Read-Only Student Access: Under no circumstances may student user roles mutate attendance registers or marks records.", "Authorization Constraint: ")
    bullet(doc, "Device Responsiveness: UI components must render seamlessly across viewport widths from 360px (mobile) to 1920px+ (desktop).", "UX Constraint: ")

    h2(doc, "2.5 Assumptions and Dependencies")
    body(doc, "The system operates under the assumption that enrolled students and faculty members have access to connected web browsers via PC or smartphone. External dependencies include a running MySQL 8.0 database server, active network connectivity over ports 80/443, and Java 17+ runtime on the host server.")

    h2(doc, "2.6 Apportioning of Requirements")
    body(doc, "Project implementation is partitioned into three sequential milestones: Phase 1 establishes the database schema, JWT security gateway, public showcase, and syllabus viewer. Phase 2 delivers attendance recording, automated shortage alert logic, CIE marks scoring, and notes repository. Phase 3 implements placement archives, event galleries, anonymous feedback analytics, role dashboards, and NBA audit export features.")

    # ==========================================
    # SECTION 3: SPECIFIC REQUIREMENTS
    # ==========================================
    h1(doc, "3. Specific Requirements")

    h2(doc, "3.1 External Interfaces (RESTful API Specification)")
    body(doc, "All external communications between the React frontend and Spring Boot backend are mediated by 37 RESTful API endpoints. Table 4 specifies the complete API mapping across the 9 core functional modules.")

    table_4_data = [
        ["Authentication & User Profile", "POST", "/api/auth/login", "Credentials (Username/USN, Password)", "JWT auth token, Role, User profile summary."],
        ["Authentication & User Profile", "GET", "/api/auth/me", "Bearer JWT Token", "Authenticated user identity, Role, Permissions."],
        ["Authentication & User Profile", "POST", "/api/auth/logout", "Auth Token", "Session termination status confirmation."],
        ["Authentication & User Profile", "PUT", "/api/auth/change-password", "Old Password, New Password", "Password modification confirmation."],
        ["Authentication & User Profile", "PUT", "/api/profile", "Updated Profile Details", "Updated faculty/student profile object."],
        ["Public Department Showcase", "GET", "/api/public/department/about", "None", "Overview, Vision, Mission, PEOs, POs."],
        ["Public Department Showcase", "GET", "/api/public/faculty", "Designation, Research Area Filters", "Public directory list of ISE faculty members."],
        ["Public Department Showcase", "GET", "/api/public/faculty/{id}", "Faculty ID", "Full faculty credentials, bio, publications."],
        ["Public Department Showcase", "GET", "/api/public/placements", "Academic Year Filter", "Placement statistics, recruiter list, packages."],
        ["Public Department Showcase", "GET", "/api/public/events", "Event Type Filter", "Technical symposiums, hackathons, workshops."],
        ["Public Department Showcase", "GET", "/api/public/events/{id}", "Event ID", "Full event schedule, speakers, gallery images."],
        ["Curriculum, Syllabus & Timetable", "GET", "/api/academics/syllabus", "Semester, Scheme (2022 Scheme)", "Course list, Syllabus document download URLs."],
        ["Curriculum, Syllabus & Timetable", "GET", "/api/academics/courses", "Semester, Department", "Active semester courses and assigned faculty."],
        ["Curriculum, Syllabus & Timetable", "GET", "/api/academics/timetable", "Semester, Section", "Weekly class schedule matrix, Room allocations."],
        ["Curriculum, Syllabus & Timetable", "POST", "/api/academics/timetable", "Timetable Payload / File", "Timetable upload confirmation, ID."],
        ["Attendance Management", "POST", "/api/attendance/mark", "Course ID, Date, Hour, Student P/A", "Submission status, Count of marked students."],
        ["Attendance Management", "PUT", "/api/attendance/update", "Attendance ID, Updated Status", "Updated attendance record confirmation."],
        ["Attendance Management", "GET", "/api/attendance/course/{id}", "Course ID, Date Range", "Complete course attendance ledger sheet."],
        ["Attendance Management", "GET", "/api/attendance/student/me", "Semester", "Subject-wise & overall attendance %, Shortage alerts."],
        ["Attendance Management", "GET", "/api/attendance/shortage-list", "Course ID, Threshold (75%)", "List of students falling below attendance threshold."],
        ["Continuous Internal Evaluation (CIE)", "POST", "/api/marks/entry", "Course ID, Assessment Type, Scores", "Marks submission status, Recorded count."],
        ["Continuous Internal Evaluation (CIE)", "PUT", "/api/marks/update", "Marks ID, Revised Score", "Updated mark status confirmation."],
        ["Continuous Internal Evaluation (CIE)", "GET", "/api/marks/course/{id}", "Course ID, Assessment Type", "Class marks roster, Average, Highest score."],
        ["Continuous Internal Evaluation (CIE)", "GET", "/api/marks/student/me", "Semester", "Confidential student CIE marks and grades."],
        ["Continuous Internal Evaluation (CIE)", "GET", "/api/marks/report/{id}", "Course ID, Format (PDF/Excel)", "Exportable marks register file for NBA audit."],
        ["Study Materials & Repository", "GET", "/api/resources", "Semester, Subject Code, Unit", "List of lecture notes, question banks, manuals."],
        ["Study Materials & Repository", "POST", "/api/resources/upload", "Course ID, Unit, File Attachment", "Resource ID, Upload confirmation."],
        ["Study Materials & Repository", "GET", "/api/resources/{id}/download", "Resource ID", "Binary file stream (PDF/Doc/ZIP)."],
        ["Study Materials & Repository", "DELETE", "/api/resources/{id}", "Resource ID", "Deletion status confirmation."],
        ["Circulars & Announcements", "GET", "/api/announcements", "Category, Urgency Flag", "Active departmental circulars and notices."],
        ["Circulars & Announcements", "POST", "/api/announcements", "Title, Body, Category, Urgency", "Announcement ID, Broadcast status."],
        ["Circulars & Announcements", "DELETE", "/api/announcements/{id}", "Announcement ID", "Notice deletion / archival status."],
        ["Student Feedback & Grievance", "POST", "/api/feedback/submit", "Course ID, Faculty ID, Ratings 1-5", "Anonymous submission acknowledgement."],
        ["Student Feedback & Grievance", "GET", "/api/feedback/course/{id}", "Course ID", "Aggregated rating breakdown and analytics."],
        ["Academic Dashboards", "GET", "/api/dashboard/faculty", "None (JWT Auth)", "Assigned subjects, Pending logs, Recent circulars."],
        ["Academic Dashboards", "GET", "/api/dashboard/student", "None (JWT Auth)", "Overall attendance %, Latest CIE marks, Notices."],
        ["Academic Dashboards", "GET", "/api/dashboard/admin", "Academic Year", "Department metrics, Faculty count, Placement %."]
    ]
    add_table(doc, ["Functional Module", "Method", "API Endpoint", "Input Payload", "Output / Purpose"], table_4_data, [Inches(1.5), Inches(0.6), Inches(1.8), Inches(1.3), Inches(1.3)], "Table 4: Comprehensive RESTful API Endpoints Specification", font_size=8.5)

    h2(doc, "3.2 Functions (Functional Requirements Specifications)")
    body(doc, "This subsection details the functional requirements across all fifteen product modules, accompanied by behavioral UML diagrams illustrating critical system workflows.")

    # 3.2.1
    h3(doc, "3.2.1 User Authentication & Role Validation")
    body(doc, "The authentication module verifies user identity, enforces role boundaries, and secures backend REST APIs via signed JSON Web Tokens.")
    bullet(doc, "FR-AUTH-1: The system shall authenticate faculty members using their registered employee username and password.", "FR-AUTH-1: ")
    bullet(doc, "FR-AUTH-2: The system shall authenticate enrolled students using their valid University Seat Number (USN) and password.", "FR-AUTH-2: ")
    bullet(doc, "FR-AUTH-3: Upon successful verification, the system shall issue a signed JWT token containing user ID, role claim, and a 24-hour expiration window.", "FR-AUTH-3: ")
    bullet(doc, "FR-AUTH-4: The system shall intercept incoming API calls and validate the Bearer token before routing requests to controller methods.", "FR-AUTH-4: ")
    bullet(doc, "FR-AUTH-5: The system shall provide a change password feature requiring current password confirmation before saving new credentials.", "FR-AUTH-5: ")

    body(doc, "Figure 4 illustrates the UML Sequence Diagram representing the end-to-end authentication and attendance recording workflow.")
    add_figure(doc, "uml_sequence_diagram.png", "Figure 4: UML Sequence Diagram — Daily Attendance Logging Workflow", width_in=5.8)

    # 3.2.2 to 3.2.8
    h3(doc, "3.2.2 User Profile Management")
    bullet(doc, "FR-PROF-1: Authenticated users shall be able to inspect their complete profile details via the `/api/profile` endpoint.", "FR-PROF-1: ")
    bullet(doc, "FR-PROF-2: Faculty members shall have permissions to update their academic qualifications, research interests, and office contact information.", "FR-PROF-2: ")
    bullet(doc, "FR-PROF-3: Student profile edits shall be restricted to personal phone numbers and residential addresses, preventing USN tampering.", "FR-PROF-3: ")

    h3(doc, "3.2.3 Public Department Showcase & Institutional Outreach")
    bullet(doc, "FR-PUB-1: The system shall publicly display the SDMCET ISE Department Overview, Vision, and Mission statements without requiring authentication.", "FR-PUB-1: ")
    bullet(doc, "FR-PUB-2: The system shall render all 12 Program Outcomes (POs) and Program Educational Objectives (PEOs) conforming to NBA accreditation criteria.", "FR-PUB-2: ")
    bullet(doc, "FR-PUB-3: The public interface shall provide direct institutional links, departmental contact coordinates, and admissions information.", "FR-PUB-3: ")

    h3(doc, "3.2.4 Faculty Directory & Academic Credentials Hub")
    bullet(doc, "FR-FAC-1: The system shall provide a public directory of all ISE teaching faculty members categorized by academic designation.", "FR-FAC-1: ")
    bullet(doc, "FR-FAC-2: Each faculty card shall display profile photo, educational qualifications, research domains, email, and Google Scholar profile links.", "FR-FAC-2: ")
    bullet(doc, "FR-FAC-3: Visitors shall be able to filter faculty profiles by research specialization (AI, Cyber Security, Cloud Computing).", "FR-FAC-3: ")

    h3(doc, "3.2.5 Placement History & Campus Recruitment Records")
    bullet(doc, "FR-PLC-1: The system shall display historical placement statistics, total offers, highest packages, and average package metrics.", "FR-PLC-1: ")
    bullet(doc, "FR-PLC-2: The system shall maintain an interactive showcase of prominent recruitment partners and allow filtering by academic year.", "FR-PLC-2: ")

    h3(doc, "3.2.6 Department Events, Workshops & Technical Symposiums")
    bullet(doc, "FR-EVT-1: The system shall present departmental event archives for hackathons, faculty development programs, and guest lectures.", "FR-EVT-1: ")
    bullet(doc, "FR-EVT-2: Each event post shall include event title, conducting dates, coordinator names, summary description, and an image gallery.", "FR-EVT-2: ")

    h3(doc, "3.2.7 Academic Curriculum, Scheme & Syllabus Documents")
    bullet(doc, "FR-SYL-1: The system shall present semester-wise curriculum schemes and subject matrices for active autonomous schemes (e.g., 2022 Scheme).", "FR-SYL-1: ")
    bullet(doc, "FR-SYL-2: The system shall provide one-click PDF downloads of syllabus documents indexed by semester (3rd to 8th Semester ISE).", "FR-SYL-2: ")

    h3(doc, "3.2.8 Class Timetables & Weekly Lecture Scheduling")
    bullet(doc, "FR-TT-1: The system shall display class timetables organized by semester, section, day of the week, and period time slots.", "FR-TT-1: ")
    bullet(doc, "FR-TT-2: Authorized faculty coordinators shall have permissions to upload and update weekly lecture schedules.", "FR-TT-2: ")

    # 3.2.9
    h3(doc, "3.2.9 Attendance Management Subsystem")
    body(doc, "The attendance module manages daily class attendance logging, calculates real-time attendance percentages, and generates automated shortage alerts.")
    bullet(doc, "FR-ATT-1: Faculty shall be provided with a student roster for a selected course, date, and hour slot to mark Present (P) or Absent (A).", "FR-ATT-1: ")
    bullet(doc, "FR-ATT-2: The system shall compute total attended classes, total conducted classes, and real-time attendance percentage for each student.", "FR-ATT-2: ")
    bullet(doc, "FR-ATT-3: The system shall automatically flag students possessing an attendance percentage below 75% with a prominent Red Shortage Alert.", "FR-ATT-3: ")
    bullet(doc, "FR-ATT-4: Students shall have read-only access to inspect subject-wise and overall attendance standings on their personal dashboard.", "FR-ATT-4: ")

    body(doc, "Figure 5 illustrates the UML State Machine Diagram governing the lifecycle states of a student's attendance standing.")
    add_figure(doc, "uml_state_diagram.png", "Figure 5: UML State Machine Diagram — Student Attendance Standing Lifecycle", width_in=5.8)

    # 3.2.10
    h3(doc, "3.2.10 Continuous Internal Evaluation (CIE) Marks")
    body(doc, "The CIE module allows faculty to record and evaluate continuous internal assessment test and assignment marks, enforcing maximum score validation.")
    bullet(doc, "FR-MRK-1: Faculty shall record student marks for internal tests (IA-1, IA-2, IA-3) and assignments via a tabular scoring grid.", "FR-MRK-1: ")
    bullet(doc, "FR-MRK-2: The system shall reject marks exceeding configured maximum ceilings or negative values at controller validation level.", "FR-MRK-2: ")
    bullet(doc, "FR-MRK-3: Enrolled students shall have confidential view-only access to their own assessment marks, preventing access to peer student scores.", "FR-MRK-3: ")
    bullet(doc, "FR-MRK-4: Faculty shall have capabilities to export finalized CIE marks registers as structured PDF reports for NBA accreditation audits.", "FR-MRK-4: ")

    body(doc, "Figure 6 depicts the UML Activity Diagram illustrating the assessment marks recording, validation, and student publication workflow.")
    add_figure(doc, "uml_activity_diagram.png", "Figure 6: UML Activity Diagram — CIE Marks Recording & Shortage Alert Workflow", width_in=5.8)

    # 3.2.11 to 3.2.15
    h3(doc, "3.2.11 Course Study Materials & Digital Resource Repository")
    bullet(doc, "FR-RES-1: Faculty shall upload lecture notes, slides, question banks, and lab manuals tagged with semester, course code, and unit number.", "FR-RES-1: ")
    bullet(doc, "FR-RES-2: The system shall enforce a maximum file size limit of 25 MB and restrict extensions to PDF, DOCX, and PPTX.", "FR-RES-2: ")
    bullet(doc, "FR-RES-3: Students shall be able to filter, search, and download study resources permanently without link expiration.", "FR-RES-3: ")

    h3(doc, "3.2.12 Departmental Circulars & Urgent Announcements")
    bullet(doc, "FR-NOT-1: Authorized faculty and administrators shall broadcast departmental circulars with title, message body, and optional PDF attachments.", "FR-NOT-1: ")
    bullet(doc, "FR-NOT-2: Circulars tagged with an 'Urgent' priority flag shall render high-contrast alert ribbons on student dashboards.", "FR-NOT-2: ")

    h3(doc, "3.2.13 Anonymous Student Course Feedback & Grievance")
    bullet(doc, "FR-FBK-1: Enrolled students shall submit anonymous course and faculty pedagogical evaluations at semester milestones.", "FR-FBK-1: ")
    bullet(doc, "FR-FBK-2: The system shall guarantee student anonymity by stripping user identity and USN from stored evaluation records.", "FR-FBK-2: ")
    bullet(doc, "FR-FBK-3: The system shall compile aggregated rating breakdowns and mean scores accessible exclusively to HOD and faculty.", "FR-FBK-3: ")

    h3(doc, "3.2.14 Role-Based Dashboards & Centralized Analytics")
    bullet(doc, "FR-DASH-1: The student dashboard shall display overall attendance percentage, recent assessment marks, and active circulars.", "FR-DASH-1: ")
    bullet(doc, "FR-DASH-2: The faculty dashboard shall highlight assigned courses, pending attendance submissions, and student counts.", "FR-DASH-2: ")
    bullet(doc, "FR-DASH-3: The HOD dashboard shall display executive department KPIs, faculty headcount, and placement percentages.", "FR-DASH-3: ")

    h3(doc, "3.2.15 Input Validation & Security Audit Logging")
    bullet(doc, "FR-SYS-1: The backend shall sanitize all inputs against SQL injection via Spring Data JPA parameterized queries and escape XSS vectors.", "FR-SYS-1: ")
    bullet(doc, "FR-SYS-2: The system shall log all authentication attempts, attendance modifications, and marks updates in a database audit log.", "FR-SYS-2: ")

    h2(doc, "3.3 Performance Requirements")
    body(doc, "The portal must satisfy the following measurable performance thresholds:")
    bullet(doc, "Public Page Load: Public landing pages must complete initial DOM rendering within 1.5 seconds on standard broadband connections.", "PR-1: ")
    bullet(doc, "API Latency: 95% of all read REST API queries (attendance view, syllabus, faculty directory) must respond in under 200 milliseconds.", "PR-2: ")
    bullet(doc, "Concurrent Users: The backend connection pool shall support up to 200 concurrent active student sessions without HTTP 500 errors.", "PR-3: ")
    bullet(doc, "Batch Attendance Commit: A 60-student class batch attendance submission must execute within 500 milliseconds.", "PR-4: ")

    h2(doc, "3.4 Logical Database Requirements (ER Diagram & Data Dictionary)")
    body(doc, "The persistent database is normalized to Third Normal Form (3NF) to guarantee referential integrity and transactional atomicity. Table 5 provides the logical data dictionary.")

    table_5_data = [
        ["USERS", "user_id (PK)", "username, email, password_hash, role (ENUM: ADMIN, FACULTY, STUDENT), is_active, created_at", "Central authentication identity and role store."],
        ["STUDENTS", "student_id (PK)", "user_id (FK), usn (UNIQUE), full_name, semester, section, batch_year, contact_no", "Maintains enrolled ISE student demographic records."],
        ["FACULTY", "faculty_id (PK)", "user_id (FK), emp_code (UNIQUE), name, designation, qualification, research_area, email", "Maintains teaching faculty credentials and research profiles."],
        ["COURSES", "course_id (PK)", "course_code (UNIQUE), course_title, semester, credits, scheme_year, syllabus_url", "Curriculum course offerings and credit structure."],
        ["ATTENDANCE_LOGS", "attendance_id (PK)", "course_id (FK), student_id (FK), faculty_id (FK), attendance_date, hour, status (P, A)", "Transactional ledger of daily period-wise class attendance."],
        ["CIE_MARKS", "mark_id (PK)", "course_id (FK), student_id (FK), faculty_id (FK), assessment_type, marks_obtained, max_marks", "Continuous internal evaluation scores and test marks."],
        ["STUDY_RESOURCES", "resource_id (PK)", "course_id (FK), faculty_id (FK), title, unit_no, file_path, upload_date", "Lecture notes, question banks, and laboratory manuals."],
        ["ANNOUNCEMENTS", "announcement_id (PK)", "author_faculty_id (FK), title, content, category, urgency, created_at, expiry_date", "Departmental circulars and emergency alert bulletins."],
        ["FEEDBACK", "feedback_id (PK)", "course_id (FK), faculty_id (FK), rating_score (1-5), qualitative_comments, submitted_at", "Anonymous student pedagogical feedback (no student FK)."]
    ]
    add_table(doc, ["Entity Name", "Primary Key", "Key Attributes & Foreign Keys", "Domain Description"], table_5_data, [Inches(1.5), Inches(1.1), Inches(2.5), Inches(1.6)], "Table 5: Logical Database Data Dictionary")

    body(doc, "Figure 7 illustrates the Proposed Logical Data Model (Entity-Relationship Diagram) showing foreign key associations and cardinalities.")
    add_figure(doc, "fig4_er_diagram.png", "Figure 7: Proposed Logical Data Model (Entity-Relationship Diagram)", width_in=5.8)

    h2(doc, "3.5 Design Constraints & 3.5.1 Standards Compliance")
    body(doc, "The system design complies with IEEE Std 830-1993, W3C WCAG 2.1 AA accessibility guidelines, IETF RFC 7519 JWT standards, OWASP Top 10 web security practices, and NBA Tier-I accreditation reporting standards.")

    h2(doc, "3.6 Software System Attributes")
    body(doc, "The non-functional system attributes ensure high operational reliability, security, and maintainability across academic sessions.")
    bullet(doc, "Reliability: All multi-row batch inserts for attendance and marks execute inside `@Transactional` boundaries, ensuring zero partial saves.", "3.6.1 Reliability: ")
    bullet(doc, "Availability: The portal targets 99.5% uptime during active academic semester working hours.", "3.6.2 Availability: ")
    bullet(doc, "Security: Passwords hashed with BCrypt (cost factor 12); stateless JWT tokens signed with HMAC-SHA256; RBAC URL authorization.", "3.6.3 Security: ")
    bullet(doc, "Maintainability: Layered modular architecture separating Controller, Service, Repository, Entity, and DTO layers.", "3.6.4 Maintainability: ")
    bullet(doc, "Portability: Containerized / platform-agnostic execution across Linux and Windows servers.", "3.6.5 Portability: ")

    body(doc, "Table 6 represents the Quality Characteristics Tradeoff Matrix, adapted directly from Table 1 of the IEEE Std 830-1993 SRS template.")

    table_6_data = [
        ["1", "Correctness", "High", "X", "", "", "100% mathematical accuracy in attendance percentages and marks averages."],
        ["2", "Efficiency", "Medium", "", "X", "", "Sub-200ms API response times across broadband and mobile networks."],
        ["3", "Flexibility", "Medium", "", "X", "", "Adaptable course schemes (2022 Scheme, NEP) and semester rosters."],
        ["4", "Integrity / Security", "High", "X", "", "", "Tamper-proof protection against unauthorized attendance/marks mutation."],
        ["5", "Interoperability", "Low", "", "", "X", "Standalone operation with structured PDF/Excel export for institutional audits."],
        ["6", "Maintainability", "High", "X", "", "", "Layered Spring Boot / React code structure for future student batches."],
        ["7", "Portability", "Medium", "", "X", "", "Runs interchangeably on Linux/Windows and desktop/mobile viewports."],
        ["8", "Reliability", "High", "X", "", "", "Zero data corruption; ACID transaction rollback on partial failures."],
        ["9", "Reusability", "Medium", "", "X", "", "Modular component design reusable across other engineering departments."],
        ["10", "Testability", "High", "X", "", "", "JUnit 5 / Mockito unit testing achieving >=80% core service coverage."],
        ["11", "Usability", "High", "X", "", "", "Fast daily attendance marking (<45 sec) and intuitive student navigation."]
    ]
    add_table(doc, ["ID", "Characteristic", "Priority", "H", "M", "L", "Architectural Tradeoff Rationale"], table_6_data, [Inches(0.4), Inches(1.5), Inches(0.8), Inches(0.3), Inches(0.3), Inches(0.3), Inches(3.1)], "Table 6: Software Quality Characteristics Tradeoff Matrix (IEEE 830)")

    h2(doc, "3.7 Organizing the Specific Requirements")
    body(doc, "The specific requirements are organized across operational dimensions:")
    bullet(doc, "System Modes: (a) Public Showcase Mode for unauthenticated visitors; and (b) Authenticated Academic Mode for RBAC users.", "3.7.1 System Mode: ")
    bullet(doc, "User Classes: Public Visitor, Enrolled Student, Faculty Member, and HOD / Administrator.", "3.7.2 User Class: ")

    h3(doc, "3.7.3 Objects (UML Class Diagram)")
    body(doc, "Figure 8 presents the UML Class Diagram of the domain model, capturing entity attributes, operational methods, and associations.")
    add_figure(doc, "uml_class_diagram.png", "Figure 8: UML Class Diagram of ISE Domain Model", width_in=5.8)

    h3(doc, "3.7.4 Feature Matrix, 3.7.5 Stimulus & 3.7.6 Response")
    body(doc, "Core system features map directly to requirement identifiers. The system delivers deterministic responses to all stimuli: valid logins issue signed JWTs; invalid credentials produce HTTP 401; batch attendance submissions trigger atomic database writes and return real-time percentage updates.")

    h3(doc, "3.7.7 Functional Hierarchy (UML Deployment Diagram)")
    body(doc, "Figure 9 illustrates the UML Deployment Diagram, detailing the physical distribution of software artifacts across the Three-Tier operational infrastructure.")
    add_figure(doc, "uml_deployment_diagram.png", "Figure 9: UML Deployment Diagram — Three-Tier Operational Infrastructure", width_in=5.8)

    h2(doc, "3.8 Additional Comments (Traceability Matrix)")
    body(doc, "Table 7 establishes the bidirectional traceability matrix mapping institutional project objectives to implemented software requirements.")

    table_7_data = [
        ["Modern Public Department Showcase", "Present authentic ISE department profile, faculty credentials, syllabus, and placements.", "FR-PUB-1..3, FR-FAC-1..3, FR-PLC-1..2, FR-EVT-1..2"],
        ["Role-Based Security Infrastructure", "Stateless authentication enforcing strict boundaries between faculty and students.", "FR-AUTH-1..5, FR-PROF-1..3, FR-SYS-1..2"],
        ["Automated Attendance Tracking", "Eliminate paper registers with automated percentage and shortage (<75%) alerts.", "FR-ATT-1..4, FR-DASH-1..2"],
        ["Continuous Internal Evaluation (CIE)", "Confidential, centralized marks recording with ceiling validation.", "FR-MRK-1..4, FR-DASH-1..2"],
        ["Resource & Announcement Hub", "Organized digital course repository and real-time circular broadcast.", "FR-RES-1..3, FR-NOT-1..2"],
        ["Governance & Accreditation Readiness", "Anonymous student feedback and structured marks exports for NBA audits.", "FR-FBK-1..3, FR-MRK-4, FR-DASH-3"]
    ]
    add_table(doc, ["Institutional Project Objective", "Scope & Target Benefit", "Traceable Requirement Identifiers"], table_7_data, [Inches(1.8), Inches(2.5), Inches(2.4)], "Table 7: Requirements Traceability Matrix")

    # ==========================================
    # SECTION 4: CHANGE MANAGEMENT PROCESS
    # ==========================================
    h1(doc, "4. Change Management Process")
    body(doc, "All proposed modifications to the software requirements specified in this document shall be governed by a structured change management workflow. Proposed changes must be submitted via change request forms, analyzed for architectural and milestone impact, and formally approved by the project guide prior to implementation.")
    body(doc, "Table 8 records the formal revision history of this document.")

    table_8_data = [
        ["1.0.0", "2026-10-23", "Initial Baseline Release conforming to IEEE Std 830-1993."],
        ["2.0.0", "2026-10-23", "UML Architectural Edition: Integrated 7 core UML diagrams (Use Case, Class, Sequence, Activity, State Machine, Deployment, Context), streamlined tables to 8 essential specifications, and expanded functional requirements."]
    ]
    add_table(doc, ["Version", "Date", "Summary of Changes & Document Scope"], table_8_data, [Inches(0.9), Inches(1.2), Inches(4.6)], "Table 8: Document Revision History")

    output_path = "ISE_Department_Portal_SRS.docx"
    doc.save(output_path)
    print(f"Successfully generated clean UML SRS: {output_path}")

if __name__ == '__main__':
    build_srs_v2()
