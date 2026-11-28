import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Ellipse, Rectangle, ConnectionPatch

def create_context_diagram():
    fig, ax = plt.subplots(figsize=(11, 7), dpi=300)
    ax.axis('off')
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 7)

    # Title
    ax.text(5.5, 6.6, 'Figure 1: Context Diagram of ISE Department Web Portal & Academic Management System (Level 0 DFD)', 
            fontsize=11.5, weight='bold', ha='center', fontfamily='serif', color='#0F2942')

    # Central System (Black Box)
    sys_box = FancyBboxPatch((3.7, 2.5), 3.6, 2.0, boxstyle="round,pad=0.15", 
                             edgecolor="#1E3A8A", facecolor="#DBEAFE", linewidth=2.5)
    ax.add_patch(sys_box)
    ax.text(5.5, 3.7, "ISE Department Web Portal\n& Academic Management\nSystem (SDMCET)", 
            fontsize=10.5, weight='bold', ha='center', va='center', color="#1E3A8A")
    ax.text(5.5, 2.8, "[Centralized REST Web System]", fontsize=8.5, ha='center', va='center', style='italic', color="#3B82F6")

    # External Actors
    # 1. Public Visitor (Top Left)
    act1 = FancyBboxPatch((0.4, 4.8), 2.5, 1.3, boxstyle="round,pad=0.1", edgecolor="#0D9488", facecolor="#CCFBF1", linewidth=1.8)
    ax.add_patch(act1)
    ax.text(1.65, 5.45, "Prospective Students\n& General Public", fontsize=9.5, weight='bold', ha='center', va='center', color="#0F766E")

    # 2. Enrolled Students (Bottom Left)
    act2 = FancyBboxPatch((0.4, 0.9), 2.5, 1.3, boxstyle="round,pad=0.1", edgecolor="#2563EB", facecolor="#EFF6FF", linewidth=1.8)
    ax.add_patch(act2)
    ax.text(1.65, 1.55, "Enrolled Students\n(ISE Department)", fontsize=9.5, weight='bold', ha='center', va='center', color="#1D4ED8")

    # 3. Faculty Members (Top Right)
    act3 = FancyBboxPatch((8.1, 4.8), 2.5, 1.3, boxstyle="round,pad=0.1", edgecolor="#B45309", facecolor="#FEF3C7", linewidth=1.8)
    ax.add_patch(act3)
    ax.text(9.35, 5.45, "Teaching Faculty\n& Course Instructors", fontsize=9.5, weight='bold', ha='center', va='center', color="#92400E")

    # 4. HOD & Academic Administrators (Bottom Right)
    act4 = FancyBboxPatch((8.1, 0.9), 2.5, 1.3, boxstyle="round,pad=0.1", edgecolor="#7C3AED", facecolor="#F5F3FF", linewidth=1.8)
    ax.add_patch(act4)
    ax.text(9.35, 1.55, "Head of Department\n& Academic Admin", fontsize=9.5, weight='bold', ha='center', va='center', color="#6D28D9")

    # Flows between Public and System
    ax.annotate('', xy=(3.7, 4.2), xytext=(2.9, 5.1), arrowprops=dict(arrowstyle='->', color='#0F766E', lw=1.5))
    ax.text(3.0, 4.8, 'Inquiries, Event & Syllabus Requests', fontsize=7.5, color='#0F766E', weight='bold', rotation=30)
    ax.annotate('', xy=(2.9, 4.8), xytext=(3.7, 3.9), arrowprops=dict(arrowstyle='->', color='#0F766E', lw=1.5))
    ax.text(3.1, 4.15, 'Vision, Placements, Faculty Info', fontsize=7.5, color='#0F766E', rotation=30)

    # Flows between Students and System
    ax.annotate('', xy=(3.7, 3.1), xytext=(2.9, 2.0), arrowprops=dict(arrowstyle='->', color='#1D4ED8', lw=1.5))
    ax.text(2.6, 2.65, 'Credentials, Feedback, Download Req', fontsize=7.5, color='#1D4ED8', weight='bold', rotation=-35)
    ax.annotate('', xy=(2.9, 1.7), xytext=(3.7, 2.8), arrowprops=dict(arrowstyle='->', color='#1D4ED8', lw=1.5))
    ax.text(3.1, 2.1, 'Attendance %, CIE Marks, Notes, Circulars', fontsize=7.5, color='#1D4ED8', rotation=-35)

    # Flows between Faculty and System
    ax.annotate('', xy=(7.3, 4.2), xytext=(8.1, 5.1), arrowprops=dict(arrowstyle='<-', color='#92400E', lw=1.5))
    ax.text(6.8, 4.8, 'Attendance Records, CIE Scores, Notes', fontsize=7.5, color='#92400E', weight='bold', rotation=-30)
    ax.annotate('', xy=(8.1, 4.8), xytext=(7.3, 3.9), arrowprops=dict(arrowstyle='<-', color='#92400E', lw=1.5))
    ax.text(7.0, 4.15, 'Class Rosters, Shortage Alerts, Logs', fontsize=7.5, color='#92400E', rotation=-30)

    # Flows between HOD/Admin and System
    ax.annotate('', xy=(7.3, 3.1), xytext=(8.1, 2.0), arrowprops=dict(arrowstyle='<-', color='#6D28D9', lw=1.5))
    ax.text(6.8, 2.65, 'Timetables, Circulars, Scheme Updates', fontsize=7.5, color='#6D28D9', weight='bold', rotation=35)
    ax.annotate('', xy=(8.1, 1.7), xytext=(7.3, 2.8), arrowprops=dict(arrowstyle='<-', color='#6D28D9', lw=1.5))
    ax.text(6.8, 2.1, 'Accreditation Reports (NBA/NAAC), KPIs', fontsize=7.5, color='#6D28D9', rotation=35)

    plt.tight_layout()
    plt.savefig('fig1_context_diagram.png', dpi=300)
    plt.close()
    print("Generated fig1_context_diagram.png")


def create_usecase_diagram():
    fig, ax = plt.subplots(figsize=(12, 8.5), dpi=300)
    ax.axis('off')
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 9)

    # Title
    ax.text(6.0, 8.6, 'Figure 2: Use-Case Diagram of ISE Department Web Portal & Academic Management System', 
            fontsize=11.5, weight='bold', ha='center', fontfamily='serif', color='#0F2942')

    # System Boundary Box
    boundary = FancyBboxPatch((2.6, 0.4), 6.8, 7.9, boxstyle="square,pad=0.1", 
                              edgecolor="#334155", facecolor="#F8FAFC", linewidth=2.0)
    ax.add_patch(boundary)
    ax.text(6.0, 8.05, "ISE Department Web Portal Boundary", fontsize=10, weight='bold', ha='center', color="#475569")

    # Use cases list (y from 7.5 down to 0.7)
    use_cases = [
        ("UC1: Browse Dept Overview, PEOs & Faculty", 7.4),
        ("UC2: View Syllabus, Timetable & Placements", 6.7),
        ("UC3: Authenticate User (JWT Login / Logout)", 6.0),
        ("UC4: View Attendance & Shortage Alerts", 5.3),
        ("UC5: View Internal Assessment (CIE) Marks", 4.6),
        ("UC6: Download Lecture Notes & Lab Manuals", 3.9),
        ("UC7: Submit Course / Faculty Feedback", 3.2),
        ("UC8: Record Daily Class Attendance", 2.5),
        ("UC9: Enter & Update CIE Assessment Scores", 1.8),
        ("UC10: Upload Study Notes & Syllabus Materials", 1.1),
        ("UC11: Broadcast Departmental Circulars & Alerts", 0.5)
    ]

    uc_centers = {}
    for uc_text, y_pos in use_cases:
        e = Ellipse((6.0, y_pos), 4.2, 0.52, edgecolor="#1E40AF", facecolor="#EFF6FF", linewidth=1.4)
        ax.add_patch(e)
        ax.text(6.0, y_pos, uc_text, fontsize=8, ha='center', va='center', weight='bold', color="#1E3A8A")
        uc_centers[uc_text[:3]] = (6.0, y_pos)

    # Helper to draw a UML stick actor
    def draw_actor(x, y, label, color="#1E293B"):
        # Head
        head = Ellipse((x, y + 0.35), 0.32, 0.32, edgecolor=color, facecolor="#FFFFFF", linewidth=1.5)
        ax.add_patch(head)
        # Body
        ax.plot([x, x], [y + 0.19, y - 0.25], color=color, lw=1.5)
        # Arms
        ax.plot([x - 0.3, x + 0.3], [y + 0.05, y + 0.05], color=color, lw=1.5)
        # Legs
        ax.plot([x, x - 0.25], [y - 0.25, y - 0.65], color=color, lw=1.5)
        ax.plot([x, x + 0.25], [y - 0.25, y - 0.65], color=color, lw=1.5)
        # Label
        ax.text(x, y - 0.85, label, fontsize=8.0, weight='bold', ha='center', va='top', color=color)

    # Actors on Left
    draw_actor(1.3, 7.3, "Public Visitor\n(Aspirant/Parent)", color="#0F766E")
    draw_actor(1.3, 4.8, "Enrolled Student\n(ISE Department)", color="#1D4ED8")

    # Actors on Right
    draw_actor(10.7, 3.4, "Faculty Member\n(Course Instructor)", color="#B45309")
    draw_actor(10.7, 1.4, "HOD / Department\nAdministrator", color="#7C3AED")

    # Associations
    # Public Visitor -> UC1, UC2
    ax.plot([1.3, 3.9], [6.8, 7.4], color="#0F766E", lw=1.3)
    ax.plot([1.3, 3.9], [6.7, 6.7], color="#0F766E", lw=1.3)

    # Student -> UC1, UC2, UC3, UC4, UC5, UC6, UC7
    ax.plot([1.3, 3.9], [4.5, 6.0], color="#1D4ED8", lw=1.3) # UC3
    ax.plot([1.3, 3.9], [4.4, 5.3], color="#1D4ED8", lw=1.3) # UC4
    ax.plot([1.3, 3.9], [4.3, 4.6], color="#1D4ED8", lw=1.3) # UC5
    ax.plot([1.3, 3.9], [4.2, 3.9], color="#1D4ED8", lw=1.3) # UC6
    ax.plot([1.3, 3.9], [4.1, 3.2], color="#1D4ED8", lw=1.3) # UC7

    # Faculty -> UC3, UC8, UC9, UC10, UC11
    ax.plot([10.7, 8.1], [2.9, 6.0], color="#B45309", lw=1.3) # UC3
    ax.plot([10.7, 8.1], [2.8, 2.5], color="#B45309", lw=1.3) # UC8
    ax.plot([10.7, 8.1], [2.7, 1.8], color="#B45309", lw=1.3) # UC9
    ax.plot([10.7, 8.1], [2.6, 1.1], color="#B45309", lw=1.3) # UC10
    ax.plot([10.7, 8.1], [2.5, 0.5], color="#B45309", lw=1.3) # UC11

    # HOD/Admin -> UC3, UC11, and overall monitoring
    ax.plot([10.7, 8.1], [0.9, 6.0], color="#7C3AED", lw=1.3) # UC3
    ax.plot([10.7, 8.1], [0.8, 0.5], color="#7C3AED", lw=1.3) # UC11

    plt.tight_layout()
    plt.savefig('fig2_usecase_diagram.png', dpi=300)
    plt.close()
    print("Generated fig2_usecase_diagram.png")


def create_architecture_diagram():
    fig, ax = plt.subplots(figsize=(10.5, 6.5), dpi=300)
    ax.axis('off')
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 6.5)

    ax.text(5.25, 6.2, 'Figure 3: Three-Tier Enterprise System Architecture of ISE Department Portal', 
            fontsize=12, weight='bold', ha='center', fontfamily='serif', color='#0F2942')

    # Tier 1: Presentation Layer
    p_box = FancyBboxPatch((0.5, 4.3), 9.5, 1.6, boxstyle="round,pad=0.1", 
                           edgecolor="#2563EB", facecolor="#EFF6FF", linewidth=1.8)
    ax.add_patch(p_box)
    ax.text(0.8, 5.6, "1. Presentation Layer (Frontend - React.js SPA & Tailwind CSS)", 
            fontsize=10.5, weight='bold', color="#1D4ED8")

    c1 = FancyBboxPatch((0.8, 4.5), 4.3, 0.9, boxstyle="round,pad=0.08", edgecolor="#3B82F6", facecolor="#FFFFFF")
    ax.add_patch(c1)
    ax.text(2.95, 4.95, "Public Institutional Hub\n(Overview, PEOs/POs, Faculty Directory, Placements)", 
            fontsize=8, ha='center', va='center')

    c2 = FancyBboxPatch((5.4, 4.5), 4.3, 0.9, boxstyle="round,pad=0.08", edgecolor="#3B82F6", facecolor="#FFFFFF")
    ax.add_patch(c2)
    ax.text(7.55, 4.95, "Authenticated Academic Management Portal\n(Faculty Attendance/Marks & Student Self-Service)", 
            fontsize=8, ha='center', va='center')

    # Connector 1-2
    ax.annotate('', xy=(5.25, 3.8), xytext=(5.25, 4.3),
                arrowprops=dict(arrowstyle='<|-|>', color='#334155', lw=2))
    ax.text(5.45, 4.05, 'RESTful JSON over HTTPS / Stateless JWT Bearer Auth', fontsize=8.5, color='#475569', weight='bold')

    # Tier 2: Business Logic Layer
    b_box = FancyBboxPatch((0.5, 2.1), 9.5, 1.6, boxstyle="round,pad=0.1", 
                           edgecolor="#16A34A", facecolor="#F0FDF4", linewidth=1.8)
    ax.add_patch(b_box)
    ax.text(0.8, 3.4, "2. Business Logic Layer (Backend - Java Spring Boot & Spring Security)", 
            fontsize=10.5, weight='bold', color="#15803D")

    b1 = FancyBboxPatch((0.8, 2.3), 2.8, 0.9, boxstyle="round,pad=0.08", edgecolor="#22C55E", facecolor="#FFFFFF")
    ax.add_patch(b1)
    ax.text(2.2, 2.75, "Spring Security Gateway\n& JWT Auth Filter\n(RBAC Enforcement)", fontsize=8, ha='center', va='center')

    b2 = FancyBboxPatch((3.85, 2.3), 2.8, 0.9, boxstyle="round,pad=0.08", edgecolor="#22C55E", facecolor="#FFFFFF")
    ax.add_patch(b2)
    ax.text(5.25, 2.75, "Academic Service Modules\n(Attendance Calculation,\nCIE Marks, Feedback)", fontsize=8, ha='center', va='center')

    b3 = FancyBboxPatch((6.9, 2.3), 2.8, 0.9, boxstyle="round,pad=0.08", edgecolor="#22C55E", facecolor="#FFFFFF")
    ax.add_patch(b3)
    ax.text(8.3, 2.75, "Spring Data JPA\n& Hibernate ORM\n(Transactional Operations)", fontsize=8, ha='center', va='center')

    # Connector 2-3
    ax.annotate('', xy=(5.25, 1.6), xytext=(5.25, 2.1),
                arrowprops=dict(arrowstyle='<|-|>', color='#334155', lw=2))
    ax.text(5.45, 1.85, 'HikariCP JDBC Connection Pool / SQL Dialect Queries', fontsize=8.5, color='#475569', weight='bold')

    # Tier 3: Database Layer
    d_box = FancyBboxPatch((0.5, 0.2), 9.5, 1.3, boxstyle="round,pad=0.1", 
                           edgecolor="#EA580C", facecolor="#FFF7ED", linewidth=1.8)
    ax.add_patch(d_box)
    ax.text(0.8, 1.2, "3. Persistent Data Storage Layer (Relational MySQL Database)", 
            fontsize=10.5, weight='bold', color="#C2410C")

    d1 = FancyBboxPatch((0.8, 0.35), 4.3, 0.7, boxstyle="round,pad=0.06", edgecolor="#F97316", facecolor="#FFFFFF")
    ax.add_patch(d1)
    ax.text(2.95, 0.7, "Institutional Tables (Faculty, Events, Placements, Syllabus)", fontsize=8, ha='center', va='center')

    d2 = FancyBboxPatch((5.4, 0.35), 4.3, 0.7, boxstyle="round,pad=0.06", edgecolor="#F97316", facecolor="#FFFFFF")
    ax.add_patch(d2)
    ax.text(7.55, 0.7, "Transactional Tables (Attendance_Logs, CIE_Marks, Materials, Feedback)", fontsize=8, ha='center', va='center')

    plt.tight_layout()
    plt.savefig('fig3_architecture_diagram.png', dpi=300)
    plt.close()
    print("Generated fig3_architecture_diagram.png")


def create_er_diagram():
    fig, ax = plt.subplots(figsize=(11.5, 8.5), dpi=300)
    ax.axis('off')
    ax.set_xlim(0, 11.5)
    ax.set_ylim(0, 8.5)

    ax.text(5.75, 8.2, 'Figure 4: Proposed Logical Data Model (Entity-Relationship Diagram) of ISE Portal', 
            fontsize=12, weight='bold', ha='center', fontfamily='serif', color='#0F2942')

    def draw_entity(x, y, w, h, name, fields, border_color="#1E3A8A", bg_color="#EFF6FF"):
        box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05", edgecolor=border_color, facecolor=bg_color, linewidth=1.5)
        ax.add_patch(box)
        # Header box
        hdr = Rectangle((x, y + h - 0.4), w, 0.4, facecolor=border_color, edgecolor=border_color)
        ax.add_patch(hdr)
        ax.text(x + w/2, y + h - 0.2, name, fontsize=8.5, weight='bold', ha='center', va='center', color="#FFFFFF")
        # Text fields
        field_str = "\n".join(fields)
        ax.text(x + 0.1, y + h - 0.55, field_str, fontsize=7.2, va='top', family='monospace')

    # Entities
    # 1. USERS (Center Top)
    draw_entity(4.5, 6.0, 2.5, 1.8, "USERS", 
                ["PK user_id: BIGINT", "   username: VARCHAR", "   email: VARCHAR", "   password_hash: VARCHAR", "   role: ENUM", "   is_active: BOOLEAN"])

    # 2. STUDENTS (Left Top)
    draw_entity(0.5, 5.8, 2.6, 2.0, "STUDENTS", 
                ["PK student_id: BIGINT", "FK user_id: BIGINT", "   usn: VARCHAR (UNIQUE)", "   full_name: VARCHAR", "   semester: INT", "   section: CHAR", "   batch_year: INT"])

    # 3. FACULTY (Right Top)
    draw_entity(8.4, 5.8, 2.6, 2.0, "FACULTY", 
                ["PK faculty_id: BIGINT", "FK user_id: BIGINT", "   emp_code: VARCHAR", "   name: VARCHAR", "   designation: VARCHAR", "   qualification: VARCHAR", "   research_area: VARCHAR"])

    # 4. COURSES (Center Middle)
    draw_entity(4.5, 3.2, 2.5, 1.8, "COURSES", 
                ["PK course_id: BIGINT", "   course_code: VARCHAR", "   course_title: VARCHAR", "   semester: INT", "   credits: INT", "   scheme_year: VARCHAR"])

    # 5. ATTENDANCE (Left Bottom)
    draw_entity(0.5, 2.8, 2.6, 2.0, "ATTENDANCE_LOGS", 
                ["PK attendance_id: BIGINT", "FK student_id: BIGINT", "FK course_id: BIGINT", "FK faculty_id: BIGINT", "   attendance_date: DATE", "   period_hour: INT", "   status: ENUM(P,A)"])

    # 6. CIE_MARKS (Left Lowest)
    draw_entity(0.5, 0.4, 2.6, 2.0, "CIE_MARKS", 
                ["PK mark_id: BIGINT", "FK student_id: BIGINT", "FK course_id: BIGINT", "FK faculty_id: BIGINT", "   assessment_type: ENUM", "   marks_obtained: DECIMAL", "   max_marks: DECIMAL"])

    # 7. STUDY_RESOURCES (Center Bottom)
    draw_entity(4.5, 0.4, 2.5, 2.0, "STUDY_RESOURCES", 
                ["PK resource_id: BIGINT", "FK course_id: BIGINT", "FK faculty_id: BIGINT", "   title: VARCHAR", "   unit_no: INT", "   file_path: VARCHAR", "   upload_date: DATETIME"])

    # 8. ANNOUNCEMENTS (Right Middle)
    draw_entity(8.4, 3.2, 2.6, 1.8, "ANNOUNCEMENTS", 
                ["PK announcement_id: BIGINT", "FK faculty_id: BIGINT", "   title: VARCHAR", "   content: TEXT", "   category: VARCHAR", "   urgency: ENUM", "   created_at: DATETIME"])

    # 9. FEEDBACK (Right Bottom)
    draw_entity(8.4, 0.4, 2.6, 2.0, "FEEDBACK", 
                ["PK feedback_id: BIGINT", "FK student_id: BIGINT", "FK course_id: BIGINT", "FK faculty_id: BIGINT", "   rating_score: INT (1-5)", "   qualitative_text: TEXT", "   submitted_at: DATETIME"])

    # Connections
    # USERS -> STUDENTS (1:1)
    ax.plot([4.5, 3.1], [6.8, 6.8], color="#334155", lw=1.5, linestyle="--")
    ax.text(3.8, 6.9, "1 : 1", fontsize=7.5, weight='bold')

    # USERS -> FACULTY (1:1)
    ax.plot([7.0, 8.4], [6.8, 6.8], color="#334155", lw=1.5, linestyle="--")
    ax.text(7.7, 6.9, "1 : 1", fontsize=7.5, weight='bold')

    # STUDENTS -> ATTENDANCE (1:N)
    ax.plot([1.8, 1.8], [5.8, 4.8], color="#2563EB", lw=1.5)
    ax.text(1.9, 5.3, "1 : N", fontsize=7.5, weight='bold', color="#2563EB")

    # STUDENTS -> CIE_MARKS (1:N)
    ax.plot([1.0, 1.0], [5.8, 2.4], color="#2563EB", lw=1.5)

    # COURSES -> ATTENDANCE (1:N)
    ax.plot([4.5, 3.1], [4.1, 4.1], color="#059669", lw=1.5)
    ax.text(3.8, 4.2, "1 : N", fontsize=7.5, weight='bold', color="#059669")

    # COURSES -> CIE_MARKS (1:N)
    ax.plot([4.5, 2.5], [3.5, 2.4], color="#059669", lw=1.5)

    # COURSES -> STUDY_RESOURCES (1:N)
    ax.plot([5.75, 5.75], [3.2, 2.4], color="#059669", lw=1.5)
    ax.text(5.85, 2.8, "1 : N", fontsize=7.5, weight='bold', color="#059669")

    # FACULTY -> ANNOUNCEMENTS (1:N)
    ax.plot([9.7, 9.7], [5.8, 5.0], color="#B45309", lw=1.5)
    ax.text(9.8, 5.4, "1 : N", fontsize=7.5, weight='bold', color="#B45309")

    # COURSES & FACULTY -> FEEDBACK
    ax.plot([9.7, 9.7], [3.2, 2.4], color="#7C3AED", lw=1.5)
    ax.text(9.8, 2.8, "1 : N", fontsize=7.5, weight='bold', color="#7C3AED")

    plt.tight_layout()
    plt.savefig('fig4_er_diagram.png', dpi=300)
    plt.close()
    print("Generated fig4_er_diagram.png")


def create_dfd_level1():
    fig, ax = plt.subplots(figsize=(11.5, 8.0), dpi=300)
    ax.axis('off')
    ax.set_xlim(0, 11.5)
    ax.set_ylim(0, 8.0)

    ax.text(5.75, 7.7, 'Figure 5: Data Flow Diagram (DFD Level 1) of ISE Department Web Portal', 
            fontsize=12, weight='bold', ha='center', fontfamily='serif', color='#0F2942')

    # External Entities (Rectangles)
    def draw_entity(x, y, w, h, text, color="#1E293B", bg="#F1F5F9"):
        r = Rectangle((x, y), w, h, edgecolor=color, facecolor=bg, linewidth=1.5)
        ax.add_patch(r)
        ax.text(x + w/2, y + h/2, text, fontsize=8.5, weight='bold', ha='center', va='center', color=color)

    draw_entity(0.4, 5.5, 1.8, 1.2, "External User /\nVisitor", "#0F766E", "#CCFBF1")
    draw_entity(0.4, 3.2, 1.8, 1.2, "Enrolled\nStudent", "#1D4ED8", "#EFF6FF")
    draw_entity(0.4, 0.8, 1.8, 1.2, "Faculty\nInstructor", "#B45309", "#FEF3C7")
    draw_entity(9.3, 0.8, 1.8, 1.2, "HOD / Dept\nAdmin", "#7C3AED", "#F5F3FF")

    # Processes (Circles/Ellipses)
    def draw_process(x, y, num, text):
        e = Ellipse((x, y), 2.2, 0.9, edgecolor="#1E3A8A", facecolor="#DBEAFE", linewidth=1.4)
        ax.add_patch(e)
        ax.text(x, y + 0.15, f"P {num}", fontsize=8, weight='bold', ha='center', va='center', color="#1E40AF")
        ax.text(x, y - 0.15, text, fontsize=7.2, ha='center', va='center', color="#1E293B")

    draw_process(4.2, 6.2, "1.0", "Public Info\nDissemination")
    draw_process(4.2, 4.6, "2.0", "Authentication\n& JWT Validation")
    draw_process(4.2, 3.0, "3.0", "Attendance Tracking\n& Shortage Alerts")
    draw_process(4.2, 1.4, "4.0", "Continuous Internal\nEvaluation (CIE)")
    draw_process(7.5, 5.8, "5.0", "Study Resources\n& Repository")
    draw_process(7.5, 4.2, "6.0", "Announcements\n& Circulars")
    draw_process(7.5, 2.6, "7.0", "Feedback &\nAcademic Analytics")

    # Data Stores (Open-ended rect / two parallel lines)
    def draw_store(x, y, w, h, id_str, name):
        ax.plot([x, x + w], [y, y], color="#475569", lw=1.5)
        ax.plot([x, x + w], [y + h, y + h], color="#475569", lw=1.5)
        ax.plot([x, x], [y, y + h], color="#475569", lw=1.5)
        ax.fill_between([x, x + w], y, y + h, color="#F8FAFC")
        ax.text(x + 0.4, y + h/2, id_str, fontsize=7.5, weight='bold', va='center', color="#475569")
        ax.text(x + 1.2, y + h/2, name, fontsize=7.5, va='center', color="#1E293B")

    draw_store(5.8, 6.7, 3.2, 0.45, "D1", "Institutional Profile & Events")
    draw_store(5.8, 5.0, 3.2, 0.45, "D2", "Users & Token Credentials")
    draw_store(5.8, 3.4, 3.2, 0.45, "D3", "Attendance Ledger & Rosters")
    draw_store(5.8, 1.8, 3.2, 0.45, "D4", "CIE Marks Store & Grades")
    draw_store(5.8, 0.2, 3.2, 0.45, "D5", "Course Notes & Question Banks")

    # Flows
    # Visitor -> P1.0
    ax.annotate('', xy=(3.1, 6.2), xytext=(2.2, 6.1), arrowprops=dict(arrowstyle='->', color='#0F766E', lw=1.3))
    # Student -> P2.0 (Auth)
    ax.annotate('', xy=(3.1, 4.6), xytext=(2.2, 4.0), arrowprops=dict(arrowstyle='->', color='#1D4ED8', lw=1.3))
    # Faculty -> P2.0 (Auth)
    ax.annotate('', xy=(3.1, 4.4), xytext=(2.2, 1.6), arrowprops=dict(arrowstyle='->', color='#B45309', lw=1.3))
    # Faculty -> P3.0 (Attendance)
    ax.annotate('', xy=(3.1, 3.0), xytext=(2.2, 1.4), arrowprops=dict(arrowstyle='->', color='#B45309', lw=1.3))
    # Faculty -> P4.0 (Marks)
    ax.annotate('', xy=(3.1, 1.4), xytext=(2.2, 1.2), arrowprops=dict(arrowstyle='->', color='#B45309', lw=1.3))

    # P1.0 <-> D1
    ax.annotate('', xy=(5.8, 6.8), xytext=(5.3, 6.5), arrowprops=dict(arrowstyle='<->', color='#334155', lw=1.3))
    # P2.0 <-> D2
    ax.annotate('', xy=(5.8, 5.1), xytext=(5.3, 4.8), arrowprops=dict(arrowstyle='<->', color='#334155', lw=1.3))
    # P3.0 <-> D3
    ax.annotate('', xy=(5.8, 3.5), xytext=(5.3, 3.2), arrowprops=dict(arrowstyle='<->', color='#334155', lw=1.3))
    # P4.0 <-> D4
    ax.annotate('', xy=(5.8, 1.9), xytext=(5.3, 1.5), arrowprops=dict(arrowstyle='<->', color='#334155', lw=1.3))

    # P7.0 -> HOD
    ax.annotate('', xy=(9.3, 1.4), xytext=(8.6, 2.6), arrowprops=dict(arrowstyle='->', color='#7C3AED', lw=1.3))

    plt.tight_layout()
    plt.savefig('fig5_dfd_level1.png', dpi=300)
    plt.close()
    print("Generated fig5_dfd_level1.png")


if __name__ == '__main__':
    create_context_diagram()
    create_usecase_diagram()
    create_architecture_diagram()
    create_er_diagram()
    create_dfd_level1()
