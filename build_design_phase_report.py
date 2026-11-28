import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

def set_cell_props(cell, width_in=None, fill_hex=None, bold=False, font_size=9.5, align=WD_ALIGN_PARAGRAPH.LEFT):
    tcPr = cell._tc.get_or_add_tcPr()
    if width_in:
        tcW = parse_xml(f'<w:tcW {nsdecls("w")} w:w="{int(width_in * 1440)}" w:type="dxa"/>')
        tcPr.append(tcW)
    if fill_hex:
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}" w:val="clear"/>')
        tcPr.append(shd)
    
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="60" w:type="dxa"/>'
        f'<w:left w:w="100" w:type="dxa"/>'
        f'<w:bottom w:w="60" w:type="dxa"/>'
        f'<w:right w:w="100" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)
    
    for p in cell.paragraphs:
        p.alignment = align
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.1
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(font_size)
            if bold:
                r.font.bold = True

def add_figure(doc, img_path, caption_text, width_in=5.8):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(3)
    run = p.add_run()
    if os.path.exists(img_path):
        run.add_picture(img_path, width=Inches(width_in))
    else:
        p.text = f"[Diagram: {caption_text}]"
        
    cap_p = doc.add_paragraph()
    cap_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap_p.paragraph_format.space_before = Pt(3)
    cap_p.paragraph_format.space_after = Pt(12)
    r_cap = cap_p.add_run(caption_text)
    r_cap.font.name = "Times New Roman"
    r_cap.font.size = Pt(10.5)
    r_cap.font.bold = True
    r_cap.font.color.rgb = RGBColor(0, 51, 102)

def h1(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(14)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 41, 66)
    return p

def h2(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(12.5)
    r.font.bold = True
    r.font.color.rgb = RGBColor(26, 82, 118)
    return p

def h3(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(9)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(11.5)
    r.font.bold = True
    r.font.color.rgb = RGBColor(40, 55, 71)
    return p

def body(doc, text, bold_pre=None, space_after=4):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if bold_pre:
        r_pre = p.add_run(bold_pre)
        r_pre.font.name = "Times New Roman"
        r_pre.font.size = Pt(11)
        r_pre.font.bold = True
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    return p

def bullet(doc, text, bold_title=None):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2.5)
    p.paragraph_format.line_spacing = 1.15
    if bold_title:
        r_title = p.add_run(bold_title)
        r_title.font.name = "Times New Roman"
        r_title.font.size = Pt(10.5)
        r_title.font.bold = True
    r_body = p.add_run(text)
    r_body.font.name = "Times New Roman"
    r_body.font.size = Pt(10.5)
    return p

def build_report():
    doc = Document()

    # Margins: 1.0 inch all around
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
    p_soc = doc.add_paragraph()
    p_soc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_soc.paragraph_format.space_before = Pt(12)
    p_soc.paragraph_format.space_after = Pt(4)
    r_soc = p_soc.add_run("S.D.M.E Society's")
    r_soc.font.name = "Times New Roman"
    r_soc.font.size = Pt(13)
    r_soc.font.bold = True

    p_col = doc.add_paragraph()
    p_col.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_col.paragraph_format.space_before = Pt(0)
    p_col.paragraph_format.space_after = Pt(4)
    r_col = p_col.add_run("SDM COLLEGE OF ENGINEERING AND TECHNOLOGY\nDHAVALAGIRI, DHARWAD - 580002")
    r_col.font.name = "Times New Roman"
    r_col.font.size = Pt(14)
    r_col.font.bold = True
    r_col.font.color.rgb = RGBColor(0, 51, 102)

    p_aff = doc.add_paragraph()
    p_aff.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_aff.paragraph_format.space_before = Pt(0)
    p_aff.paragraph_format.space_after = Pt(12)
    r_aff = p_aff.add_run("(AN AUTONOMOUS INSTITUTION AFFILIATED TO VISVESVARAYA TECHNOLOGICAL UNIVERSITY, BELAGAVI)")
    r_aff.font.name = "Times New Roman"
    r_aff.font.size = Pt(9.5)
    r_aff.font.bold = True
    r_aff.font.color.rgb = RGBColor(80, 80, 80)

    p_dep = doc.add_paragraph()
    p_dep.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_dep.paragraph_format.space_before = Pt(8)
    p_dep.paragraph_format.space_after = Pt(28)
    r_dep = p_dep.add_run("DEPARTMENT OF INFORMATION SCIENCE & ENGINEERING")
    r_dep.font.name = "Times New Roman"
    r_dep.font.size = Pt(13)
    r_dep.font.bold = True
    r_dep.font.color.rgb = RGBColor(15, 41, 66)

    p_rep = doc.add_paragraph()
    p_rep.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_rep.paragraph_format.space_before = Pt(12)
    p_rep.paragraph_format.space_after = Pt(10)
    r_rep = p_rep.add_run("REPORT ON DESIGN PHASE")
    r_rep.font.name = "Times New Roman"
    r_rep.font.size = Pt(16)
    r_rep.font.bold = True
    r_rep.font.underline = True
    r_rep.font.color.rgb = RGBColor(180, 40, 40)

    p_proj = doc.add_paragraph()
    p_proj.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_proj.paragraph_format.space_before = Pt(10)
    p_proj.paragraph_format.space_after = Pt(36)
    r_proj = p_proj.add_run("ISE DEPARTMENT WEB PORTAL AND ACADEMIC MANAGEMENT SYSTEM")
    r_proj.font.name = "Times New Roman"
    r_proj.font.size = Pt(17)
    r_proj.font.bold = True
    r_proj.font.color.rgb = RGBColor(0, 51, 102)

    p_gui = doc.add_paragraph()
    p_gui.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_gui.paragraph_format.space_before = Pt(12)
    p_gui.paragraph_format.space_after = Pt(28)
    r_gui = p_gui.add_run("Under the guidance of\nGuide Name\nAssistant Professor / Associate Professor\nDepartment of Information Science & Engineering\nSDMCET, Dharwad")
    r_gui.font.name = "Times New Roman"
    r_gui.font.size = Pt(11)
    r_gui.font.italic = True

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(12)
    p_sub.paragraph_format.space_after = Pt(8)
    r_sub = p_sub.add_run("SUBMITTED BY:")
    r_sub.font.name = "Times New Roman"
    r_sub.font.size = Pt(11.5)
    r_sub.font.bold = True

    p_team = doc.add_paragraph()
    p_team.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_team.paragraph_format.space_before = Pt(0)
    p_team.paragraph_format.space_after = Pt(28)
    r_team = p_team.add_run("Student Name 1                              2SD23IS000\nStudent Name 2                              2SD23IS000\nStudent Name 3                              2SD23IS000\nStudent Name 4                              2SD23IS000")
    r_team.font.name = "Times New Roman"
    r_team.font.size = Pt(11)
    r_team.font.bold = True

    p_sem = doc.add_paragraph()
    p_sem.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sem.paragraph_format.space_before = Pt(12)
    p_sem.paragraph_format.space_after = Pt(0)
    r_sem = p_sem.add_run("5th Semester B.E., Academic Year 2026 - 2027")
    r_sem.font.name = "Times New Roman"
    r_sem.font.size = Pt(11.5)
    r_sem.font.bold = True

    doc.add_page_break()

    # ==========================================
    # 1. ER-DIAGRAM
    # ==========================================
    h1(doc, "1. ER-DIAGRAM")
    body(doc, "In software engineering, an Entity-Relationship model (ER model) is a conceptual data model for describing the information aspects of a business domain or its academic process requirements, in an abstract way that lends itself to ultimately being implemented in a database such as a relational SQL database. The main components of ER models are entities (things), the attributes describing them, and the relationships that exist among them. It is also a graphical representation of entities and their logical associations to each other, typically used in computing to structure and organize data within relational database management systems (RDBMS). An entity is a piece of data—an object or concept about which data is persistently stored.")

    h2(doc, "1.1 ENTITY")
    body(doc, "An entity may be defined as a thing capable of an independent existence that can be uniquely identified. An entity is an abstraction from the complexities of a real-world academic domain. When we speak of an entity, we speak of some aspect of the educational environment that can be distinguished from other aspects of the institution. An entity exists either physically or logically.")
    body(doc, "The primary entities utilized in the ISE Department Web Portal and Academic Management System (as depicted in Figure 1) are:")
    bullet(doc, "Users: Central identity entity managing login credentials, hashed passwords, active account status, and role classification (ADMIN, FACULTY, STUDENT).", "1. ")
    bullet(doc, "Students: Entity representing undergraduate students enrolled in the ISE department, uniquely identified by University Seat Number (USN), semester, section, batch year, and contact info.", "2. ")
    bullet(doc, "Faculty: Entity representing teaching faculty members, uniquely identified by employee code, name, designation, qualification, and research area.", "3. ")
    bullet(doc, "Courses: Entity representing curriculum subjects, identified by course code, course title, semester, credit units, and syllabus documentation links.", "4. ")
    bullet(doc, "Attendance_Logs: Entity recording period-wise class attendance transactions, linking student, course, faculty, date, hour slot, and Present/Absent status.", "5. ")
    bullet(doc, "CIE_Marks: Entity storing Continuous Internal Evaluation test and assignment scores, linked to student, course, assessment type, marks obtained, and maximum marks.", "6. ")
    bullet(doc, "Study_Resources: Entity maintaining lecture notes, slides, question banks, and laboratory manuals uploaded by faculty for specific course units.", "7. ")
    bullet(doc, "Announcements: Entity managing departmental circulars, event notifications, and urgent broadcast alerts.", "8. ")
    bullet(doc, "Feedback: Entity capturing anonymous student pedagogical evaluations and numerical ratings.", "9. ")

    h2(doc, "1.2 RELATION")
    body(doc, "A relationship captures how entities are related to one another. Relationships can be thought of as verbs, linking two or more nouns. In our system:")
    bullet(doc, "A User 'has a' Student profile or Faculty profile (1 : 1 relationship).", "• ")
    bullet(doc, "A Faculty member 'teaches' multiple Courses, and a Course 'is taught by' Faculty (M : N mapping via Course_Faculty).", "• ")
    bullet(doc, "A Course 'has many' enrolled Students, and a Student 'registers for' multiple Courses (M : N).", "• ")
    bullet(doc, "A Course 'contains many' Attendance_Logs and CIE_Marks (1 : N relationship).", "• ")
    bullet(doc, "A Student 'accumulates many' Attendance_Logs and CIE_Marks across subjects (1 : N relationship).", "• ")
    bullet(doc, "A Faculty member 'uploads many' Study_Resources and 'broadcasts many' Announcements (1 : N relationship).", "• ")

    add_figure(doc, "fig4_er_diagram.png", "Fig 1: ER diagram of ISE Department Web Portal and Academic Management System", width_in=5.8)

    # ==========================================
    # 2. DATA FLOW DIAGRAM
    # ==========================================
    h1(doc, "2. DATA FLOW DIAGRAM")
    body(doc, "The Data Flow Diagram (DFD) graphically models the transformation of data as it enters the system, travels through internal processing nodes, updates persistent data repositories, and produces meaningful feedback and reports for users.")

    add_figure(doc, "fig5_dfd_level1.png", "Fig 2: Data flow diagram (Level 1 DFD)", width_in=5.8)

    body(doc, "The Data Flow Diagram represented in Figure 2 shows the end-to-end flow of information across the ISE Department Portal by the following steps:")
    bullet(doc, "Public Information Retrieval: Visitors query the public department showcase (Process 1.0) to browse Vision, Mission, PEOs/POs, faculty directories, academic schemes, and placement records retrieved from Institutional Profile Store (D1).", "Step 1: ")
    bullet(doc, "User Authentication & JWT Validation: Users submit login credentials (USN/Username and password) to Process 2.0. The system verifies credentials against User Accounts (D2), validates passwords via BCrypt, and issues signed JSON Web Tokens (JWT).", "Step 2: ")
    bullet(doc, "Attendance Recording & Verification: Faculty submit daily period attendance records to Process 3.0. The system commits attendance records to the Attendance Ledger (D3) and calculates cumulative attendance percentages.", "Step 3: ")
    bullet(doc, "Automated Shortage Alert Generation: Process 3.0 continuously compares student cumulative attendance against the mandatory 75% threshold. Any student falling below 75% is dynamically flagged with an attendance shortage alert.", "Step 4: ")
    bullet(doc, "Continuous Internal Evaluation (CIE) Marks Entry: Faculty input test (IA-1, IA-2, IA-3) and assignment marks to Process 4.0. Scores are validated against score ceilings, aggregated, and stored in the CIE Marks Repository (D4).", "Step 5: ")
    bullet(doc, "Study Resource Archival & Student Download: Faculty upload course notes and lab manuals to Process 5.0, stored in Course Notes Store (D5). Students search by semester and subject to stream and download study materials.", "Step 6: ")
    bullet(doc, "Circular Broadcast: Faculty and HOD author announcements in Process 6.0, stored in Announcements Store (D6). Urgent circulars are pushed with visual banners across active student feeds.", "Step 7: ")
    bullet(doc, "Feedback Submission & Governance Analytics: Students submit anonymous course feedback to Process 7.0, stored in Feedback Store (D7). The system strips user identity and generates aggregated evaluation charts for HOD review.", "Step 8: ")

    # ==========================================
    # 3. ARCHITECTURAL DESIGN
    # ==========================================
    h1(doc, "3. ARCHITECTURAL DESIGN")
    body(doc, "The Architectural Design represents the macro-level organizational structure of the software, defining the separation of presentation, computational processing, and persistent data storage.")

    add_figure(doc, "fig3_architecture_diagram.png", "Fig 3: Architectural design (Three-Tier Enterprise Architecture)", width_in=5.8)

    body(doc, "The Architecture Design represents the flow of requests from the user to the database across three distinct, loosely coupled layers:")
    body(doc, "1. Presentation Layer (Frontend - React.js): Engineered as a dynamic Single Page Application (SPA) leveraging React 18, Tailwind CSS, and Axios. It features two specialized environments: (a) Public Institutional Hub presenting the department overview, faculty directory, syllabus, and placements; and (b) Authenticated Academic Management Portal furnishing tailored consoles for faculty updates and student self-service.")
    body(doc, "2. Business Logic Layer (Backend - Java Spring Boot): Serves as the computational engine and security boundary. It consists of Spring Security filters enforcing stateless JWT authentication, RESTful controllers exposing JSON endpoints, transactional service modules executing attendance calculations and marks validation, and Spring Data JPA / Hibernate ORM for database abstraction.")
    body(doc, "3. Database Layer (Persistent Storage - MySQL 8.0): A relational database configured with the InnoDB engine, enforcing referential integrity and ACID transaction guarantees across student profiles, course offerings, attendance ledgers, marks sheets, and learning resources.")

    # ==========================================
    # 4. CLIENT SERVER MODEL
    # ==========================================
    h1(doc, "4. CLIENT SERVER MODEL")
    body(doc, "The client-server model is a distributed communication framework of network processes among service requestors (clients) and service providers (servers). The client-server connection is established securely through TCP/IP protocols over HTTPS.")

    add_figure(doc, "design_fig4_client_server.png", "Fig 4: Client server model", width_in=5.8)

    body(doc, "Client Model:", bold_pre=None)
    bullet(doc, "User accesses the portal via web browsers (Chrome, Edge, Firefox) on laptops, desktops, or smartphones.", "• ")
    bullet(doc, "The React Single Page Application handles client-side routing, interactive state management, and form input capture.", "• ")
    bullet(doc, "Axios HTTP client intercepts outgoing requests, attaching the bearer JWT token in the Authorization header.", "• ")
    bullet(doc, "Receives JSON responses from the server and dynamically updates UI components without full page refreshes.", "• ")

    body(doc, "Server Model:", bold_pre=None)
    bullet(doc, "Spring Boot application server listens on secure HTTP/HTTPS ports.", "• ")
    bullet(doc, "Spring Security filter chain intercepts every incoming HTTP request, validates the cryptographic signature of the JWT token, extracts user roles (STUDENT, FACULTY, ADMIN), and authorizes the request.", "• ")
    bullet(doc, "REST Controllers deserialize JSON payloads and delegate execution to service components.", "• ")
    bullet(doc, "Service modules interact with the MySQL database via Spring Data JPA and Hibernate ORM over JDBC connection pools (HikariCP).", "• ")
    bullet(doc, "Server serializes domain response data into standard JSON envelopes and returns appropriate HTTP status codes (200 OK, 201 Created, 400 Bad Request, 401 Unauthorized, 403 Forbidden).", "• ")

    # ==========================================
    # 5. UML DIAGRAMS
    # ==========================================
    h1(doc, "5. UML DIAGRAMS")
    body(doc, "UML, short for Unified Modeling Language, is a standardized modeling language consisting of an integrated set of diagrams, developed to help system and software developers for specifying, visualizing, constructing, and documenting the artifacts of software systems.")
    body(doc, "Types of UML diagrams utilized in software engineering include:")
    bullet(doc, "Class diagram, Component diagram, Deployment diagram, Object diagram, Package diagram, Composite structure diagram.", "Structural UML diagrams: ")
    bullet(doc, "Use case diagram, Sequence diagram, Activity diagram, State machine diagram, Communication diagram, Timing diagram, Interaction overview diagram.", "Behavioral UML diagrams: ")

    # 5.1 CLASS DIAGRAM
    h2(doc, "5.1 CLASS DIAGRAM")
    body(doc, "In software engineering, a class diagram in the Unified Modeling Language (UML) is a type of static structure diagram that describes the structure of a system by showing the system's classes, their attributes, operations (or methods), and the relationships among the classes. It explains which class contains information and how classes collaborate.")

    add_figure(doc, "uml_class_diagram.png", "Fig 5.1: Class diagram of ISE Department Domain Model", width_in=5.8)

    body(doc, "As shown in Figure 5.1, the core domain model comprises:")
    bullet(doc, "User: Base authentication class encapsulating userId, username, passwordHash, and roleEnum, providing validatePassword() and generateJWT() methods.", "• ")
    bullet(doc, "Student: Encapsulates studentId, usn, fullName, semester, and section, providing getAttendanceSummary() and getCieScores().", "• ")
    bullet(doc, "Faculty: Encapsulates facultyId, empCode, name, designation, and qualification, providing recordAttendance(), uploadCieMarks(), and postNotice().", "• ")
    bullet(doc, "Course: Encapsulates courseId, courseCode, courseTitle, semester, and credits, providing getEnrolledStudents() and calculateClassAvg().", "• ")
    bullet(doc, "AttendanceRecord: Captures period-wise class attendance with date, hourSlot, and AttendanceStatus.", "• ")
    bullet(doc, "CIEMarks: Manages continuous evaluation test scores, marksObtained, and maxMarks.", "• ")
    bullet(doc, "StudyResource: Manages downloadable course notes, slides, and syllabus documents.", "• ")
    bullet(doc, "Announcement: Manages official circular notices and priority urgency flags.", "• ")
    bullet(doc, "Feedback: Captures anonymous numerical pedagogical ratings and comments.", "• ")

    # 5.2 ADVANCED STATE DESIGN
    h2(doc, "5.2 ADVANCED STATE DESIGN")
    body(doc, "A state diagram is a directed graph whose nodes represent states and whose directed arcs represent transitions between states caused by events. A state diagram specifies the state sequences caused by event sequences. State names must be unique within the scope of the state diagram. All objects in a class execute the state diagram for that class, which models their common behavioral lifecycle. It provides a detailed picture of how a specific entity changes states throughout its operational existence.")
    body(doc, "AGGREGATION CONCURRENCY: In a multifaceted academic portal, the overall system state represents an aggregate of concurrent sub-states: user authentication state, student attendance standing state, CIE marks evaluation state, and announcement lifecycle state. Transitions in one subsystem depend on another object being in a valid state (e.g., marks entry requires faculty in Authenticated Active state).")

    body(doc, "The following figures illustrate the advanced state models across core portal dimensions:")

    add_figure(doc, "design_fig5_2_1_auth_state.png", "Fig 5.2.1: User Authentication & Session State Model", width_in=5.8)
    body(doc, "Figure 5.2.1 illustrates the authentication state lifecycle: starting from Logged Out, user credential submission initiates the Authenticating state. Valid credentials issue a signed JWT transitioning to Authenticated Active state, which transitions to Session Expired after 24 hours or Logged Out upon explicit sign-out.")

    add_figure(doc, "uml_state_diagram.png", "Fig 5.2.2: Student Attendance Standing Lifecycle State Model", width_in=5.8)
    body(doc, "Figure 5.2.2 details the attendance standing lifecycle: starting at Enrolled Active (100% attendance), consistent attendance maintains Good Standing (>=85%). Absenteeism transitions the student to Warning Standing (75% to 84%), while falling strictly below 75% triggers the Shortage Alert / Detained state with red warning badges.")

    add_figure(doc, "design_fig5_2_3_cie_state.png", "Fig 5.2.3: Continuous Internal Evaluation (CIE) Marks Lifecycle State Model", width_in=5.8)
    body(doc, "Figure 5.2.3 shows the internal assessment marks state machine: starting from Assessment Created (IA-1, IA-2, IA-3), transitioning to Marks Draft Entry, Validated & Saved after ceiling score checks, Published to Student for confidential inspection, and finally NBA Audit Archived.")

    add_figure(doc, "design_fig5_2_4_circular_state.png", "Fig 5.2.4: Department Circular & Urgent Announcement Lifecycle", width_in=5.8)
    body(doc, "Figure 5.2.4 illustrates the announcement lifecycle: from Notice Drafted, to Broadcast Active on portal feeds, with optional Urgent Alert Mode for high-priority exams, concluding in Archived/Expired state upon reaching expiry dates.")

    # 5.3 ADVANCED INTERACTION MODEL
    h2(doc, "5.3 ADVANCED INTERACTION MODEL")
    body(doc, "The interaction model describes how objects collaborate and exchange messages to produce useful computational results. Interaction is modeled at multiple levels of abstraction: at high levels using Use Cases, and at detailed procedural levels using Sequence Diagrams.")

    # 5.3.1 USE CASE MODEL
    h3(doc, "5.3.1 Use Case Model")
    body(doc, "Use case diagrams capture the functional requirements of the system by illustrating interactions between external actors and coherent units of system functionality. An actor is a direct external user of the system.")

    add_figure(doc, "uml_usecase_diagram.png", "Fig 5.3.1: Use case model of ISE Department Portal", width_in=5.8)

    body(doc, "The following sections provide detailed specifications of the core use cases:")

    body(doc, "1. Use Case: User Authentication (Login / Logout)", bold_pre=None)
    bullet(doc, "Summary: Authenticates student or faculty member and issues a stateless JSON Web Token (JWT).", "• ")
    bullet(doc, "Actors: Enrolled Student, Faculty Member, HOD / Admin.", "• ")
    bullet(doc, "Preconditions: User possesses valid registered credentials (USN/Username and password).", "• ")
    bullet(doc, "Postconditions: User is issued a cryptographically signed Bearer JWT and redirected to role-specific dashboard.", "• ")

    body(doc, "2. Use Case: Daily Attendance Logging", bold_pre=None)
    bullet(doc, "Summary: Faculty records period-wise attendance (Present/Absent) for enrolled students in a selected course and hour slot.", "• ")
    bullet(doc, "Actors: Faculty Member (Course Instructor).", "• ")
    bullet(doc, "Include: User Authentication (JWT validation).", "• ")
    bullet(doc, "Preconditions: Faculty is assigned to the course and class session has commenced.", "• ")
    bullet(doc, "Postconditions: Attendance records are committed in database and student attendance percentages are updated.", "• ")

    body(doc, "3. Use Case: Track Attendance Standing & Shortage Alerts", bold_pre=None)
    bullet(doc, "Summary: Student views real-time subject-wise and overall attendance percentages, receiving shortage warning alerts if below 75%.", "• ")
    bullet(doc, "Actors: Enrolled Student.", "• ")
    bullet(doc, "Include: User Authentication.", "• ")
    bullet(doc, "Preconditions: Student is authenticated with STUDENT role.", "• ")
    bullet(doc, "Postconditions: System displays color-coded attendance badges (Green >=75%, Red <75%).", "• ")

    body(doc, "4. Use Case: CIE Internal Marks Entry & Evaluation", bold_pre=None)
    bullet(doc, "Summary: Faculty inputs test and assignment marks with automated score ceiling validation and student publication.", "• ")
    bullet(doc, "Actors: Faculty Member.", "• ")
    bullet(doc, "Include: User Authentication.", "• ")
    bullet(doc, "Preconditions: Assessment test is configured with maximum allowable marks.", "• ")
    bullet(doc, "Postconditions: Marks are validated, class averages computed, and scores published to student consoles.", "• ")

    body(doc, "5. Use Case: Course Study Materials Repository", bold_pre=None)
    bullet(doc, "Summary: Faculty uploads lecture notes, question banks, and syllabus files; students search, filter, and download materials.", "• ")
    bullet(doc, "Actors: Faculty Member (uploader), Enrolled Student (downloader).", "• ")
    bullet(doc, "Preconditions: Uploaded file is within 25 MB limit and in approved format (PDF, DOCX).", "• ")
    bullet(doc, "Postconditions: Study resource is indexed by semester and subject code for permanent student access.", "• ")

    body(doc, "6. Use Case: Department Circulars & Urgent Notices", bold_pre=None)
    bullet(doc, "Summary: Faculty broadcasts official circulars with title, message body, urgency flags, and PDF attachments.", "• ")
    bullet(doc, "Actors: Faculty Member, HOD / Admin.", "• ")
    bullet(doc, "Postconditions: Announcement is published across portal feeds with visual urgency banners.", "• ")

    # 5.3.2 SEQUENCE MODEL
    h3(doc, "5.3.2 SEQUENCE MODEL")
    body(doc, "A. SCENARIO — DAILY CLASS ATTENDANCE LOGGING:")
    bullet(doc, "FacultyMember, ReactFrontend, JWTAuthFilter, AttendanceController, MySQLDatabase.", "Objects: ")
    bullet(doc, "1: Faculty navigates to attendance console and selects Course, Date, and Hour slot.", "Messages: ")
    bullet(doc, "2: ReactFrontend dispatches GET request to fetch student class roster.", " ")
    bullet(doc, "3: AttendanceController queries MySQLDatabase for enrolled students.", " ")
    bullet(doc, "4: MySQLDatabase returns student roster rows to frontend.", " ")
    bullet(doc, "5: Faculty marks absentees using quick toggles and clicks 'Submit Attendance'.", " ")
    bullet(doc, "6: ReactFrontend dispatches POST /api/attendance/mark with Bearer JWT and payload.", " ")
    bullet(doc, "7: JWTAuthFilter validates token cryptographic signature and verifies FACULTY role.", " ")
    bullet(doc, "8: AttendanceController initiates batch INSERT inside @Transactional boundary.", " ")
    bullet(doc, "9: MySQLDatabase commits attendance logs and recalculates cumulative percentages.", " ")
    bullet(doc, "10: Server returns HTTP 200 OK with success confirmation and shortage flags.", " ")
    bullet(doc, "11: ReactFrontend displays success toast and updates student dashboard gauges.", " ")

    body(doc, "B. SEQUENCE DIAGRAM:")
    add_figure(doc, "uml_sequence_diagram.png", "Fig 5.3.2: Sequence model — Daily Attendance Logging Workflow", width_in=5.8)

    # ==========================================
    # 6. SWIMLANE ACTIVITY MODEL
    # ==========================================
    h1(doc, "6. SWIMLANE ACTIVITY MODEL")
    body(doc, "A swimlane is a visual element used in process flow diagrams or flowcharts that visually distinguishes responsibilities for sub-processes of a business process. Swimlanes may be arranged either horizontally or vertically. Lines across swimlane boundaries indicate interactions and message handoffs among different architectural tiers.")

    add_figure(doc, "design_fig6_swimlane.png", "Fig 6: Swim lane activity model — Attendance Recording & Shortage Alert Workflow", width_in=5.8)

    body(doc, "Swimlanes:", bold_pre=None)
    bullet(doc, "Course Faculty, React.js Frontend UI, Spring Boot Backend API, MySQL Database Layer.", "Lanes: ")

    body(doc, "Initiation:", bold_pre=None)
    body(doc, "Course Faculty initiates the process by authenticating via JWT and selecting the assigned Course Code, Date, and Class Hour Slot on the academic portal.")

    body(doc, "Activities:", bold_pre=None)
    bullet(doc, "Frontend dispatches GET request to fetch class student roster from database.", "1. ")
    bullet(doc, "Database returns student records; UI renders interactive attendance table (default: all present).", "2. ")
    bullet(doc, "Faculty toggles absent students and clicks 'Save & Commit Attendance'.", "3. ")
    bullet(doc, "Frontend packages records with Bearer JWT and transmits POST /api/attendance/mark.", "4. ")
    bullet(doc, "Backend validates JWT signature and verifies FACULTY authorization role.", "5. ")
    bullet(doc, "Decision node verifies credentials: if invalid, returns HTTP 403 Forbidden; if valid, executes batch INSERT.", "6. ")
    bullet(doc, "Database persists attendance logs and recalculates cumulative attendance percentages.", "7. ")
    bullet(doc, "Backend flags students falling strictly below 75% attendance threshold with red shortage badges.", "8. ")
    bullet(doc, "System returns HTTP 200 OK to frontend; UI displays success toast and updates student dashboard progress gauges.", "9. ")

    body(doc, "Termination:", bold_pre=None)
    body(doc, "Upon updating student self-service dashboards with real-time percentages and logging audit records, the attendance recording activity enters the final termination state.")

    # ==========================================
    # 7. USER INTERFACE DESIGN
    # ==========================================
    h1(doc, "7. USER INTERFACE DESIGN")
    body(doc, "A Graphical User Interface (GUI) is an intuitive visual interface facilitating seamless interaction between users and software systems. The following are the tentative User Interface Designs for the ISE Department Web Portal and Academic Management System, representing key public and authenticated user screens.")

    h2(doc, "7.1 Public Department Landing Page")
    body(doc, "The public landing page acts as the official institutional window of the department. It features the SDMCET institutional header, navigation bar (About, Faculty, Syllabus, Placements, Events), hero banner highlighting autonomous VTU accreditation and NBA 'A' Grade, and key departmental statistical summary cards (94.2% placement record, 18 faculty profiles, and 100% digital continuous evaluation).")

    add_figure(doc, "ui_mockup_1_landing.png", "Fig 7.1: Snapshot of the Public Department Landing Page", width_in=5.8)

    h2(doc, "7.2 Faculty Daily Attendance Entry Interface")
    body(doc, "The faculty attendance interface enables course instructors to record daily attendance rapidly with minimal friction. It includes course and date filters, hour slot selector, a 'Mark All Present' convenience toggle, an interactive student roster with real-time percentage indicators, and a one-click 'Save & Commit Attendance' button.")

    add_figure(doc, "ui_mockup_3_attendance_console.png", "Fig 7.2: Snapshot of the Faculty Attendance Entry Interface", width_in=5.8)

    h2(doc, "7.3 Student Academic Self-Service Dashboard")
    body(doc, "The student dashboard provides enrolled students with tamper-proof, real-time academic visibility. It highlights overall attendance percentage with green/red eligibility badges, continuous internal assessment (CIE) test averages, subject-wise attendance and IA breakdown across registered courses, and an urgent circulars bulletin.")

    add_figure(doc, "ui_mockup_5_student_dashboard.png", "Fig 7.3: Snapshot of the Student Academic Dashboard & Progress View", width_in=5.8)

    output_path = "ISE_Department_Portal_Design_Phase_Report.docx"
    doc.save(output_path)
    print(f"Successfully generated Design Phase Report: {output_path}")

if __name__ == '__main__':
    build_report()
