import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Ellipse, Rectangle, Polygon
import numpy as np

def create_context_diagram():
    fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
    ax.axis('off')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)

    ax.text(5.0, 5.65, 'Figure 1: System Context Diagram (Level 0 DFD)', 
            fontsize=12, weight='bold', ha='center', fontfamily='serif', color='#0F2942')

    # Central Box
    sys_box = FancyBboxPatch((3.4, 2.0), 3.2, 2.0, boxstyle="round,pad=0.12", 
                             edgecolor="#1E3A8A", facecolor="#DBEAFE", linewidth=2.2)
    ax.add_patch(sys_box)
    ax.text(5.0, 3.2, "ISE Department Web Portal\n& Academic Management\nSystem (SDMCET)", 
            fontsize=9.5, weight='bold', ha='center', va='center', color="#1E3A8A")
    ax.text(5.0, 2.35, "[Centralized Web System]", fontsize=8, ha='center', va='center', style='italic', color="#2563EB")

    # Actors
    def draw_actor_box(x, y, w, h, title, sub, edge, bg, text_color):
        b = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08", edgecolor=edge, facecolor=bg, linewidth=1.6)
        ax.add_patch(b)
        ax.text(x + w/2, y + h*0.65, title, fontsize=8.5, weight='bold', ha='center', va='center', color=text_color)
        ax.text(x + w/2, y + h*0.3, sub, fontsize=7.2, ha='center', va='center', color=text_color)

    draw_actor_box(0.4, 4.0, 2.3, 1.1, "Public Visitors", "Aspirants / Parents", "#0D9488", "#CCFBF1", "#0F766E")
    draw_actor_box(0.4, 0.9, 2.3, 1.1, "Enrolled Students", "ISE Undergraduates", "#2563EB", "#EFF6FF", "#1D4ED8")
    draw_actor_box(7.3, 4.0, 2.3, 1.1, "Faculty Members", "Course Instructors", "#B45309", "#FEF3C7", "#92400E")
    draw_actor_box(7.3, 0.9, 2.3, 1.1, "HOD / Admin", "Academic Leadership", "#7C3AED", "#F5F3FF", "#6D28D9")

    # Connectors
    ax.annotate('', xy=(3.4, 3.4), xytext=(2.7, 4.4), arrowprops=dict(arrowstyle='<->', color='#0F766E', lw=1.4))
    ax.text(2.6, 3.9, 'Showcase / Inquiry', fontsize=7.5, color='#0F766E', weight='bold', rotation=25)

    ax.annotate('', xy=(3.4, 2.6), xytext=(2.7, 1.6), arrowprops=dict(arrowstyle='<->', color='#1D4ED8', lw=1.4))
    ax.text(2.3, 2.1, 'Attendance / Marks / Notes', fontsize=7.5, color='#1D4ED8', weight='bold', rotation=-25)

    ax.annotate('', xy=(6.6, 3.4), xytext=(7.3, 4.4), arrowprops=dict(arrowstyle='<->', color='#92400E', lw=1.4))
    ax.text(6.8, 3.9, 'Attendance Logs / CIE / Circulars', fontsize=7.5, color='#92400E', weight='bold', rotation=-25)

    ax.annotate('', xy=(6.6, 2.6), xytext=(7.3, 1.6), arrowprops=dict(arrowstyle='<->', color='#6D28D9', lw=1.4))
    ax.text(6.8, 2.1, 'Syllabus / Governance / Audit', fontsize=7.5, color='#6D28D9', weight='bold', rotation=25)

    plt.tight_layout()
    plt.savefig('uml_context_diagram.png', dpi=300)
    plt.close()
    print("Generated uml_context_diagram.png")


def create_usecase_diagram():
    fig, ax = plt.subplots(figsize=(11, 8), dpi=300)
    ax.axis('off')
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 8.5)

    ax.text(5.5, 8.1, 'Figure 2: UML Use Case Diagram of ISE Department Portal', 
            fontsize=12, weight='bold', ha='center', fontfamily='serif', color='#0F2942')

    # Boundary
    bound = FancyBboxPatch((2.6, 0.4), 5.8, 7.3, boxstyle="square,pad=0.1", 
                           edgecolor="#334155", facecolor="#F8FAFC", linewidth=1.8)
    ax.add_patch(bound)
    ax.text(5.5, 7.45, "ISE Department Portal Boundary", fontsize=9.5, weight='bold', ha='center', color="#475569")

    # Use cases
    ucs = [
        ("UC1: Browse Dept Overview & Faculty", 6.8),
        ("UC2: View Syllabus & Placements", 6.1),
        ("UC3: Authenticate User (JWT Login)", 5.4),
        ("UC4: Track Attendance & Shortage Alerts", 4.7),
        ("UC5: View Internal (CIE) Marks", 4.0),
        ("UC6: Download Lecture Notes & Manuals", 3.3),
        ("UC7: Submit Course Feedback", 2.6),
        ("UC8: Record Period-wise Attendance", 1.9),
        ("UC9: Enter & Update CIE Scores", 1.2),
        ("UC10: Upload Notes & Circulars", 0.6)
    ]
    for text, y_pos in ucs:
        e = Ellipse((5.5, y_pos), 3.8, 0.48, edgecolor="#1E40AF", facecolor="#EFF6FF", linewidth=1.3)
        ax.add_patch(e)
        ax.text(5.5, y_pos, text, fontsize=7.8, ha='center', va='center', weight='bold', color="#1E3A8A")

    # Actors
    def draw_actor(x, y, label, color="#1E293B"):
        head = Ellipse((x, y + 0.35), 0.3, 0.3, edgecolor=color, facecolor="#FFFFFF", linewidth=1.5)
        ax.add_patch(head)
        ax.plot([x, x], [y + 0.2, y - 0.22], color=color, lw=1.5)
        ax.plot([x - 0.25, x + 0.25], [y + 0.05, y + 0.05], color=color, lw=1.5)
        ax.plot([x, x - 0.22], [y - 0.22, y - 0.58], color=color, lw=1.5)
        ax.plot([x, x + 0.22], [y - 0.22, y - 0.58], color=color, lw=1.5)
        ax.text(x, y - 0.75, label, fontsize=8, weight='bold', ha='center', va='top', color=color)

    draw_actor(1.3, 6.7, "Public Visitor", "#0F766E")
    draw_actor(1.3, 4.3, "Enrolled Student", "#1D4ED8")
    draw_actor(9.7, 3.6, "Faculty Member", "#B45309")
    draw_actor(9.7, 1.4, "HOD / Admin", "#7C3AED")

    # Connector lines
    ax.plot([1.3, 3.6], [6.5, 6.8], color="#0F766E", lw=1.2)
    ax.plot([1.3, 3.6], [6.4, 6.1], color="#0F766E", lw=1.2)

    ax.plot([1.3, 3.6], [4.1, 5.4], color="#1D4ED8", lw=1.2)
    ax.plot([1.3, 3.6], [4.0, 4.7], color="#1D4ED8", lw=1.2)
    ax.plot([1.3, 3.6], [3.9, 4.0], color="#1D4ED8", lw=1.2)
    ax.plot([1.3, 3.6], [3.8, 3.3], color="#1D4ED8", lw=1.2)
    ax.plot([1.3, 3.6], [3.7, 2.6], color="#1D4ED8", lw=1.2)

    ax.plot([9.7, 7.4], [3.4, 5.4], color="#B45309", lw=1.2)
    ax.plot([9.7, 7.4], [3.3, 1.9], color="#B45309", lw=1.2)
    ax.plot([9.7, 7.4], [3.2, 1.2], color="#B45309", lw=1.2)
    ax.plot([9.7, 7.4], [3.1, 0.6], color="#B45309", lw=1.2)

    ax.plot([9.7, 7.4], [1.2, 5.4], color="#7C3AED", lw=1.2)
    ax.plot([9.7, 7.4], [1.1, 0.6], color="#7C3AED", lw=1.2)

    plt.tight_layout()
    plt.savefig('uml_usecase_diagram.png', dpi=300)
    plt.close()
    print("Generated uml_usecase_diagram.png")


def create_class_diagram():
    fig, ax = plt.subplots(figsize=(11.5, 8.5), dpi=300)
    ax.axis('off')
    ax.set_xlim(0, 11.5)
    ax.set_ylim(0, 8.5)

    ax.text(5.75, 8.2, 'Figure 3: UML Class Diagram of ISE Domain Model', 
            fontsize=12, weight='bold', ha='center', fontfamily='serif', color='#0F2942')

    def draw_class(x, y, w, h, name, attrs, methods):
        # Outer box
        b = FancyBboxPatch((x, y), w, h, boxstyle="square,pad=0", edgecolor="#1E3A8A", facecolor="#F8FAFC", linewidth=1.4)
        ax.add_patch(b)
        # Title compartment
        t_h = 0.38
        t_box = Rectangle((x, y + h - t_h), w, t_h, facecolor="#DBEAFE", edgecolor="#1E3A8A", linewidth=1.0)
        ax.add_patch(t_box)
        ax.text(x + w/2, y + h - t_h/2, name, fontsize=8.5, weight='bold', ha='center', va='center', color="#1E3A8A")
        # Line between attr and methods
        split_y = y + h - t_h - len(attrs)*0.22 - 0.08
        ax.plot([x, x + w], [split_y, split_y], color="#CBD5E1", lw=1.0)
        # Attrs
        attr_str = "\n".join(attrs)
        ax.text(x + 0.1, y + h - t_h - 0.06, attr_str, fontsize=7.2, va='top', family='monospace')
        # Methods
        meth_str = "\n".join(methods)
        ax.text(x + 0.1, split_y - 0.06, meth_str, fontsize=7.2, va='top', family='monospace', color="#0F766E")

    # 1. User
    draw_class(4.5, 6.0, 2.5, 1.9, "User", 
               ["- userId: Long", "- username: String", "- passwordHash: String", "- role: RoleEnum"],
               ["+ validatePassword()", "+ generateJWT()", "+ getAuthorities()"])

    # 2. Student
    draw_class(0.6, 5.6, 2.7, 2.3, "Student",
               ["- studentId: Long", "- usn: String", "- fullName: String", "- semester: int", "- section: char"],
               ["+ getAttendanceSummary()", "+ getCieScores()", "+ submitFeedback()"])

    # 3. Faculty
    draw_class(8.2, 5.6, 2.7, 2.3, "Faculty",
               ["- facultyId: Long", "- empCode: String", "- name: String", "- designation: String", "- qualification: String"],
               ["+ recordAttendance()", "+ uploadCieMarks()", "+ uploadResource()", "+ postNotice()"])

    # 4. Course
    draw_class(4.5, 3.2, 2.5, 2.0, "Course",
               ["- courseId: Long", "- courseCode: String", "- courseTitle: String", "- semester: int", "- credits: int"],
               ["+ getEnrolledStudents()", "+ calculateClassAvg()", "+ getSyllabusDoc()"])

    # 5. AttendanceRecord
    draw_class(0.6, 2.7, 2.7, 2.1, "AttendanceRecord",
               ["- attendanceId: Long", "- date: LocalDate", "- hourSlot: int", "- status: AttendanceStatus"],
               ["+ markPresent()", "+ markAbsent()", "+ updateStatus()"])

    # 6. CIEMarks
    draw_class(0.6, 0.3, 2.7, 2.0, "CIEMarks",
               ["- markId: Long", "- testType: AssessmentType", "- marksObtained: double", "- maxMarks: double"],
               ["+ computeTotalCie()", "+ isEligible()"])

    # 7. StudyResource
    draw_class(4.5, 0.4, 2.5, 2.0, "StudyResource",
               ["- resourceId: Long", "- title: String", "- unitNo: int", "- filePath: String"],
               ["+ getFileStream()", "+ deleteResource()"])

    # 8. Announcement
    draw_class(8.2, 3.2, 2.7, 1.8, "Announcement",
               ["- noticeId: Long", "- title: String", "- content: String", "- urgency: UrgencyEnum"],
               ["+ publishNotice()", "+ archiveNotice()"])

    # 9. Feedback
    draw_class(8.2, 0.4, 2.7, 2.0, "Feedback",
               ["- feedbackId: Long", "- rating: int", "- qualitativeText: String"],
               ["+ submitAnonymous()", "+ getAggregateRating()"])

    # Associations
    # User -> Student (Inheritance/Generalization)
    ax.plot([4.5, 3.3], [6.8, 6.8], color="#1E3A8A", lw=1.3)
    ax.text(3.9, 6.9, "1 : 1", fontsize=7.5, weight='bold')

    # User -> Faculty
    ax.plot([7.0, 8.2], [6.8, 6.8], color="#1E3A8A", lw=1.3)
    ax.text(7.6, 6.9, "1 : 1", fontsize=7.5, weight='bold')

    # Student -> AttendanceRecord
    ax.plot([1.95, 1.95], [5.6, 4.8], color="#334155", lw=1.3)
    ax.text(2.05, 5.2, "1 : *", fontsize=7.5, weight='bold')

    # Course -> AttendanceRecord
    ax.plot([4.5, 3.3], [4.1, 4.1], color="#334155", lw=1.3)
    ax.text(3.9, 4.2, "1 : *", fontsize=7.5, weight='bold')

    # Course -> StudyResource
    ax.plot([5.75, 5.75], [3.2, 2.4], color="#334155", lw=1.3)
    ax.text(5.85, 2.8, "1 : *", fontsize=7.5, weight='bold')

    # Faculty -> Announcement
    ax.plot([9.55, 9.55], [5.6, 5.0], color="#334155", lw=1.3)
    ax.text(9.65, 5.3, "1 : *", fontsize=7.5, weight='bold')

    plt.tight_layout()
    plt.savefig('uml_class_diagram.png', dpi=300)
    plt.close()
    print("Generated uml_class_diagram.png")


def create_sequence_diagram():
    fig, ax = plt.subplots(figsize=(11, 7), dpi=300)
    ax.axis('off')
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 7)

    ax.text(5.5, 6.6, 'Figure 4: UML Sequence Diagram — Daily Attendance Logging Workflow', 
            fontsize=11.5, weight='bold', ha='center', fontfamily='serif', color='#0F2942')

    # Lifelines
    actors = [
        ("Faculty Member", 1.2),
        ("React Frontend", 3.4),
        ("JWT Auth Filter", 5.6),
        ("AttendanceController", 7.6),
        ("MySQL Database", 9.8)
    ]

    for title, x in actors:
        # Box at top
        b = FancyBboxPatch((x - 0.9, 5.9), 1.8, 0.45, boxstyle="square,pad=0", edgecolor="#1E3A8A", facecolor="#EFF6FF", lw=1.2)
        ax.add_patch(b)
        ax.text(x, 6.12, title, fontsize=8, weight='bold', ha='center', va='center', color="#1E3A8A")
        # Dashed line
        ax.plot([x, x], [5.9, 0.6], color="#94A3B8", linestyle="--", lw=1.2)

    # Messages
    steps = [
        (5.4, 1.2, 3.4, "1: Select Course, Date & Hour Slot", False),
        (4.9, 3.4, 7.6, "2: GET /api/attendance/course/{id}/roster", False),
        (4.5, 7.6, 9.8, "3: Query Enrolled Students", False),
        (4.1, 9.8, 3.4, "4: Return Student Roster", True),
        (3.5, 1.2, 3.4, "5: Toggle P/A status & click 'Submit'", False),
        (3.0, 3.4, 5.6, "6: POST /api/attendance/mark (Bearer JWT)", False),
        (2.5, 5.6, 7.6, "7: Validate Signature & Claims (FACULTY)", False),
        (2.0, 7.6, 9.8, "8: Batch INSERT attendance_logs @Transactional", False),
        (1.5, 9.8, 7.6, "9: Commit Transaction & Return Saved Count", True),
        (1.0, 7.6, 3.4, "10: HTTP 200 OK + Updated Percentages", True),
        (0.6, 3.4, 1.2, "11: Display Success Toast & Green Badges", True)
    ]

    for y, x_from, x_to, msg, is_return in steps:
        style = '<-' if is_return else '->'
        ls = ':' if is_return else '-'
        col = '#0F766E' if is_return else '#1E3A8A'
        ax.annotate('', xy=(x_to, y), xytext=(x_from, y),
                    arrowprops=dict(arrowstyle=style, linestyle=ls, color=col, lw=1.3))
        mid_x = (x_from + x_to) / 2
        ax.text(mid_x, y + 0.1, msg, fontsize=7.2, ha='center', va='bottom', weight='bold', color=col)

    plt.tight_layout()
    plt.savefig('uml_sequence_diagram.png', dpi=300)
    plt.close()
    print("Generated uml_sequence_diagram.png")


def create_activity_diagram():
    fig, ax = plt.subplots(figsize=(10, 7.5), dpi=300)
    ax.axis('off')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7.5)

    ax.text(5.0, 7.15, 'Figure 5: UML Activity Diagram — CIE Marks Recording & Shortage Alert Workflow', 
            fontsize=11.5, weight='bold', ha='center', fontfamily='serif', color='#0F2942')

    # Initial Node (Filled circle)
    init = Ellipse((5.0, 6.7), 0.25, 0.25, facecolor="#000000", edgecolor="#000000")
    ax.add_patch(init)

    def draw_action(x, y, w, h, text):
        b = FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle="round,pad=0.1", edgecolor="#1E3A8A", facecolor="#EFF6FF", lw=1.3)
        ax.add_patch(b)
        ax.text(x, y, text, fontsize=7.8, ha='center', va='center', weight='bold', color="#1E3A8A")

    def draw_decision(x, y, w, h):
        pts = np.array([[x, y + h/2], [x + w/2, y], [x, y - h/2], [x - w/2, y]])
        poly = Polygon(pts, closed=True, edgecolor="#B45309", facecolor="#FEF3C7", lw=1.3)
        ax.add_patch(poly)

    # Action 1: Login
    draw_action(5.0, 5.9, 3.2, 0.45, "Faculty Authenticates via JWT")
    ax.annotate('', xy=(5.0, 6.15), xytext=(5.0, 6.55), arrowprops=dict(arrowstyle='->', color='#334155', lw=1.3))

    # Action 2: Select Course & Test
    draw_action(5.0, 5.0, 3.4, 0.45, "Select Course & Assessment (IA1/IA2/IA3)")
    ax.annotate('', xy=(5.0, 5.25), xytext=(5.0, 5.65), arrowprops=dict(arrowstyle='->', color='#334155', lw=1.3))

    # Action 3: Enter Scores
    draw_action(5.0, 4.1, 3.2, 0.45, "Enter Student Test Scores in Grid")
    ax.annotate('', xy=(5.0, 4.35), xytext=(5.0, 4.75), arrowprops=dict(arrowstyle='->', color='#334155', lw=1.3))

    # Decision: Valid marks?
    draw_decision(5.0, 3.2, 1.8, 0.6)
    ax.text(5.0, 3.2, "0 <= Score\n<= Max?", fontsize=7, ha='center', va='center', weight='bold', color="#92400E")
    ax.annotate('', xy=(5.0, 3.5), xytext=(5.0, 3.85), arrowprops=dict(arrowstyle='->', color='#334155', lw=1.3))

    # Branch: Invalid -> Highlight Error
    draw_action(8.2, 3.2, 2.5, 0.45, "Highlight Input in Red\n& Show Error Toast")
    ax.annotate('', xy=(6.95, 3.2), xytext=(5.9, 3.2), arrowprops=dict(arrowstyle='->', color='#DC2626', lw=1.3))
    ax.text(6.4, 3.35, "[No]", fontsize=7.5, weight='bold', color='#DC2626')
    ax.plot([8.2, 8.2, 6.6], [3.45, 4.1, 4.1], color="#DC2626", lw=1.2)
    ax.annotate('', xy=(6.6, 4.1), xytext=(8.2, 4.1), arrowprops=dict(arrowstyle='->', color='#DC2626', lw=1.2))

    # Branch: Valid -> Persist & Recalculate
    draw_action(5.0, 2.2, 3.6, 0.45, "Save Marks & Compute Class Statistics")
    ax.annotate('', xy=(5.0, 2.45), xytext=(5.0, 2.9), arrowprops=dict(arrowstyle='->', color='#059669', lw=1.3))
    ax.text(5.15, 2.7, "[Yes]", fontsize=7.5, weight='bold', color='#059669')

    # Action: Publish to Student Dashboard
    draw_action(5.0, 1.3, 3.6, 0.45, "Update Student Confidential Marks View")
    ax.annotate('', xy=(5.0, 1.55), xytext=(5.0, 1.95), arrowprops=dict(arrowstyle='->', color='#334155', lw=1.3))

    # Final Node (Bullseye circle)
    final_outer = Ellipse((5.0, 0.5), 0.32, 0.32, facecolor="none", edgecolor="#000000", lw=1.5)
    final_inner = Ellipse((5.0, 0.5), 0.2, 0.2, facecolor="#000000", edgecolor="#000000")
    ax.add_patch(final_outer)
    ax.add_patch(final_inner)
    ax.annotate('', xy=(5.0, 0.68), xytext=(5.0, 1.05), arrowprops=dict(arrowstyle='->', color='#334155', lw=1.3))

    plt.tight_layout()
    plt.savefig('uml_activity_diagram.png', dpi=300)
    plt.close()
    print("Generated uml_activity_diagram.png")


def create_state_diagram():
    fig, ax = plt.subplots(figsize=(10.5, 6.0), dpi=300)
    ax.axis('off')
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 6.0)

    ax.text(5.25, 5.6, 'Figure 6: UML State Machine Diagram — Student Attendance Standing Lifecycle', 
            fontsize=11.5, weight='bold', ha='center', fontfamily='serif', color='#0F2942')

    # Initial state
    init = Ellipse((1.0, 3.5), 0.25, 0.25, facecolor="#000000", edgecolor="#000000")
    ax.add_patch(init)

    def draw_state(x, y, w, h, title, sub, border, fill):
        b = FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle="round,pad=0.12", edgecolor=border, facecolor=fill, lw=1.5)
        ax.add_patch(b)
        ax.text(x, y + 0.12, title, fontsize=8.5, weight='bold', ha='center', va='center', color=border)
        ax.text(x, y - 0.15, sub, fontsize=7.2, ha='center', va='center', color="#334155")

    # State 1: Enrolled / Active
    draw_state(2.6, 3.5, 2.0, 1.0, "Enrolled / Active", "attendance = 100%\n[Green Badge]", "#059669", "#ECFDF5")
    ax.annotate('', xy=(1.6, 3.5), xytext=(1.15, 3.5), arrowprops=dict(arrowstyle='->', color='#334155', lw=1.3))
    ax.text(1.35, 3.7, "Course Reg", fontsize=7)

    # State 2: Normal Standing (>=85%)
    draw_state(5.8, 4.5, 2.4, 1.0, "Good Standing", "percentage >= 85%\n[Full Eligibility]", "#2563EB", "#EFF6FF")

    # State 3: Warning Standing (75% <= att < 85%)
    draw_state(5.8, 2.2, 2.4, 1.0, "Warning Standing", "75% <= att < 85%\n[Amber Badge]", "#D97706", "#FFFBEB")

    # State 4: Shortage / Detained (<75%)
    draw_state(9.2, 3.3, 2.1, 1.1, "Shortage Alert", "percentage < 75%\n[Red Detained Badge]", "#DC2626", "#FEF2F2")

    # Transitions
    ax.annotate('', xy=(4.6, 4.5), xytext=(3.6, 3.8), arrowprops=dict(arrowstyle='->', color='#2563EB', lw=1.3))
    ax.text(3.7, 4.4, "Daily Present", fontsize=7, color='#2563EB', weight='bold')

    ax.annotate('', xy=(4.6, 2.3), xytext=(3.6, 3.2), arrowprops=dict(arrowstyle='->', color='#D97706', lw=1.3))
    ax.text(3.7, 2.5, "Misses Classes", fontsize=7, color='#D97706', weight='bold')

    ax.annotate('', xy=(8.1, 3.5), xytext=(7.0, 2.4), arrowprops=dict(arrowstyle='->', color='#DC2626', lw=1.3))
    ax.text(7.7, 2.7, "att < 75%", fontsize=7.5, color='#DC2626', weight='bold')

    ax.annotate('', xy=(7.0, 4.3), xytext=(8.1, 3.7), arrowprops=dict(arrowstyle='->', color='#059669', lw=1.3))
    ax.text(7.6, 4.2, "Attends remedial", fontsize=7, color='#059669', weight='bold')

    plt.tight_layout()
    plt.savefig('uml_state_diagram.png', dpi=300)
    plt.close()
    print("Generated uml_state_diagram.png")


def create_deployment_diagram():
    fig, ax = plt.subplots(figsize=(10.5, 6.0), dpi=300)
    ax.axis('off')
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 6.0)

    ax.text(5.25, 5.6, 'Figure 7: UML Deployment Diagram — Three-Tier Operational Infrastructure', 
            fontsize=11.5, weight='bold', ha='center', fontfamily='serif', color='#0F2942')

    def draw_node(x, y, w, h, title, sub, comp_name, color="#1E3A8A", bg="#F8FAFC"):
        # 3D Node box
        b = FancyBboxPatch((x, y), w, h, boxstyle="square,pad=0", edgecolor=color, facecolor=bg, lw=1.5)
        ax.add_patch(b)
        ax.text(x + w/2, y + h - 0.25, f"<<device>>\n{title}", fontsize=8, weight='bold', ha='center', va='center', color=color)
        # Component box inside
        c = FancyBboxPatch((x + 0.2, y + 0.25), w - 0.4, h - 0.75, boxstyle="round,pad=0.08", edgecolor="#64748B", facecolor="#FFFFFF", lw=1.2)
        ax.add_patch(c)
        ax.text(x + w/2, y + (h - 0.5)/2 + 0.35, f"<<artifact>>\n{comp_name}", fontsize=7.8, weight='bold', ha='center', va='center', color="#0F172A")
        ax.text(x + w/2, y + 0.45, sub, fontsize=7, ha='center', va='center', style='italic', color="#64748B")

    # Node 1: Client
    draw_node(0.5, 1.2, 2.7, 3.6, "Client Device\n(PC / Smartphone)", "Chrome / Edge / Firefox", "React.js SPA Bundle\n(HTML5, CSS, Axios)", "#0D9488", "#F0FDFA")

    # Node 2: App Server
    draw_node(4.0, 1.2, 2.9, 3.6, "Application Server\n(Linux / Windows)", "OpenJDK 17 LTS", "Spring Boot REST Service\n(Security, JPA, JWT)", "#1E3A8A", "#EFF6FF")

    # Node 3: DB Server
    draw_node(7.5, 1.2, 2.5, 3.6, "Database Server\n(Persistent Store)", "TCP Port 3306", "MySQL 8.0 RDBMS\n(InnoDB Engine)", "#EA580C", "#FFF7ED")

    # Network links
    ax.plot([3.2, 4.0], [3.0, 3.0], color="#0D9488", lw=2.0)
    ax.text(3.6, 3.2, "HTTPS\n(TLS 1.3)", fontsize=7.2, weight='bold', ha='center', color="#0D9488")

    ax.plot([6.9, 7.5], [3.0, 3.0], color="#1E3A8A", lw=2.0)
    ax.text(7.2, 3.2, "JDBC\n(HikariCP)", fontsize=7.2, weight='bold', ha='center', color="#1E3A8A")

    plt.tight_layout()
    plt.savefig('uml_deployment_diagram.png', dpi=300)
    plt.close()
    print("Generated uml_deployment_diagram.png")


if __name__ == '__main__':
    create_context_diagram()
    create_usecase_diagram()
    create_class_diagram()
    create_sequence_diagram()
    create_activity_diagram()
    create_state_diagram()
    create_deployment_diagram()
