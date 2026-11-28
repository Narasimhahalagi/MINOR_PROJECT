import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from srs_builder_core import (
    set_cell_props, add_custom_table, add_figure_image,
    add_heading_1, add_heading_2, add_heading_3,
    add_body_p, add_bullet_p
)

def build_srs():
    doc = Document()

    # Section 0: Setup margins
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
    # COVER / TITLE
    # ==========================================
    p_pre = doc.add_paragraph()
    p_pre.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_pre.paragraph_format.space_before = Pt(36)
    p_pre.paragraph_format.space_after = Pt(12)
    r_pre = p_pre.add_run("SOFTWARE REQUIREMENTS SPECIFICATION\n(IEEE Std 830-1993 Standard)")
    r_pre.font.name = "Times New Roman"
    r_pre.font.size = Pt(14)
    r_pre.font.bold = True
    r_pre.font.color.rgb = RGBColor(70, 80, 95)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(18)
    p_title.paragraph_format.space_after = Pt(18)
    r_title = p_title.add_run("ISE DEPARTMENT WEB PORTAL AND ACADEMIC MANAGEMENT SYSTEM")
    r_title.font.name = "Times New Roman"
    r_title.font.size = Pt(22)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(15, 41, 66)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(12)
    p_sub.paragraph_format.space_after = Pt(36)
    r_sub = p_sub.add_run("A Unified Three-Tier Web Architecture for Public Institutional Outreach and Role-Based Academic Governance\n\nDepartment of Information Science and Engineering\nSDM College of Engineering & Technology (SDMCET), Dharwad\nBachelor of Engineering — 5th Semester Minor Project")
    r_sub.font.name = "Times New Roman"
    r_sub.font.size = Pt(12)
    r_sub.font.color.rgb = RGBColor(40, 55, 71)

    p_meta = doc.add_paragraph()
    p_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_meta.paragraph_format.space_before = Pt(48)
    p_meta.paragraph_format.space_after = Pt(24)
    r_meta = p_meta.add_run("Document Version: 1.0.0\nStatus: Final Approved Specification\nAcademic Year: 2026 – 2027\nReference Standard: IEEE Std 830-1993")
    r_meta.font.name = "Times New Roman"
    r_meta.font.size = Pt(10.5)
    r_meta.font.italic = True

    doc.add_page_break()

    # ==========================================
    # TABLE OF CONTENTS / LIST OF FIGURES / LIST OF TABLES
    # ==========================================
    p_toc_t = doc.add_paragraph()
    p_toc_t.paragraph_format.space_before = Pt(12)
    p_toc_t.paragraph_format.space_after = Pt(12)
    r_toc_t = p_toc_t.add_run("Table of Contents")
    r_toc_t.font.name = "Times New Roman"
    r_toc_t.font.size = Pt(16)
    r_toc_t.font.bold = True

    toc_entries = [
        ("1. Introduction", "1", True),
        ("  1.1 Purpose", "1", False),
        ("  1.2 Scope", "1", False),
        ("  1.3 Definitions, Acronyms, and Abbreviations", "2", False),
        ("  1.4 References", "4", False),
        ("  1.5 Overview", "5", False),
        ("2. The Overall Description", "6", True),
        ("  2.1 Product Perspective", "6", False),
        ("    2.1.1 System Interfaces", "8", False),
        ("    2.1.2 Interfaces (User Interface Design)", "9", False),
        ("    2.1.3 Hardware Interfaces", "10", False),
        ("    2.1.4 Software Interfaces", "10", False),
        ("    2.1.5 Communications Interfaces", "10", False),
        ("    2.1.6 Memory Constraints", "11", False),
        ("    2.1.7 Operations", "11", False),
        ("    2.1.8 Site Adaptation Requirements", "11", False),
        ("  2.2 Product Functions", "11", False),
        ("  2.3 User Characteristics", "14", False),
        ("  2.4 Constraints", "15", False),
        ("  2.5 Assumptions and Dependencies", "16", False),
        ("  2.6 Apportioning of Requirements", "16", False),
        ("3. Specific Requirements", "18", True),
        ("  3.1 External Interfaces", "18", False),
        ("  3.2 Functions", "22", False),
        ("    3.2.1 User Authentication & Role Validation", "22", False),
        ("    3.2.2 User Profile Management", "23", False),
        ("    3.2.3 Public Department Showcase", "23", False),
        ("    3.2.4 Faculty Directory & Credentials", "24", False),
        ("    3.2.5 Placement Statistics & Recruiter Archive", "24", False),
        ("    3.2.6 Department Events & Symposiums", "25", False),
        ("    3.2.7 Academic Curriculum & Syllabus Scheme", "25", False),
        ("    3.2.8 Academic Timetable & Scheduling", "26", False),
        ("    3.2.9 Class Attendance Tracking & Shortage Alerts", "26", False),
        ("    3.2.10 Continuous Internal Evaluation (CIE) Marks", "27", False),
        ("    3.2.11 Course Study Materials Repository", "27", False),
        ("    3.2.12 Department Circulars & Urgent Notices", "28", False),
        ("    3.2.13 Student Feedback & Academic Grievance", "28", False),
        ("    3.2.14 Academic Dashboards & Centralized Analytics", "29", False),
        ("    3.2.15 Input Validation & Security Audit", "29", False),
        ("  3.3 Performance Requirements", "30", False),
        ("  3.4 Logical Database Requirements", "30", False),
        ("  3.5 Design Constraints", "31", False),
        ("    3.5.1 Standards Compliance", "32", False),
        ("  3.6 Software System Attributes", "32", False),
        ("    3.6.1 Reliability", "32", False),
        ("    3.6.2 Availability", "32", False),
        ("    3.6.3 Security", "33", False),
        ("    3.6.4 Maintainability", "33", False),
        ("    3.6.5 Portability", "34", False),
        ("  3.7 Organizing the Specific Requirements", "35", False),
        ("    3.7.1 System Mode", "35", False),
        ("    3.7.2 User Class", "35", False),
        ("    3.7.3 Objects", "35", False),
        ("    3.7.4 Feature", "36", False),
        ("    3.7.5 Stimulus", "36", False),
        ("    3.7.6 Response", "37", False),
        ("    3.7.7 Functional Hierarchy", "37", False),
        ("  3.8 Additional Comments", "38", False),
        ("4. Change Management Process", "40", True)
    ]

    for item, page, is_major in toc_entries:
        p_item = doc.add_paragraph()
        p_item.paragraph_format.space_before = Pt(1)
        p_item.paragraph_format.space_after = Pt(1)
        p_item.paragraph_format.line_spacing = 1.05
        r_item = p_item.add_run(f"{item.ljust(65, '.')} {page}")
        r_item.font.name = "Times New Roman"
        r_item.font.size = Pt(10.5 if not is_major else 11)
        if is_major:
            r_item.font.bold = True

    # List of Figures
    p_lof = doc.add_paragraph()
    p_lof.paragraph_format.space_before = Pt(18)
    p_lof.paragraph_format.space_after = Pt(6)
    r_lof = p_lof.add_run("List of Figures")
    r_lof.font.name = "Times New Roman"
    r_lof.font.size = Pt(14)
    r_lof.font.bold = True

    lof_entries = [
        ("Figure 1: Context Diagram of ISE Department Web Portal (Level 0 DFD)", "6"),
        ("Figure 2: Use-Case Diagram of ISE Department Web Portal & Academic Management", "13"),
        ("Figure 3: Three-Tier Enterprise System Architecture of ISE Department Portal", "14"),
        ("Figure 4: Proposed Logical Data Model (Entity-Relationship Diagram) of ISE Portal", "31"),
        ("Figure 5: Data Flow Diagram (DFD Level 1) of ISE Department Web Portal", "38")
    ]
    for fig_t, fig_p in lof_entries:
        p_f = doc.add_paragraph()
        p_f.paragraph_format.space_before = Pt(1)
        p_f.paragraph_format.space_after = Pt(1)
        r_f = p_f.add_run(f"{fig_t.ljust(65, '.')} {fig_p}")
        r_f.font.name = "Times New Roman"
        r_f.font.size = Pt(10)

    # List of Tables
    p_lot = doc.add_paragraph()
    p_lot.paragraph_format.space_before = Pt(18)
    p_lot.paragraph_format.space_after = Pt(6)
    r_lot = p_lot.add_run("List of Tables")
    r_lot.font.name = "Times New Roman"
    r_lot.font.size = Pt(14)
    r_lot.font.bold = True

    lot_sample = [
        ("Table 1: Definitions, acronyms, and abbreviations", "3"),
        ("Table 2: Comparison of ISE Portal with existing departmental approaches", "7"),
        ("Table 3: Summary of related research from literature survey", "7"),
        ("Table 4: System interfaces", "9"),
        ("Table 5: Software interfaces", "10"),
        ("Table 6: Summary of product functions", "12"),
        ("Table 7: User characteristics", "15"),
        ("Table 8: Assumptions and dependencies", "16"),
        ("Table 9: Proposed apportioning of requirements across phases", "17"),
        ("Table 10: User interface inputs and outputs", "18"),
        ("Table 11: API endpoints — Authentication & User Profile Management", "19"),
        ("Table 12: API endpoints — Department Showcase & Public Information", "19"),
        ("Table 13: API endpoints — Academic Scheme, Syllabus & Timetable", "20"),
        ("Table 14: API endpoints — Attendance Management Subsystem", "20"),
        ("Table 15: API endpoints — CIE Marks, Study Materials, Circulars & Analytics", "21"),
        ("Table 16 to 30: Functional Requirements Specifications (FR-01 to FR-15)", "22-29"),
        ("Table 31: Performance requirements and target benchmarks", "30"),
        ("Table 32: Logical database entities and structural attributes", "30"),
        ("Table 33 to 37: Quality attributes (Reliability, Availability, Security, etc.)", "32-34"),
        ("Table 40: User classes and operational access allocation matrix", "35"),
        ("Table 41: Features and requirement identifiers mapping", "36"),
        ("Table 42: System stimulus-response behavioral summary", "36"),
        ("Table 43: Open items requiring stakeholder confirmation", "38"),
        ("Table 44: Traceability matrix linking objectives to requirements", "39"),
        ("Table 45: Change log template", "40"),
        ("Table 46: Document revision history", "40")
    ]
    for tab_t, tab_p in lot_sample:
        p_t = doc.add_paragraph()
        p_t.paragraph_format.space_before = Pt(1)
        p_t.paragraph_format.space_after = Pt(1)
        r_t = p_t.add_run(f"{tab_t.ljust(65, '.')} {tab_p}")
        r_t.font.name = "Times New Roman"
        r_t.font.size = Pt(10)

    doc.add_page_break()

    # ==========================================
    # SECTION 1: INTRODUCTION
    # ==========================================
    add_heading_1(doc, "1. Introduction")
    add_body_p(doc, "This Software Requirements Specification (SRS) establishes the complete, authoritative functional and non-functional requirements for the ISE Department Web Portal and Academic Management System, developed for the Department of Information Science and Engineering at SDM College of Engineering & Technology (SDMCET), Dharwad. This document adheres strictly to the structural and descriptive guidelines established by the IEEE Guide to Software Requirements Specifications (IEEE Std 830-1993).")
    add_body_p(doc, "The content and technical specifications contained herein are derived directly from the institutional project synopsis, verified departmental academic practices at SDMCET, and contemporary software engineering best practices for secure educational web platforms.")

    add_heading_2(doc, "1.1 Purpose")
    add_body_p(doc, "The primary purpose of this SRS is to provide a formal, unambiguous specification of the capabilities, operational behaviors, system constraints, and external interfaces of the ISE Department Web Portal. It serves as the primary technical agreement and baseline for development, testing, architectural review, and project evaluation throughout the 5th Semester B.E. Minor Project lifecycle.")
    add_body_p(doc, "The intended audience of this SRS comprises:")
    add_bullet_p(doc, "Project Team Members, who utilize this specification as the architectural blueprint for designing frontend React components, Spring Boot REST controllers, service transactions, and MySQL database schemas.", "Development Team: ")
    add_bullet_p(doc, "Project Guide and Institutional Evaluators, who reference these functional requirements to evaluate the technical rigor, completeness, and milestone achievement of the delivered software product.", "Academic Reviewers: ")
    add_bullet_p(doc, "Faculty Members of the ISE Department, who review workflow fidelity regarding period-wise attendance logging, Continuous Internal Evaluation (CIE) test marks entry, and study resource distribution.", "Departmental Stakeholders: ")
    add_bullet_p(doc, "Future Maintainers and Student Contributors, who may maintain, scale, or introduce microservice extensions to the portal in subsequent academic years.", "Maintenance Engineers: ")

    add_heading_2(doc, "1.2 Scope")
    add_body_p(doc, "The software product to be produced is titled the ISE Department Web Portal and Academic Management System. It is an enterprise-grade full-stack web application designed with a dual-layer architectural structure that combines public institutional outreach with secure, role-based internal academic governance.")
    add_body_p(doc, "The system will:")
    add_bullet_p(doc, "Deliver a responsive, publicly accessible departmental showcase detailing the ISE department profile, institutional heritage, Vision and Mission statements, Program Educational Objectives (PEOs), and Program Outcomes (POs).", "1. Public Outreach: ")
    add_bullet_p(doc, "Provide prospective students, parents, and visiting recruitment partners with complete faculty directories, faculty research specializations, current syllabus schemes, academic timetables, historical placement records, and technical symposium archives.", "2. Information Dissemination: ")
    add_bullet_p(doc, "Establish a stateless, token-based authentication gateway using Java Spring Security and JSON Web Tokens (JWT), guaranteeing role-based access control (RBAC) across Faculty and Student user classes.", "3. Role-Based Security: ")
    add_bullet_p(doc, "Empower faculty members with authenticated CRUD capabilities to record daily period-wise class attendance, calculate automated attendance percentages, flag shortage detentions (<75%), enter CIE test and assignment marks, upload course lecture notes, and broadcast circulars.", "4. Academic Governance: ")
    add_bullet_p(doc, "Furnish enrolled students with a personalized, tamper-proof view-only dashboard to track cumulative attendance standing, inspect continuous assessment scores, access semester notes, and submit anonymous course feedback.", "5. Student Self-Service: ")
    add_body_p(doc, "The system will NOT:")
    add_bullet_p(doc, "Act as an autonomous financial payment gateway for tuition fees or semester university examination registrations.", "Exclusion 1: ")
    add_bullet_p(doc, "Provide proctored online video examinations or automated AI code grading beyond continuous assessment score records.", "Exclusion 2: ")

    add_heading_2(doc, "1.3 Definitions, Acronyms, and Abbreviations")
    add_body_p(doc, "Table 1 establishes the definitions, technical terminology, acronyms, and abbreviations used throughout this specification.")

    table_1_data = [
        ["API", "Application Programming Interface; a standardized communication mechanism between client and server."],
        ["CIE", "Continuous Internal Evaluation; institutional assessment comprising internal tests, quizzes, and assignments."],
        ["CRUD", "Create, Read, Update, Delete; standard persistent storage database operations."],
        ["DFD", "Data Flow Diagram; a graphical representation of the information flow through an information system."],
        ["ER", "Entity-Relationship; a graphical data modeling approach representing logical database entities and associations."],
        ["HOD", "Head of the Department; executive administrative authority of the ISE Department at SDMCET."],
        ["HTTP/HTTPS", "Hypertext Transfer Protocol (Secure); application protocol used for encrypted web communications."],
        ["IA", "Internal Assessment; institutional continuous evaluation tests conducted periodically across a semester."],
        ["IEEE", "Institute of Electrical and Electronics Engineers; international standards body overseeing software specifications."],
        ["ISE", "Information Science and Engineering; the undergraduate engineering department at SDMCET."],
        ["JPA", "Jakarta Persistence API; Java standard specification for managing relational data in enterprise applications."],
        ["JSON", "JavaScript Object Notation; lightweight data-interchange format utilized across all system REST endpoints."],
        ["JWT", "JSON Web Token; an open standard (RFC 7519) defining a compact, URL-safe container for stateless claims."],
        ["NAAC", "National Assessment and Accreditation Council; apex Indian higher education accreditation body."],
        ["NBA", "National Board of Accreditation; apex Indian technical education accreditation authority."],
        ["NIRF", "National Institutional Ranking Framework; institutional ranking framework instituted by the Ministry of Education."],
        ["PEO", "Program Educational Objective; broad statements describing career and professional accomplishments of graduates."],
        ["PO", "Program Outcome; statements that describe what students are expected to know and be able to do upon graduation."],
        ["RBAC", "Role-Based Access Control; security mechanism restricting system access based on authenticated user roles."],
        ["REST", "Representational State Transfer; software architectural style for distributed hypermedia systems."],
        ["SDMCET", "Shri Dharmasthala Manjunatheshwara College of Engineering & Technology, Dharwad, Karnataka."],
        ["SPA", "Single Page Application; a web application that interacts with the user by dynamically rewriting the page."],
        ["SQL", "Structured Query Language; domain-specific language used in programming and managing relational databases."],
        ["SRS", "Software Requirements Specification; formal specification document conforming to IEEE Std 830."],
        ["UI / UX", "User Interface / User Experience; visual interface and user interaction paradigms of the web portal."],
        ["USN", "University Seat Number; unique alphanumeric identifier assigned to each enrolled engineering student."]
    ]
    add_custom_table(doc, ["Term / Acronym", "Formal Definition"], table_1_data, [Inches(1.8), Inches(4.7)], "Table 1: Definitions, acronyms and abbreviations")

    add_heading_2(doc, "1.4 References")
    add_body_p(doc, "The following formal standards, institutional archives, academic literature, and software manuals form the basis for this specification:")
    add_bullet_p(doc, "IEEE Recommended Practice for Software Requirements Specifications, IEEE Std 830-1993, 1998.", "[1] ")
    add_bullet_p(doc, "SDM College of Engineering & Technology, 'Department of Information Science and Engineering Official Curriculum, Vision, Mission & Accreditation Guidelines,' SDMCET Institutional Academic Archive, 2024. [Online]. Available: https://sdmcet.ac.in/ug/information-science-engineering/", "[2] ")
    add_bullet_p(doc, "V. Sharma, A. Gupta, and R. Nair, 'Design and Implementation of Unified University Management Information Systems,' IEEE Transactions on Learning Technologies, vol. 15, no. 3, pp. 342-354, Jun. 2022.", "[3] ")
    add_bullet_p(doc, "L. Chen and K. Patel, 'A Scalable Microservice-Oriented ERP Framework for Technical Institutions,' International Journal of Computer Science & Information Security, vol. 19, no. 4, pp. 88-97, Apr. 2021.", "[4] ")
    add_bullet_p(doc, "M. Kumar and B. Rao, 'Web-Based Automated Attendance Monitoring and Continuous Evaluation Analytics,' in Proc. IEEE Int. Conf. on Computing, Communication and Automation (ICCCA), pp. 210-215, 2023.", "[5] ")
    add_bullet_p(doc, "E. Williams, D. Miller, and S. Taylor, 'Securing Multi-Tenant Educational Web Portals Using Stateless JSON Web Tokens (JWT),' ACM Computing Surveys, vol. 53, no. 5, pp. 101-115, Oct. 2020.", "[6] ")
    add_bullet_p(doc, "C. Walls, Spring in Action, 6th ed., Shelter Island, NY, USA: Manning Publications, 2022.", "[7] ")
    add_bullet_p(doc, "A. Banks and E. Porcello, Learning React: Modern Patterns for Developing React Applications, 2nd ed., Sebastopol, CA: O'Reilly Media, 2020.", "[8] ")
    add_bullet_p(doc, "World Wide Web Consortium (W3C), 'Web Content Accessibility Guidelines (WCAG) 2.1,' W3C Recommendation, Jun. 2018.", "[9] ")
    add_bullet_p(doc, "Internet Engineering Task Force (IETF), 'JSON Web Token (JWT),' RFC 7519, May 2015.", "[10] ")

    add_heading_2(doc, "1.5 Overview")
    add_body_p(doc, "The remainder of this specification is organized as follows: Section 2 provides an overall description of the product perspective, architectural context, hardware/software/communications interfaces, product functions, user characteristics, operating constraints, and requirement apportioning. Section 3 specifies all specific external interface requirements, detailed functional requirement modules (3.2.1 through 3.2.15), performance targets, logical database designs, design constraints, and software system attributes. Section 4 outlines the change management process and document revision history.")

    # ==========================================
    # SECTION 2: THE OVERALL DESCRIPTION
    # ==========================================
    add_heading_1(doc, "2. The Overall Description")
    
    add_heading_2(doc, "2.1 Product Perspective")
    add_body_p(doc, "The ISE Department Web Portal and Academic Management System is a self-contained, three-tier enterprise web application tailored specifically for the Department of Information Science & Engineering at SDMCET, Dharwad. While the system operates independently to manage granular academic workflows within the department, it also serves as the dedicated public digital gateway that bridges external institutional communication with internal governance.")
    add_body_p(doc, "Figure 1 illustrates the high-level context diagram of the system, depicting the portal as a centralized black box interacting with its external actors: Prospective Students & Public Visitors, Enrolled Students, Teaching Faculty Members, and the Head of the Department (HOD) / Administrative Authority.")

    add_figure_image(doc, "fig1_context_diagram.png", "Figure 1: Context Diagram of ISE Department Web Portal (Level 0 DFD)", width_in=6.2)

    add_body_p(doc, "Table 2 contrasts the proposed system against legacy manual or uncoordinated departmental communication channels currently prevalent in educational departments.")

    table_2_data = [
        ["Departmental Visibility", "Embedded as static, neglected sub-pages on bulky college websites; updates take weeks.", "Autonomous, reactive public showcase updated directly by department administrators."],
        ["Attendance Tracking", "Recorded on manual paper registers; prone to arithmetic errors and lost ledgers.", "Role-based digital attendance logging with instant percentage calculation and shortage flags."],
        ["Internal Marks (CIE)", "Distributed via printed score sheets or pinned paper notices; high risk of tampering.", "Centralized internal assessment marks repository with confidential, individualized student view."],
        ["Resource Distribution", "Dispersed haphazardly across WhatsApp, Telegram, or email; links expire and get lost.", "Semester-indexed digital course repository for permanent access to notes, slides, and lab manuals."],
        ["Circular Dissemination", "Relies on physical notice boards and word-of-mouth; absent students miss critical deadlines.", "Real-time announcement board with high-priority visual badges and immediate web visibility."],
        ["Accreditation Readiness", "Laborious manual compilation of faculty credentials and marks sheets for NBA/NAAC audits.", "Single-click export of structured student evaluation registers and faculty research credentials."]
    ]
    add_custom_table(doc, ["Operational Aspect", "Existing / Manual Approach", "Proposed ISE Department Portal"], table_2_data, [Inches(1.5), Inches(2.5), Inches(2.5)], "Table 2: Comparison of ISE Portal with existing departmental approaches")

    add_body_p(doc, "Table 3 summarizes key research findings and practical gaps identified during the literature survey, establishing the theoretical and architectural rationale for the chosen technology stack.")

    table_3_data = [
        ["Sharma et al. [3]", "Demonstrated centralized data stores for campus administrative automation using LAMP stack.", "Lacks single-page application responsiveness; monolithic design with poor separation of concerns."],
        ["Chen & Patel [4]", "Explored microservice ERP architectures for large-scale multi-campus technical institutions.", "Excessive operational overhead, container complexity, and high memory footprint for single departments."],
        ["Kumar & Rao [5]", "Validated web-based attendance percentage algorithms and automated shortage alert matrices.", "Employed SQLite database which fails under concurrent student write/read loads during peak hours."],
        ["Williams et al. [6]", "Proved that stateless JSON Web Tokens (JWT) eliminate server session affinity in educational portals.", "NoSQL document stores produced data anomalies when enforcing rigid relational marks schemes."]
    ]
    add_custom_table(doc, ["Literature Ref.", "Key Architectural Finding", "Identified Practical Gap & Limitation"], table_3_data, [Inches(1.4), Inches(2.6), Inches(2.5)], "Table 3: Summary of related research from literature survey")

    add_heading_3(doc, "2.1.1 System Interfaces")
    add_body_p(doc, "The system interacts with several external systems and underlying platform components, detailed in Table 4.")

    table_4_data = [
        ["Relational Database Management System", "Provides persistent, ACID-compliant storage for student rosters, faculty credentials, attendance ledgers, marks records, and circulars.", "MySQL 8.0 server communicating via TCP/IP on port 3306 using JDBC (HikariCP connection pool)."],
        ["Client Web Browsers", "Renders the dynamic React.js frontend interface across modern desktop and mobile browsers.", "Standard W3C compliant HTML5, CSS3, ES6+ JavaScript, and Web Storage APIs (localStorage)."],
        ["Host Operating System & JVM", "Provides the runtime environment for hosting backend Spring Boot microservices and static frontend builds.", "Ubuntu Server 22.04 LTS / Windows Server with OpenJDK 17 (Java Runtime Environment)."],
        ["Local / Cloud File System", "Stores binary file uploads including course syllabus PDFs, lecture slides, question banks, and circular attachments.", "POSIX file system storage accessed via Spring MultipartFile abstractions with sanitized path resolution."]
    ]
    add_custom_table(doc, ["External System", "Functionality / Role in ISE Portal", "Interface Technical Description"], table_4_data, [Inches(1.8), Inches(2.4), Inches(2.3)], "Table 4: System interfaces")

    add_heading_3(doc, "2.1.2 Interfaces (User Interface Design)")
    add_body_p(doc, "The user interface is engineered as a responsive Single Page Application (SPA) utilizing React.js and Tailwind CSS. The design adheres strictly to the following principles:")
    add_bullet_p(doc, "Public Department Showcase: Clean, modern aesthetic utilizing SDMCET institutional blue (#003366) and white backgrounds, responsive flexbox/grid layouts, card-based faculty directories, collapsible syllabus accordions, and interactive event carousels.", "Public Tier: ")
    add_bullet_p(doc, "Authenticated Faculty Console: High-density data tables for rapid attendance marking (checkboxes for Present/Absent with 'Mark All Present' quick toggles), tabular input matrices for CIE test marks, drag-and-drop file upload zones for lecture notes, and clear status modals.", "Faculty Console: ")
    add_bullet_p(doc, "Student Self-Service Dashboard: Card-based visual analytics displaying overall attendance percentage, color-coded threshold badges (Green for >=75%, Red for <75% shortage alert), categorized subject mark rosters, download buttons for notes, and urgent circular ribbons.", "Student Console: ")

    add_heading_3(doc, "2.1.3 Hardware Interfaces")
    add_body_p(doc, "The web portal interacts with standard network interface controllers (NIC) of client devices and server hosts over standard 100/1000 Mbps Ethernet or 802.11ac/ax Wi-Fi. No specialized hardware peripherals are required.")

    add_heading_3(doc, "2.1.4 Software Interfaces")
    add_body_p(doc, "Table 5 delineates the required software components and runtime packages forming the operational environment of the ISE Department Portal.")

    table_5_data = [
        ["React.js Framework", "React 18.x", "Client-side component rendering and Virtual DOM state management.", "Meta Open Source"],
        ["Tailwind CSS", "v3.4+", "Utility-first responsive CSS styling framework.", "Tailwind Labs"],
        ["Axios HTTP Client", "v1.6+", "Promise-based HTTP client for dispatching asynchronous REST requests with JWT interceptors.", "Axios Community"],
        ["Java Development Kit", "OpenJDK 17 LTS", "Backend programming language runtime and execution environment.", "Oracle / Eclipse Adoptium"],
        ["Spring Boot Framework", "v3.2+", "Enterprise backend framework for dependency injection, REST controllers, and MVC.", "VMware Tanzu"],
        ["Spring Security & jjwt", "v6.2+ / 0.11+", "Role-based authentication, stateless session filter chain, and JWT token parsing.", "Spring Community"],
        ["Hibernate / Spring Data JPA", "v6.4+", "Object-Relational Mapping (ORM) and automated SQL query generation.", "Hibernate Community"],
        ["MySQL Database Server", "v8.0+", "ACID-compliant relational database management system with InnoDB storage engine.", "Oracle Corporation"]
    ]
    add_custom_table(doc, ["Software Component", "Version / Spec", "Operational Responsibility", "Provider / Source"], table_5_data, [Inches(1.8), Inches(1.1), Inches(2.4), Inches(1.2)], "Table 5: Software interfaces")

    add_heading_3(doc, "2.1.5 Communications Interfaces")
    add_body_p(doc, "All communications between the React client and the Spring Boot backend utilize standard HTTPS (Hypertext Transfer Protocol Secure) over TCP port 443 (or HTTP over port 8080 during local testing). All data exchange payloads are formatted as lightweight JSON objects adhering to standard REST architectural conventions. File downloads utilize MIME-typed octet streams (`application/pdf`, `application/vnd.openxmlformats-officedocument.wordprocessingml.document`).")

    add_heading_3(doc, "2.1.6 Memory Constraints")
    add_body_p(doc, "Client devices require a minimum of 4 GB RAM, with modern browsers allocating approximately 100 MB to 250 MB of heap memory for the single-page application. Server-side, the Java Virtual Machine (JVM) hosting the Spring Boot application requires a minimum heap allocation (-Xms) of 512 MB and a maximum heap allocation (-Xmx) of 2048 MB, comfortably accommodating concurrent student and faculty sessions.")

    add_heading_3(doc, "2.1.7 Operations")
    add_body_p(doc, "The system operates unattended in continuous 24/7 web hosting mode. Routine automated tasks include database transaction commit logging, periodic automated MySQL backups (scheduled via cron jobs), and automated JWT token expiration cleanup.")

    add_heading_3(doc, "2.1.8 Site Adaptation Requirements")
    add_body_p(doc, "The portal is designed for platform-agnostic cloud or on-premises deployment. It adapts seamlessly to variable network conditions through responsive client-side caching, GZIP asset compression, and database indexing on frequently queried columns (such as student USN, course ID, and attendance dates).")

    add_heading_2(doc, "2.2 Product Functions")
    add_body_p(doc, "The major functions of the ISE Department Portal correspond to the fifteen modules established in the project methodology. They are summarized in Table 6.")

    table_6_data = [
        ["1", "User Authentication", "Stateless login for students and faculty using JWT bearer tokens and role authorization."],
        ["2", "Developer / User Profile", "Profile retrieval and update for faculty qualifications, research credentials, and student contacts."],
        ["3", "Public Department Showcase", "Display institutional heritage, Vision, Mission, PEOs, POs, and accreditation statements."],
        ["4", "Faculty Directory Hub", "Public faculty roster with designations, research areas, email contacts, and publication links."],
        ["5", "Placement Records", "Historical campus recruitment statistics, salary package tiers, and visiting recruiting partners."],
        ["6", "Department Events", "Technical symposiums, hackathons, faculty development programs, and guest lecture archives."],
        ["7", "Curriculum & Syllabus", "Scheme-wise subject matrices, syllabus PDF downloads, and academic credit distribution."],
        ["8", "Timetable Management", "Semester lecture schedules, classroom allocations, and weekly period timetables."],
        ["9", "Attendance Management", "Period-wise daily student attendance recording, aggregate calculations, and shortage alerts."],
        ["10", "Continuous Evaluation (CIE)", "CIE test and assignment score entry, marks editing, and student confidential performance view."],
        ["11", "Study Resources Repository", "Upload, search, filter, and download of lecture notes, slides, question banks, and lab manuals."],
        ["12", "Department Circulars", "Broadcast of urgent departmental notices, exam alerts, and academic circulars."],
        ["13", "Student Feedback System", "Anonymous student course and faculty teaching evaluation with aggregated rating analytics."],
        ["14", "Role-Based Dashboards", "Centralized operational hubs tailored for faculty instruction and student academic progress."],
        ["15", "System Validation & Audit", "Server-side request validation, exception handling, data sanitization, and security logging."]
    ]
    add_custom_table(doc, ["Module", "Product Function", "Functional Scope & Summary"], table_6_data, [Inches(0.8), Inches(2.2), Inches(3.5)], "Table 6: Summary of product functions")

    add_body_p(doc, "Figure 2 illustrates the Use-Case Diagram of the system, depicting how external actors interact with the core product functions.")
    add_figure_image(doc, "fig2_usecase_diagram.png", "Figure 2: Use-Case Diagram of ISE Department Web Portal & Academic Management System", width_in=6.2)

    add_body_p(doc, "Figure 3 details the Three-Tier Enterprise System Architecture, illustrating the clean decoupling between the React.js Presentation Tier, the Spring Boot Business Logic Tier, and the MySQL Database Storage Tier.")
    add_figure_image(doc, "fig3_architecture_diagram.png", "Figure 3: Three-Tier Enterprise System Architecture of ISE Department Portal", width_in=6.2)

    add_heading_2(doc, "2.3 User Characteristics")
    add_body_p(doc, "The system serves four distinct user classes, characterized in Table 7.")

    table_7_data = [
        ["General Public / Prospective Aspirants", "Open Public (Unauthenticated)", "Basic computer and web browsing literacy; seeks general information regarding the ISE department, faculty, placements, and syllabus.", "Occasional / Admissions Season"],
        ["Enrolled Students", "Authenticated Student (Read-Only)", "Intermediate digital literacy; expects intuitive mobile/desktop interfaces to track real-time attendance, test marks, lecture notes, and circulars.", "Daily / Multiple Times per Week"],
        ["Teaching Faculty Members", "Authenticated Faculty (CRUD Updates)", "High computer proficiency; requires rapid, low-friction data entry interfaces for daily attendance logging, marks uploading, and notes sharing.", "Daily during active teaching semesters"],
        ["Head of Department (HOD) / Admin", "Authenticated Administrator (Full Access)", "High academic and administrative domain knowledge; monitors aggregate department health, reviews feedback analytics, and exports audit records.", "Weekly / Semester End / Audit Cycles"]
    ]
    add_custom_table(doc, ["User Class", "Access Authority", "Technical Competence & Operational Expectations", "Usage Frequency"], table_7_data, [Inches(1.5), Inches(1.5), Inches(2.3), Inches(1.2)], "Table 7: User characteristics")

    add_heading_2(doc, "2.4 Constraints")
    add_body_p(doc, "The development and operation of the ISE Department Portal are governed by the following constraints:")
    add_bullet_p(doc, "The system must utilize React.js for the dynamic frontend, Java Spring Boot for backend REST microservices, and MySQL for relational persistent storage, as stipulated in the approved minor project synopsis.", "Architectural Constraint: ")
    add_bullet_p(doc, "The backend must strictly enforce stateless session handling using JSON Web Tokens (JWT) signed with HMAC-SHA256, without relying on server-side HTTP session state.", "Security Constraint: ")
    add_bullet_p(doc, "All client-side components must be fully responsive, rendering legibly across desktop screens (>=1080p), tablets (>=768px), and mobile viewports (>=360px).", "Interface Constraint: ")
    add_bullet_p(doc, "Faculty and student identifiers must adhere strictly to SDMCET institutional naming conventions (e.g., student USN format '2SD23IS001').", "Domain Constraint: ")
    add_bullet_p(doc, "Student users must possess tamper-proof read-only access to academic attendance ledgers and marks rosters; under no circumstances may a student mutate grading or attendance tables.", "Authorization Constraint: ")

    add_heading_2(doc, "2.5 Assumptions and Dependencies")
    add_body_p(doc, "Table 8 enumerates the operating assumptions and external platform dependencies.")

    table_8_data = [
        ["A-1", "Operating Assumption", "Enrolled students and faculty members have access to a connected web browser via smartphone, tablet, laptop, or desktop computer."],
        ["A-2", "Operating Assumption", "Department course codes, syllabus schemes, and student rosters are finalized prior to the commencement of active semester attendance logging."],
        ["D-1", "External Dependency", "Availability of a reliable MySQL 8.0 server instance with persistent storage and InnoDB transaction engine support."],
        ["D-2", "External Dependency", "Active network connectivity between the client browser and the server hosting the Spring Boot REST services over port 443 / 8080."],
        ["D-3", "External Dependency", "Modern browser support for ECMAScript 6, CSS Flexbox/Grid, and standard HTML5 File APIs for document uploads."]
    ]
    add_custom_table(doc, ["ID", "Category", "Assumption / Dependency Description"], table_8_data, [Inches(0.8), Inches(1.8), Inches(3.9)], "Table 8: Assumptions and dependencies")

    add_heading_2(doc, "2.6 Apportioning of Requirements")
    add_body_p(doc, "To ensure structured incremental implementation across the academic semester, system requirements are apportioned across three defined project phases, summarized in Table 9.")

    table_9_data = [
        ["Phase 1 (Core Foundation)", "Modules 1, 3, 4, 7, 15", "Database schema creation; Spring Security JWT authentication gateway; Public institutional showcase (Vision, Mission, PEOs, Faculty Directory); Syllabus and course catalog views.", "Completed (Milestone 1)"],
        ["Phase 2 (Academic Governance)", "Modules 8, 9, 10, 11, 12", "Period-wise attendance recording and automated percentage calculator; Shortage alert generation (<75%); CIE marks entry and marks sheet exports; Study materials repository upload/download.", "Active (Milestone 2)"],
        ["Phase 3 (Analytics & Audit)", "Modules 2, 5, 6, 13, 14", "Placement archive and recruiter statistics; Department symposiums and event galleries; Student anonymous feedback system; Centralized Faculty and Student Dashboards; NBA audit export reports.", "Scheduled (Milestone 3)"]
    ]
    add_custom_table(doc, ["Development Phase", "Target Functional Modules", "Scope of Implementation Deliverables", "Status / Target Milestone"], table_9_data, [Inches(1.4), Inches(1.3), Inches(2.6), Inches(1.2)], "Table 9: Proposed apportioning of requirements across phases")

    doc.add_page_break()

    # ==========================================
    # SECTION 3: SPECIFIC REQUIREMENTS
    # ==========================================
    add_heading_1(doc, "3. Specific Requirements")
    add_body_p(doc, "This section specifies all technical details, external interfaces, functional modules, logical database entities, and software quality attributes required for the complete realization of the ISE Department Portal.")

    add_heading_2(doc, "3.1 External Interfaces")
    add_body_p(doc, "Table 10 categorizes the user interface input and output data flows across the major portal views.")

    table_10_data = [
        ["Authentication Modal", "Username/USN, Password, Selected Role", "JWT Bearer Token, User Profile Payload, Error Toast Notifications"],
        ["Public Department Hub", "Menu selections, Search queries, Filter clicks", "Rendered Vision/Mission text, Faculty bio cards, Placement graphs, Event galleries"],
        ["Attendance Marking View", "Course ID, Date, Class Hour, Present/Absent status checkboxes", "Submission confirmation toast, Updated class attendance percentage, Shortage badges"],
        ["CIE Marks Entry Console", "Course ID, Assessment Type (IA1/IA2/IA3/Assignment), Student test scores", "Marks validation status, Class average score, Highest mark indicator, Exportable PDF sheet"],
        ["Study Resources Hub", "Semester filter, Course code, Module unit, File drag-and-drop", "Paginated resource cards, File download stream, Upload progress indicator"],
        ["Circular Broadcast View", "Title, Body text, Category tag, Urgency level flag, Expiry date", "Published circular card with high-priority visual banner, Delete confirmation"],
        ["Feedback Submission Form", "Course ID, Faculty ID, Metric ratings (1 to 5 stars), Anonymous comments", "Acknowledgement modal, Aggregated faculty feedback bar charts (Admin view)"]
    ]
    add_custom_table(doc, ["UI Screen / View", "User Inputs / Interactive Actions", "System Outputs / Visual Feedback"], table_10_data, [Inches(1.8), Inches(2.3), Inches(2.4)], "Table 10: User interface inputs and outputs")

    add_body_p(doc, "The following tables (Table 11 through Table 15) specify all 37 REST API endpoints implemented by the Spring Boot backend, categorizing each endpoint by HTTP method, input payload, returned output, and functional purpose (matching the verified API survey).")

    # Table 11: Auth & Profile
    table_11_data = [
        ["/api/auth/login", "POST", "Username / USN, Password", "JWT auth token, User role, Profile summary", "Authenticate student or faculty member and issue JWT"],
        ["/api/auth/me", "GET", "Bearer JWT token", "User identity, Role, Permissions", "Retrieve currently authenticated user profile"],
        ["/api/auth/logout", "POST", "Auth token", "Logout status confirmation", "End authenticated session and invalidate JWT token"],
        ["/api/auth/change-password", "PUT", "Auth token, Old password, New password", "Password change confirmation", "Update user account login credentials"],
        ["/api/profile", "PUT", "Auth token, Contact details, Profile updates", "Updated profile details", "Update faculty qualifications or student contact details"]
    ]
    add_custom_table(doc, ["API Endpoint", "Method", "Input", "Output", "Purpose"], table_11_data, [Inches(1.5), Inches(0.8), Inches(1.6), Inches(1.4), Inches(1.2)], "Table 11: API endpoints — Authentication & User Profile Management")

    # Table 12: Public Showcase
    table_12_data = [
        ["/api/public/department/about", "GET", "None", "Vision, Mission, PEOs, POs, About ISE", "Retrieve department overview and accreditation statements"],
        ["/api/public/faculty", "GET", "Designation, Research area", "Faculty member directory list", "Retrieve public directory of ISE faculty profiles"],
        ["/api/public/faculty/{id}", "GET", "Faculty ID", "Faculty bio, Qualifications, Research publications, Email", "View comprehensive profile of a specific faculty member"],
        ["/api/public/placements", "GET", "Academic year, Company filter", "Placement statistics, Recruiter list, Salary packages", "View department placement history and recruiting companies"],
        ["/api/public/events", "GET", "Event type, Academic year", "Event archives, Seminar list, Workshop gallery", "Browse departmental technical symposiums and guest lectures"],
        ["/api/public/events/{id}", "GET", "Event ID", "Complete event schedule, Guest speakers, Gallery photos", "View details and media of a specific departmental event"]
    ]
    add_custom_table(doc, ["API Endpoint", "Method", "Input", "Output", "Purpose"], table_12_data, [Inches(1.6), Inches(0.8), Inches(1.4), Inches(1.4), Inches(1.3)], "Table 12: API endpoints — Department Showcase & Public Information")

    # Table 13: Scheme, Syllabus & Timetable
    table_13_data = [
        ["/api/academics/syllabus", "GET", "Semester, Scheme (e.g., 2022 Scheme)", "Subject list, Syllabus PDF URLs, Credit distribution", "Retrieve academic scheme and course syllabus documents"],
        ["/api/academics/courses", "GET", "Semester, Department", "Course offerings, Subject codes, Assigned faculty", "List active semester courses and subject-faculty mappings"],
        ["/api/academics/timetable", "GET", "Semester, Section, Academic year", "Weekly lecture schedule matrix, Room numbers", "View class timetable and lecture schedule breakdown"],
        ["/api/academics/timetable", "POST", "Auth token (Faculty), Semester, Section, Timetable payload", "Upload confirmation, Timetable ID", "Create or update semester class timetable schedule"]
    ]
    add_custom_table(doc, ["API Endpoint", "Method", "Input", "Output", "Purpose"], table_13_data, [Inches(1.6), Inches(0.8), Inches(1.5), Inches(1.4), Inches(1.2)], "Table 13: API endpoints — Academic Scheme, Syllabus & Timetable")

    # Table 14: Attendance Subsystem
    table_14_data = [
        ["/api/attendance/mark", "POST", "Auth token (Faculty), Course ID, Date, Hour, Student attendance records", "Submission status, Number of records logged", "Record daily period-wise class attendance for students"],
        ["/api/attendance/update", "PUT", "Auth token (Faculty), Attendance ID, Updated status (P/A), Reason", "Updated attendance record confirmation", "Correct or modify previously recorded student attendance"],
        ["/api/attendance/course/{courseId}", "GET", "Auth token (Faculty), Course ID, Date range", "Cumulative attendance register, Session dates", "View complete course attendance sheet and aggregate logs"],
        ["/api/attendance/student/me", "GET", "Auth token (Student), Semester", "Subject-wise attendance %, Shortage alerts", "Retrieve real-time attendance percentage for logged-in student"],
        ["/api/attendance/shortage-list", "GET", "Auth token (Faculty/HOD), Course ID, Threshold % (75%)", "List of detained / at-risk students", "Generate shortage alert list for students below 75% attendance"]
    ]
    add_custom_table(doc, ["API Endpoint", "Method", "Input", "Output", "Purpose"], table_14_data, [Inches(1.6), Inches(0.8), Inches(1.5), Inches(1.4), Inches(1.2)], "Table 14: API endpoints — Attendance Management Subsystem")

    # Table 15: Marks, Resources, Circulars, Feedback & Analytics
    table_15_data = [
        ["/api/marks/entry", "POST", "Auth token (Faculty), Course ID, Assessment type, Scores", "Submission status, Recorded count", "Enter continuous internal assessment test and assignment marks"],
        ["/api/marks/update", "PUT", "Auth token (Faculty), Marks ID, Revised score", "Updated mark status confirmation", "Edit or correct submitted internal assessment marks"],
        ["/api/marks/course/{courseId}", "GET", "Auth token (Faculty), Course ID, Assessment type", "Course marks roster, Class average, High score", "View class-wide internal assessment performance summary"],
        ["/api/marks/student/me", "GET", "Auth token (Student), Semester", "Subject-wise IA scores, Total CIE", "View confidential continuous internal evaluation grades"],
        ["/api/marks/report/{courseId}", "GET", "Auth token (Faculty), Course ID, Format", "Generated marks sheet report file", "Export consolidated internal marks register for NBA accreditation"],
        ["/api/resources", "GET", "Semester, Subject code, Unit filter", "Course materials list, Notes, Lab manuals", "Search and filter downloadable study materials"],
        ["/api/resources/upload", "POST", "Auth token (Faculty), Course ID, Unit, File", "Resource ID, Upload confirmation", "Upload lecture notes, presentation slides, and question banks"],
        ["/api/resources/{id}/download", "GET", "Resource ID", "Binary file stream (PDF/Doc)", "Download study resource file or laboratory manual"],
        ["/api/resources/{id}", "DELETE", "Auth token (Faculty), Resource ID", "Deletion status confirmation", "Remove obsolete or superseded course materials"],
        ["/api/announcements", "GET", "Category, Urgency flag", "Active circulars list, Attachments", "Retrieve departmental circulars and official notices"],
        ["/api/announcements", "POST", "Auth token (Faculty), Title, Content, Urgency", "Announcement ID, Publish status", "Broadcast official departmental announcement or urgent alert"],
        ["/api/announcements/{id}", "DELETE", "Auth token (Faculty), Announcement ID", "Deletion status", "Remove or archive expired departmental notice"],
        ["/api/feedback/submit", "POST", "Auth token (Student), Course ID, Faculty ID, Ratings", "Submission acknowledgement status", "Submit anonymous end-semester course and teaching feedback"],
        ["/api/feedback/course/{courseId}", "GET", "Auth token (Faculty/HOD), Course ID", "Aggregated rating metrics, Analytics", "View anonymized student feedback scores and metric breakdown"],
        ["/api/dashboard/faculty", "GET", "Auth token (Faculty)", "Assigned courses, Pending logs, Marks status", "Display centralized teaching dashboard and quick actions"],
        ["/api/dashboard/student", "GET", "Auth token (Student)", "Overall attendance %, Latest CIE marks, Notices", "Display personalized academic progress tracking dashboard"],
        ["/api/dashboard/admin", "GET", "Auth token (HOD/Admin), Academic year", "Total students, Faculty count, Placement %", "Display executive departmental analytics and accreditation overview"]
    ]
    add_custom_table(doc, ["API Endpoint", "Method", "Input", "Output", "Purpose"], table_15_data, [Inches(1.6), Inches(0.8), Inches(1.5), Inches(1.3), Inches(1.3)], "Table 15: API endpoints — CIE Marks, Study Materials, Circulars & Analytics")

    add_heading_2(doc, "3.2 Functions")
    add_body_p(doc, "The following fifteen subsections (3.2.1 through 3.2.15) detail the functional requirements governing each system module. Each requirement is assigned a unique tracking identifier, functional description, and traceability source.")

    # Table 16: FR User Auth
    add_heading_3(doc, "3.2.1 User Authentication & Role Validation")
    t16_data = [
        ["AUTH-01", "The system shall authenticate faculty members using their registered employee username and password.", "Synopsis §3.2, Table 5"],
        ["AUTH-02", "The system shall authenticate enrolled students using their valid University Seat Number (USN) and password.", "Synopsis §3.2, Table 5"],
        ["AUTH-03", "Upon successful credential verification, the system shall issue a cryptographically signed JSON Web Token (JWT) containing the user ID, role claim, and a 24-hour expiration timestamp.", "IEEE Std 830, Ref. [6]"],
        ["AUTH-04", "The system shall intercept all incoming authenticated API requests and validate the Bearer JWT before delegating execution to service controllers.", "Synopsis §3.1, Figure 1"],
        ["AUTH-05", "The system shall reject requests possessing expired, malformed, or tampered tokens with HTTP 401 Unauthorized status.", "Ref. [6], RFC 7519"],
        ["AUTH-06", "The system shall provide a secure password change endpoint requiring validation of the current password prior to updating.", "Security Best Practices"]
    ]
    add_custom_table(doc, ["ID", "Functional Requirement Description", "Source / Reference"], t16_data, [Inches(1.0), Inches(4.3), Inches(1.2)], "Table 16: Functional requirements — User Authentication")

    # Table 17: FR Profile
    add_heading_3(doc, "3.2.2 User Profile Management")
    t17_data = [
        ["PROF-01", "The system shall permit authenticated users to retrieve their complete profile information via the /api/profile endpoint.", "API Survey Table 11"],
        ["PROF-02", "The system shall allow faculty members to update their academic qualifications, research areas, and office contact information.", "Synopsis §3.2, Table 5"],
        ["PROF-03", "The system shall restrict student profile edits to verified contact numbers and residential addresses, preventing student mutation of USN or enrolled semester.", "Data Integrity Mandate"],
        ["PROF-04", "The system shall sanitize and validate all profile update inputs against cross-site scripting (XSS) patterns.", "Security Standards"],
        ["PROF-05", "The system shall maintain an audit timestamp recording the last profile modification date and modifying user ID.", "Audit Compliance"]
    ]
    add_custom_table(doc, ["ID", "Functional Requirement Description", "Source / Reference"], t17_data, [Inches(1.0), Inches(4.3), Inches(1.2)], "Table 17: Functional requirements — User Profile Management")

    # Table 18: FR Public Showcase
    add_heading_3(doc, "3.2.3 Public Department Showcase")
    t18_data = [
        ["PUB-01", "The system shall publicly display the official SDMCET ISE Department Overview, Vision, and Mission statements without requiring user login.", "Synopsis §1.1, Ref. [2]"],
        ["PUB-02", "The system shall render all 12 Program Outcomes (POs) and Program Educational Objectives (PEOs) conforming to NBA accreditation criteria.", "Ref. [2], NBA Criteria"],
        ["PUB-03", "The system shall provide responsive navigation bars and footers with official institutional links and departmental contact coordinates.", "Synopsis §1.1"],
        ["PUB-04", "The public showcase shall achieve initial page rendering within 1.5 seconds on standard broadband connections.", "Synopsis Table 2"],
        ["PUB-05", "The system shall support client-side routing allowing direct URL bookmarking of public sub-sections.", "React Architecture"],
        ["PUB-06", "The portal shall maintain accessibility compliance conforming to WCAG 2.1 Level AA contrast standards.", "Ref. [9]"]
    ]
    add_custom_table(doc, ["ID", "Functional Requirement Description", "Source / Reference"], t18_data, [Inches(1.0), Inches(4.3), Inches(1.2)], "Table 18: Functional requirements — Public Department Showcase")

    # Table 19: FR Faculty Directory
    add_heading_3(doc, "3.2.4 Faculty Directory & Credentials")
    t19_data = [
        ["FAC-01", "The system shall maintain a public directory of all ISE teaching faculty members, categorized by designation (Professor, Associate Professor, Assistant Professor).", "Synopsis §1.1, Ref. [2]"],
        ["FAC-02", "The system shall display each faculty member's profile picture, educational qualifications, research interests, and institutional email address.", "Ref. [2]"],
        ["FAC-03", "The system shall allow visitors to filter the faculty directory by specialization area (e.g., Artificial Intelligence, Cyber Security, Cloud Computing).", "API Survey Table 12"],
        ["FAC-04", "The system shall display external links to Google Scholar, Scopus, or ORCID profiles where provided by faculty.", "Academic Showcase"],
        ["FAC-05", "The system shall provide authorized administrators with an interface to add, update, or archive faculty records upon institutional staffing changes.", "Administrative Scope"]
    ]
    add_custom_table(doc, ["ID", "Functional Requirement Description", "Source / Reference"], t19_data, [Inches(1.0), Inches(4.3), Inches(1.2)], "Table 19: Functional requirements — Faculty Directory & Credentials")

    # Table 20: FR Placements
    add_heading_3(doc, "3.2.5 Placement Statistics & Recruiter Archive")
    t20_data = [
        ["PLC-01", "The system shall publicly display historical campus placement statistics for the ISE Department across recent graduating batches.", "Synopsis §1.1"],
        ["PLC-02", "The system shall display total placement percentage, highest salary package, average package, and total job offers received.", "Accreditation KPI"],
        ["PLC-03", "The system shall render a searchable directory of major recruitment partners (e.g., TCS, Infosys, Cisco, Accenture).", "Admissions Outreach"],
        ["PLC-04", "The system shall allow filtering of placement metrics by academic year to demonstrate year-over-year departmental growth.", "API Survey Table 12"]
    ]
    add_custom_table(doc, ["ID", "Functional Requirement Description", "Source / Reference"], t20_data, [Inches(1.0), Inches(4.3), Inches(1.2)], "Table 20: Functional requirements — Placement Statistics & Recruiter Archive")

    # Table 21: FR Events
    add_heading_3(doc, "3.2.6 Department Events & Technical Symposiums")
    t21_data = [
        ["EVT-01", "The system shall display departmental event archives encompassing technical symposiums, hackathons, workshops, and expert guest lectures.", "Synopsis §1.1"],
        ["EVT-02", "Each event record shall include event title, conducting date, coordinator name, brief overview description, and guest speaker details.", "Department Records"],
        ["EVT-03", "The system shall render a multi-image gallery for each major conducted event with modal image expansion.", "UI Specification"],
        ["EVT-04", "The system shall allow visitors to filter events by category (e.g., Student Hackathon, Faculty Development Program, Guest Lecture).", "API Survey Table 12"],
        ["EVT-05", "The system shall allow faculty coordinators to create and publish new event write-ups with accompanying event photographs.", "Synopsis §3.2"]
    ]
    add_custom_table(doc, ["ID", "Functional Requirement Description", "Source / Reference"], t21_data, [Inches(1.0), Inches(4.3), Inches(1.2)], "Table 21: Functional requirements — Department Events & Symposiums")

    # Table 22: FR Syllabus
    add_heading_3(doc, "3.2.7 Academic Curriculum & Syllabus Scheme")
    t22_data = [
        ["SYL-01", "The system shall present the complete semester-wise curriculum scheme and subject matrices for all active academic schemes (e.g., 2022 Scheme).", "Synopsis §1.1, Ref. [2]"],
        ["SYL-02", "Each subject record shall display course code, course title, lecture/tutorial/practical (L-T-P) hours, and assigned academic credits.", "Curriculum Structure"],
        ["SYL-03", "The system shall provide direct one-click PDF downloads of official syllabus documents for each listed course.", "API Survey Table 13"],
        ["SYL-04", "The system shall allow filtering of course catalogs by semester (3rd through 8th Semester ISE).", "User Accessibility"]
    ]
    add_custom_table(doc, ["ID", "Functional Requirement Description", "Source / Reference"], t22_data, [Inches(1.0), Inches(4.3), Inches(1.2)], "Table 22: Functional requirements — Academic Curriculum & Syllabus Scheme")

    # Table 23: FR Timetable
    add_heading_3(doc, "3.2.8 Academic Timetable & Scheduling")
    t23_data = [
        ["TT-01", "The system shall render weekly class timetables organized by semester, section, day of the week, and period time slots.", "Synopsis §1.1"],
        ["TT-02", "Each timetable slot shall display subject code, course instructor name, and assigned lecture hall / laboratory room number.", "Academic Workflow"],
        ["TT-03", "The system shall permit authorized faculty coordinators to upload revised timetable schedules and syllabus matrices.", "Synopsis Table 5"],
        ["TT-04", "The system shall provide students with a printable, mobile-friendly view of their current semester class timetable.", "Student Utility"]
    ]
    add_custom_table(doc, ["ID", "Functional Requirement Description", "Source / Reference"], t23_data, [Inches(1.0), Inches(4.3), Inches(1.2)], "Table 23: Functional requirements — Academic Timetable & Scheduling")

    # Table 24: FR Attendance
    add_heading_3(doc, "3.2.9 Class Attendance Tracking & Shortage Alerts")
    t24_data = [
        ["ATT-01", "The system shall provide faculty with a class attendance roster populated with enrolled students for a selected course, date, and hour slot.", "Synopsis §3.2, Table 5"],
        ["ATT-02", "The system shall permit faculty to mark individual students as Present (P) or Absent (A), featuring a 'Mark All Present' convenience toggle.", "Faculty Workflow"],
        ["ATT-03", "The system shall calculate cumulative attended classes, total conducted classes, and real-time attendance percentage for each student in the course.", "Ref. [5]"],
        ["ATT-04", "The system shall automatically flag students possessing an attendance percentage strictly below 75% with a visible Red Shortage Alert badge.", "SDMCET Academic Regs"],
        ["ATT-05", "The system shall allow faculty members to modify previously submitted attendance records within 48 hours, recording an audit modification reason.", "Data Audit Rule"],
        ["ATT-06", "The system shall provide enrolled students with immediate, read-only visibility into their subject-wise and overall attendance standings.", "Synopsis §3.2, Table 5"]
    ]
    add_custom_table(doc, ["ID", "Functional Requirement Description", "Source / Reference"], t24_data, [Inches(1.0), Inches(4.3), Inches(1.2)], "Table 24: Functional requirements — Class Attendance Tracking & Shortage Alerts")

    # Table 25: FR Marks
    add_heading_3(doc, "3.2.10 Continuous Internal Evaluation (CIE) Marks")
    t25_data = [
        ["MRK-01", "The system shall provide faculty members with an assessment scoring grid to record student scores for CIE tests (IA-1, IA-2, IA-3) and assignments.", "Synopsis §3.2, Table 5"],
        ["MRK-02", "The system shall validate entered scores against configured maximum marks, rejecting negative values or marks exceeding the ceiling.", "Input Validation"],
        ["MRK-03", "The system shall compute aggregate internal assessment averages according to SDMCET institutional continuous evaluation rules.", "Ref. [2], Autonomous Regs"],
        ["MRK-04", "The system shall provide students with confidential view-only access to their own assessment marks, preventing access to peer student scores.", "Privacy Mandate"],
        ["MRK-05", "The system shall generate class performance metrics including highest score, lowest score, and class mean average.", "Faculty Analytics"],
        ["MRK-06", "The system shall allow faculty to export finalized CIE marks registers as structured PDF documents for departmental archives and NBA evaluation.", "Accreditation Utility"]
    ]
    add_custom_table(doc, ["ID", "Functional Requirement Description", "Source / Reference"], t25_data, [Inches(1.0), Inches(4.3), Inches(1.2)], "Table 25: Functional requirements — Continuous Internal Evaluation (CIE) Marks")

    # Table 26: FR Resources
    add_heading_3(doc, "3.2.11 Course Study Materials Repository")
    t26_data = [
        ["RES-01", "The system shall allow faculty members to upload study materials (PDF, DOCX, PPT) tagged with semester, subject code, unit number, and topic title.", "Synopsis §3.2, Table 5"],
        ["RES-02", "The system shall restrict uploaded file formats to approved academic extensions and enforce a maximum single-file size limit of 25 MB.", "Storage Security"],
        ["RES-03", "The system shall allow students to search, filter, and download course notes, previous question papers, and laboratory manuals.", "Synopsis §3.2, Table 5"],
        ["RES-04", "The system shall sanitize uploaded filenames and store binary files outside the public web root to prevent arbitrary script execution.", "Security Best Practice"],
        ["RES-05", "The system shall allow faculty authors to delete or replace obsolete study resource files.", "Resource Lifecycle"]
    ]
    add_custom_table(doc, ["ID", "Functional Requirement Description", "Source / Reference"], t26_data, [Inches(1.0), Inches(4.3), Inches(1.2)], "Table 26: Functional requirements — Course Study Materials Repository")

    # Table 27: FR Announcements
    add_heading_3(doc, "3.2.12 Department Circulars & Urgent Notices")
    t27_data = [
        ["NOT-01", "The system shall allow authorized faculty and administrators to broadcast departmental circulars, exam notifications, and placement notices.", "Synopsis §3.2, Table 5"],
        ["NOT-02", "The system shall support marking circulars with an 'Urgent' priority flag, rendering high-contrast warning ribbons on student dashboards.", "Urgent Notification"],
        ["NOT-03", "Each circular record shall contain a title, descriptive message body, publication date, category tag, and optional PDF attachment.", "Information Structure"],
        ["NOT-04", "The system shall support setting an optional expiration date after which circulars are automatically archived from the active notice feed.", "Automated Lifecycle"],
        ["NOT-05", "The system shall allow authorized authors to delete or update published circulars.", "Administrative Scope"]
    ]
    add_custom_table(doc, ["ID", "Functional Requirement Description", "Source / Reference"], t27_data, [Inches(1.0), Inches(4.3), Inches(1.2)], "Table 27: Functional requirements — Department Circulars & Urgent Notices")

    # Table 28: FR Feedback
    add_heading_3(doc, "3.2.13 Student Feedback & Academic Grievance")
    t28_data = [
        ["FBK-01", "The system shall allow enrolled students to submit anonymous course and teaching feedback at designated intervals during the semester.", "Synopsis §3.2, Table 5"],
        ["FBK-02", "The feedback form shall capture numerical ratings (1 to 5 scale) across defined pedagogical criteria (course delivery, punctuality, resource sharing).", "Evaluation Metrics"],
        ["FBK-03", "The system shall guarantee strict anonymity by stripping student identity and USN from stored feedback records, preventing faculty retaliation.", "Anonymity Mandate"],
        ["FBK-04", "The system shall generate aggregated statistical feedback summaries (mean ratings, distribution charts) accessible exclusively to HOD and faculty.", "Academic Governance"]
    ]
    add_custom_table(doc, ["ID", "Functional Requirement Description", "Source / Reference"], t28_data, [Inches(1.0), Inches(4.3), Inches(1.2)], "Table 28: Functional requirements — Student Feedback & Academic Grievance")

    # Table 29: FR Dashboards
    add_heading_3(doc, "3.2.14 Academic Dashboards & Centralized Analytics")
    t29_data = [
        ["DASH-01", "The system shall render a personalized student dashboard displaying overall attendance percentage, recent assessment marks, and active circulars.", "Synopsis §3.2, Table 5"],
        ["DASH-02", "The student dashboard shall display prominent visual shortage alerts whenever attendance in any registered course falls below 75%.", "Student Alert"],
        ["DASH-03", "The system shall provide faculty with an operational dashboard highlighting assigned courses, pending attendance submissions, and student count.", "Faculty Productivity"],
        ["DASH-04", "The system shall render executive departmental metrics for HOD/Admin, including total student enrollment, faculty count, and placement percentage.", "Accreditation KPI"],
        ["DASH-05", "Dashboard summary cards shall load and render within 800 milliseconds of user login.", "Performance Target"],
        ["DASH-06", "The system shall provide one-click shortcut buttons from dashboards to frequent tasks (e.g., 'Mark Today's Attendance', 'Upload Notes').", "UX Efficiency"]
    ]
    add_custom_table(doc, ["ID", "Functional Requirement Description", "Source / Reference"], t29_data, [Inches(1.0), Inches(4.3), Inches(1.2)], "Table 29: Functional requirements — Academic Dashboards & Centralized Analytics")

    # Table 30: FR Validation & Security
    add_heading_3(doc, "3.2.15 Input Validation & Security Audit")
    t30_data = [
        ["SYS-01", "The system shall validate all incoming REST payloads against strict regular expression patterns and Hibernate Validator constraints.", "Defensive Engineering"],
        ["SYS-02", "The system shall neutralize SQL injection vulnerabilities through exclusive use of parameterized queries and Spring Data JPA / Hibernate ORM.", "OWASP Top 10"],
        ["SYS-03", "The system shall sanitize HTML and JavaScript input strings to prevent stored and reflected Cross-Site Scripting (XSS) attacks.", "OWASP Top 10"],
        ["SYS-04", "The system shall log all authentication attempts, attendance modifications, and marks updates in a centralized database audit log.", "Security Logging"],
        ["SYS-05", "The system shall catch all unhandled server exceptions and return standardized, non-leaking JSON error envelopes (timestamp, status, error, message).", "API Standard"]
    ]
    add_custom_table(doc, ["ID", "Functional Requirement Description", "Source / Reference"], t30_data, [Inches(1.0), Inches(4.3), Inches(1.2)], "Table 30: Functional requirements — Input Validation and Error Handling")

    add_heading_2(doc, "3.3 Performance Requirements")
    add_body_p(doc, "Table 31 establishes the measurable performance benchmarks and SLA thresholds governing system operation.")

    table_31_data = [
        ["PR-01", "Public Page Initial Load Time", "The public landing page and static showcase sections shall achieve complete DOM rendering within 1.5 seconds on a standard 10 Mbps connection."],
        ["PR-02", "REST API Transaction Latency", "95% of all read REST API queries (attendance view, syllabus, faculty directory) shall respond in under 200 milliseconds."],
        ["PR-03", "Concurrent User Concurrency", "The backend server and database connection pool shall sustain a minimum of 200 concurrent active student sessions without HTTP 500 error generation."],
        ["PR-04", "Attendance Batch Processing", "A full classroom batch attendance submission (60-70 student records) shall be committed to the database within 500 milliseconds."],
        ["PR-05", "Document Download Throughput", "Syllabus and lecture notes PDF downloads shall commence streaming within 300 milliseconds of client request."],
        ["PR-06", "Database Query Execution Time", "Complex joins across attendance and marks tables shall execute within 50 milliseconds via indexed foreign key columns."]
    ]
    add_custom_table(doc, ["ID", "Performance Parameter", "Performance Target Benchmark & SLA"], table_31_data, [Inches(0.9), Inches(2.2), Inches(3.6)], "Table 31: Performance requirements")

    add_heading_2(doc, "3.4 Logical Database Requirements")
    add_body_p(doc, "The persistent relational database schema is structured into normalized tables to ensure referential integrity, eliminate data redundancy, and support transactional consistency. Table 32 details the logical database entities.")

    table_32_data = [
        ["USERS", "user_id (PK)", "username, email, password_hash, role (ENUM: ADMIN, FACULTY, STUDENT), is_active, created_at", "Central identity store for authentication credentials and RBAC roles."],
        ["STUDENTS", "student_id (PK)", "user_id (FK), usn (UNIQUE), full_name, semester, section, batch_year, contact_no", "Stores enrolled ISE undergraduate student records."],
        ["FACULTY", "faculty_id (PK)", "user_id (FK), employee_code (UNIQUE), name, designation, qualification, research_area, email", "Maintains teaching faculty credentials and institutional profiles."],
        ["COURSES", "course_id (PK)", "course_code (UNIQUE), course_title, semester, credits, scheme_year, syllabus_url", "Academic subject offerings and curriculum catalog."],
        ["COURSE_FACULTY", "mapping_id (PK)", "course_id (FK), faculty_id (FK), academic_year, section", "Maps faculty members to assigned teaching course sections."],
        ["ATTENDANCE_LOGS", "attendance_id (PK)", "course_id (FK), student_id (FK), faculty_id (FK), attendance_date, period_hour, status (ENUM: P, A), marked_at", "Transactional ledger of daily period-wise student class attendance."],
        ["CIE_MARKS", "mark_id (PK)", "course_id (FK), student_id (FK), faculty_id (FK), assessment_type (IA1, IA2, IA3, ASSIGNMENT), score, max_marks", "Continuous internal evaluation scores and test marks."],
        ["STUDY_RESOURCES", "resource_id (PK)", "course_id (FK), faculty_id (FK), title, unit_no, file_path, file_size, upload_date", "Metadata and disk storage paths for lecture notes, slides, and lab guides."],
        ["ANNOUNCEMENTS", "announcement_id (PK)", "author_faculty_id (FK), title, content, category, urgency (ENUM: LOW, NORMAL, URGENT), created_at, expiry_date", "Official departmental circulars and emergency alert bulletins."],
        ["FEEDBACK", "feedback_id (PK)", "course_id (FK), faculty_id (FK), rating_score (1-5), qualitative_comments, submitted_at", "Anonymous student pedagogical evaluations (no student FK stored)."]
    ]
    add_custom_table(doc, ["Entity Name", "Primary Key", "Key Attributes & Foreign Keys", "Domain Description"], table_32_data, [Inches(1.5), Inches(1.1), Inches(2.5), Inches(1.6)], "Table 32: Logical data entities")

    add_body_p(doc, "Figure 4 depicts the proposed logical data model (Entity-Relationship Diagram) showing relational associations, foreign keys, and cardinalities across all database entities.")
    add_figure_image(doc, "fig4_er_diagram.png", "Figure 4: Proposed Logical Data Model (Entity-Relationship Diagram) of ISE Portal", width_in=6.2)

    add_heading_2(doc, "3.5 Design Constraints")
    add_body_p(doc, "The system design must satisfy the following technical and architectural constraints:")
    add_bullet_p(doc, "Stateless Architecture: The Spring Boot backend must not create or rely on HTTP session state on the server; all identity claims must be extracted from the cryptographically signed JWT token accompanying each request.", "Statelessness: ")
    add_bullet_p(doc, "Relational Normalization: All database tables must be normalized to Third Normal Form (3NF) to prevent insertion, update, and deletion anomalies while preserving referential integrity via foreign key cascades.", "Database Design: ")
    add_bullet_p(doc, "Component Decoupling: The React frontend must communicate with the backend strictly through JSON REST endpoints, allowing independent deployment, testing, and lifecycle management.", "Modularity: ")

    add_heading_3(doc, "3.5.1 Standards Compliance")
    add_body_p(doc, "The software engineering deliverables shall conform to:")
    add_bullet_p(doc, "IEEE Std 830-1993 Standard for Software Requirements Specifications.", "IEEE: ")
    add_bullet_p(doc, "W3C Web Content Accessibility Guidelines (WCAG) 2.1 Level AA standards.", "W3C: ")
    add_bullet_p(doc, "IETF RFC 7519 standard for JSON Web Tokens (JWT).", "IETF: ")
    add_bullet_p(doc, "OWASP Top 10 Web Application Security Risk mitigation standards.", "OWASP: ")
    add_bullet_p(doc, "National Board of Accreditation (NBA) Tier-I Outcome Based Education (OBE) documentation requirements.", "NBA: ")

    add_heading_2(doc, "3.6 Software System Attributes")
    add_body_p(doc, "The non-functional quality attributes of the ISE Department Portal are detailed in Tables 33 through 39.")

    # Table 33: Reliability
    t33_data = [
        ["REL-01", "Database Transaction Atomicity", "All attendance and marks multi-row batch inserts shall execute within @Transactional boundaries, guaranteeing complete rollback upon partial failure."],
        ["REL-02", "Data Loss Prevention", "The MySQL database shall be configured with InnoDB engine utilizing write-ahead redo logs and daily automated SQL dump snapshots."],
        ["REL-03", "Graceful Degradation", "In the event of temporary database unavailability, the frontend shall display informative user guidance rather than raw HTTP error traces."]
    ]
    add_custom_table(doc, ["ID", "Attribute Metric", "Technical Requirement Specification"], t33_data, [Inches(1.0), Inches(2.2), Inches(3.5)], "Table 33: Reliability requirements")

    # Table 34: Availability
    t34_data = [
        ["AVL-01", "System Operational Uptime", "The web portal shall achieve an operational availability of 99.5% during active academic semester working hours."],
        ["AVL-02", "Scheduled Maintenance", "System patching and database maintenance shall be scheduled during off-peak weekend hours (22:00 to 04:00 IST) with advance notice."],
        ["AVL-03", "Auto-Restart Resilience", "The Spring Boot backend shall be managed via systemd / container restart policies, ensuring automatic service recovery within 15 seconds of process crash."]
    ]
    add_custom_table(doc, ["ID", "Attribute Metric", "Technical Requirement Specification"], t34_data, [Inches(1.0), Inches(2.2), Inches(3.5)], "Table 34: Availability requirements")

    # Table 35: Security
    t35_data = [
        ["SEC-01", "Password Cryptographic Hashing", "User passwords shall be hashed using BCrypt algorithm with a minimum work factor (cost) of 12 prior to database storage."],
        ["SEC-02", "Stateless JWT Signature", "All JWT tokens shall be digitally signed using HMAC-SHA256 with a 256-bit cryptographically secure secret key stored in environment variables."],
        ["SEC-03", "Role-Based URL Interception", "All REST endpoints under /api/attendance/mark, /api/marks/entry, and /api/resources/upload shall strictly require FACULTY or ADMIN role claims."],
        ["SEC-04", "Transport Encryption", "All communications across public and internal networks shall be encrypted via TLS 1.3 over HTTPS."],
        ["SEC-05", "Cross-Origin Resource Sharing (CORS)", "The backend CORS filter shall restrict allowed origins strictly to the authorized React client domain, blocking untrusted origin requests."]
    ]
    add_custom_table(doc, ["ID", "Attribute Metric", "Technical Requirement Specification"], t35_data, [Inches(1.0), Inches(2.2), Inches(3.5)], "Table 35: Security requirements")

    # Table 36: Maintainability
    t36_data = [
        ["MNT-01", "Layered Modular Codebase", "The backend codebase shall maintain strict layered separation: Controller, Service, Repository, Entity, and DTO layers."],
        ["MNT-02", "Component Encapsulation", "React components shall be organized into reusable modular directories (components, pages, services, context) with clean prop-type definitions."],
        ["MNT-03", "Comprehensive API Documentation", "All REST controllers shall be documented conforming to OpenAPI 3.0 / Swagger specifications and the project API summary."],
        ["MNT-04", "Standard Build Tooling", "The application shall build predictably using standard Maven (pom.xml) for backend dependencies and npm (package.json) for frontend assets."]
    ]
    add_custom_table(doc, ["ID", "Attribute Metric", "Technical Requirement Specification"], t36_data, [Inches(1.0), Inches(2.2), Inches(3.5)], "Table 36: Maintainability requirements")

    # Table 37: Portability
    t37_data = [
        ["POR-01", "Cross-Browser Compatibility", "The React frontend shall function consistently across modern Google Chrome, Mozilla Firefox, Microsoft Edge, and Apple Safari browsers."],
        ["POR-02", "Cross-Platform Execution", "The Spring Boot application and MySQL database shall run interchangeably on Ubuntu Linux, macOS, and Windows operating systems without code modification."],
        ["POR-03", "Responsive Viewport Adaptation", "The UI shall automatically reformat layouts across viewport widths ranging from 360px (mobile) to 1920px+ (desktop)."]
    ]
    add_custom_table(doc, ["ID", "Attribute Metric", "Technical Requirement Specification"], t37_data, [Inches(1.0), Inches(2.2), Inches(3.5)], "Table 37: Portability requirements")

    # Table 38 & 39
    t38_data = [
        ["Testability", "All business logic services (attendance calculation, marks aggregation) shall achieve >=80% code coverage via JUnit 5 and Mockito unit tests."],
        ["Usability", "Faculty members shall be able to complete daily attendance logging for a 60-student class in under 45 seconds using quick-marking controls."],
        ["Scalability", "The relational database schema shall support up to 1,000 enrolled students and 50 faculty accounts with negligible performance degradation."]
    ]
    add_custom_table(doc, ["Quality Attribute", "Specification Requirement"], t38_data, [Inches(1.8), Inches(4.9)], "Table 38: Other software system attributes")

    t39_data = [
        ["1", "Data Security & Role Authorization", "Essential", "Prevent unauthorized alteration of academic marks and attendance."],
        ["2", "Functional Correctness & Calculation Accuracy", "Essential", "Ensure 100% mathematical accuracy in attendance and internal marks."],
        ["3", "System Reliability & Transaction Integrity", "High", "Guaranteed persistence without data corruption or partial saves."],
        ["4", "Usability & Responsive Navigation", "High", "Intuitive user experience across both public showcase and academic portals."],
        ["5", "Performance & Low-Latency API Response", "Medium", "Sub-second response times for smooth user interactions."],
        ["6", "Maintainability & Clean Architecture", "Medium", "Straightforward codebase maintainability for future department batches."]
    ]
    add_custom_table(doc, ["Priority Rank", "Quality Characteristic", "Priority Level", "Architectural Rationale"], t39_data, [Inches(1.0), Inches(2.2), Inches(1.2), Inches(2.3)], "Table 39: Priority of quality characteristics (proposed)")

    add_heading_2(doc, "3.7 Organizing the Specific Requirements")
    add_heading_3(doc, "3.7.1 System Mode")
    add_body_p(doc, "The portal operates in two primary operational modes: (a) Public Showcase Mode, serving unauthenticated static and informational content; and (b) Authenticated Academic Mode, enforcing stateful RBAC validation across faculty and student operational workflows.")

    add_heading_3(doc, "3.7.2 User Class")
    add_body_p(doc, "Table 40 summarizes the access privileges allocated to each user class across all product functions.")

    table_40_data = [
        ["Public Visitor", "Full Access", "Read-Only", "No Access", "No Access", "No Access", "No Access", "No Access"],
        ["Enrolled Student", "Full Access", "Full Access", "Read-Only (Me)", "Read-Only (Me)", "Full Download", "Read-Only", "Submit Anonymous"],
        ["Faculty Member", "Full Access", "Full Access", "Full CRUD", "Full CRUD", "Full CRUD", "Publish / Delete", "View Aggregate"],
        ["HOD / Admin", "Full Access", "Full Access", "Full Audit", "Full Audit", "Full CRUD", "Full CRUD", "Full Analytics"]
    ]
    add_custom_table(doc, ["User Class", "Public Showcase", "Syllabus / TT", "Attendance", "CIE Marks", "Study Notes", "Circulars", "Feedback"], table_40_data, [Inches(1.3), Inches(0.8), Inches(0.8), Inches(0.8), Inches(0.8), Inches(0.8), Inches(0.8), Inches(0.8)], "Table 40: User classes and available functions")

    add_heading_3(doc, "3.7.3 Objects")
    add_body_p(doc, "Core domain entities modeled by the system include: UserAccount, StudentRecord, FacultyProfile, CourseOffering, AttendanceRegister, AssessmentRecord, StudyResource, CircularNotice, and FeedbackResponse.")

    add_heading_3(doc, "3.7.4 Feature")
    add_body_p(doc, "Table 41 cross-references core system features against their corresponding functional requirement identifiers.")

    table_41_data = [
        ["F-01", "JWT Role-Based Authentication Gateway", "AUTH-01 through AUTH-06"],
        ["F-02", "Public Institutional Department Showcase", "PUB-01 through PUB-06, FAC-01 to FAC-05, PLC-01 to PLC-04, EVT-01 to EVT-05"],
        ["F-03", "Academic Curriculum, Syllabus & Timetable", "SYL-01 through SYL-04, TT-01 through TT-04"],
        ["F-04", "Period-Wise Class Attendance Management", "ATT-01 through ATT-06"],
        ["F-05", "Continuous Internal Evaluation (CIE) Marks", "MRK-01 through MRK-06"],
        ["F-06", "Semester Course Notes & Resource Repository", "RES-01 through RES-05"],
        ["F-07", "Department Circulars & Urgent Announcements", "NOT-01 through NOT-05"],
        ["F-08", "Student Feedback & Grievance Analytics", "FBK-01 through FBK-04"],
        ["F-09", "Role-Based Dashboards & Academic Analytics", "DASH-01 through DASH-06, SYS-01 through SYS-05"]
    ]
    add_custom_table(doc, ["Feature ID", "Feature Domain Title", "Mapped Requirement Identifiers"], table_41_data, [Inches(1.0), Inches(2.7), Inches(3.0)], "Table 41: Features and requirement identifiers")

    add_heading_3(doc, "3.7.5 Stimulus")
    add_body_p(doc, "Table 42 details the system stimulus-response behaviors across typical operational events.")

    table_42_data = [
        ["User submits login credentials with valid role selection.", "Authenticates credentials against BCrypt hash, issues signed JWT token, navigates to role dashboard."],
        ["User submits invalid password or unregistered USN.", "Increments failed attempt counter, rejects request with HTTP 401, displays error toast message."],
        ["Faculty submits period attendance records for a class.", "Begins transactional insert, writes student attendance logs, updates cumulative percentages, returns HTTP 200."],
        ["Faculty enters test score exceeding maximum allowable marks.", "Rejects submission at controller level with HTTP 400 Bad Request, highlights offending input field in red."],
        ["Student accesses /api/attendance/student/me.", "Extracts USN from JWT claims, queries database, returns subject-wise percentages and shortage flags."],
        ["Student attempts unauthorized POST to faculty endpoint.", "Spring Security JWT filter blocks request immediately, generating HTTP 403 Forbidden without database query."]
    ]
    add_custom_table(doc, ["External User Stimulus / Action", "System Behavioral Response & State Transition"], table_42_data, [Inches(2.8), Inches(3.9)], "Table 42: Stimulus—response summary")

    add_heading_3(doc, "3.7.6 Response")
    add_body_p(doc, "The system delivers immediate, deterministic visual and programmatic responses to all user stimuli, ensuring users are continually appraised of transaction outcomes via status toasts, color-coded badges, and progress indicators.")

    add_heading_3(doc, "3.7.7 Functional Hierarchy")
    add_body_p(doc, "Figure 5 illustrates the Level 1 Data Flow Diagram (DFD) of the system, depicting functional decomposition, process hierarchy, data store interactions, and bidirectional information flows.")
    add_figure_image(doc, "fig5_dfd_level1.png", "Figure 5: Data Flow Diagram (DFD Level 1) of ISE Department Web Portal", width_in=6.2)

    add_heading_2(doc, "3.8 Additional Comments")
    add_body_p(doc, "Table 43 tracks open architectural items requiring confirmation with departmental authorities.")

    table_43_data = [
        ["OI-01", "SMS / Email Alerts for Attendance Shortages", "Investigate feasibility of integrating Twilio or institutional SMTP gateways for automated SMS alerts to parents when student attendance falls below 75%."],
        ["OI-02", "Direct College ERP Data Sync", "Explore future integration hooks to import semester student enrollments directly from the central SDMCET college ERP database."],
        ["OI-03", "Alumni Association Sub-Module", "Consider adding an alumni registry and interaction portal in subsequent project enhancement phases."]
    ]
    add_custom_table(doc, ["Item ID", "Topic / Open Architectural Question", "Current Status & Proposed Resolution"], table_43_data, [Inches(1.0), Inches(2.5), Inches(3.2)], "Table 43: Open items requiring confirmation")

    add_body_p(doc, "Table 44 establishes the bidirectional traceability matrix mapping project objectives to implemented software requirements.")

    table_44_data = [
        ["Objective 1: Modern Public Showcase", "Deliver an engaging, authentic digital face for SDMCET ISE department.", "PUB-01 to PUB-06, FAC-01 to FAC-05, PLC-01 to PLC-04, EVT-01 to EVT-05"],
        ["Objective 2: Role-Based Security", "Stateless, secure access boundaries between faculty and students.", "AUTH-01 to AUTH-06, PROF-01 to PROF-05, SYS-01 to SYS-05"],
        ["Objective 3: Attendance Automation", "Eliminate paper registers and automate percentage and shortage computation.", "ATT-01 to ATT-06, DASH-01 to DASH-03"],
        ["Objective 4: Internal Marks Tracking", "Centralized, confidential continuous internal assessment evaluation.", "MRK-01 to MRK-06, DASH-01 to DASH-02"],
        ["Objective 5: Resource & Circular Hub", "Organized digital library of notes and real-time circular broadcast.", "RES-01 to RES-05, NOT-01 to NOT-05"],
        ["Objective 6: Feedback & Governance", "Continuous pedagogical evaluation and accreditation audit readiness.", "FBK-01 to FBK-04, DASH-04 to DASH-06"]
    ]
    add_custom_table(doc, ["Project Objective", "Scope & Impact Target", "Traceable Software Requirement IDs"], table_44_data, [Inches(1.6), Inches(2.4), Inches(2.7)], "Table 44: Traceability of objectives to requirements")

    # ==========================================
    # SECTION 4: CHANGE MANAGEMENT PROCESS
    # ==========================================
    add_heading_1(doc, "4. Change Management Process")
    add_body_p(doc, "Any proposed modifications, additions, or deprecations to the requirements specified in this document shall be governed by a structured change management workflow. Proposed changes must be formally submitted, reviewed for architectural and schedule impact, and approved by the project guide prior to codebase modification.")

    add_body_p(doc, "Table 45 provides the standard change log template utilized to track requirement modifications.")

    table_45_data = [
        ["CR-001", "2026-10-23", "Project Lead", "Initial baseline draft of IEEE 830 SRS document.", "Approved"],
        ["CR-002", "Pending", "Faculty Reviewer", "Review of attendance shortage thresholds and audit log retention.", "Under Review"]
    ]
    add_custom_table(doc, ["Change ID", "Date", "Requestor", "Description of Proposed Requirement Modification", "Status / Resolution"], table_45_data, [Inches(1.0), Inches(1.1), Inches(1.2), Inches(2.4), Inches(1.0)], "Table 45: Change log template")

    add_body_p(doc, "Table 46 records the formal document revision history.")

    table_46_data = [
        ["1.0.0", "2026-10-23", "Project Development Team", "Initial comprehensive release of Software Requirements Specification conforming to IEEE Std 830-1993, containing 46 tables and 5 architecture diagrams."]
    ]
    add_custom_table(doc, ["Version", "Release Date", "Author / Editor", "Summary of Changes & Document Scope"], table_46_data, [Inches(0.9), Inches(1.2), Inches(1.8), Inches(2.8)], "Table 46: Document revision history")

    output_path = "ISE_Department_Portal_SRS.docx"
    doc.save(output_path)
    print(f"Successfully generated {output_path}")

if __name__ == '__main__':
    build_srs()
