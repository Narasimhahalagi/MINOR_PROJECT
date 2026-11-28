import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Ellipse, Rectangle, Polygon
import numpy as np

def create_client_server_model():
    fig, ax = plt.subplots(figsize=(10.5, 6.2), dpi=300)
    ax.axis('off')
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 6.2)

    ax.text(5.25, 5.75, 'Figure 4: Client-Server Model of ISE Department Web Portal', 
            fontsize=12, weight='bold', ha='center', fontfamily='serif', color='#0F2942')

    # Client Side (Left)
    c_box = FancyBboxPatch((0.6, 1.2), 3.8, 4.0, boxstyle="round,pad=0.15", 
                           edgecolor="#0D9488", facecolor="#F0FDFA", linewidth=2.0)
    ax.add_patch(c_box)
    ax.text(2.5, 4.85, "CLIENT TIER\n(User Devices & Web Browser)", 
            fontsize=10.5, weight='bold', ha='center', va='center', color="#0F766E")

    # Client subcomponents
    def draw_sub(x, y, w, h, t1, t2, col, bg):
        b = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08", edgecolor=col, facecolor=bg, lw=1.2)
        ax.add_patch(b)
        ax.text(x + w/2, y + h*0.62, t1, fontsize=8, weight='bold', ha='center', va='center', color=col)
        ax.text(x + w/2, y + h*0.3, t2, fontsize=7, ha='center', va='center', color="#334155")

    draw_sub(0.9, 3.7, 3.2, 0.75, "React.js Single Page App", "Dynamic UI Components & Router", "#0D9488", "#FFFFFF")
    draw_sub(0.9, 2.7, 3.2, 0.75, "Axios REST Client", "Bearer JWT Header Injection", "#0D9488", "#FFFFFF")
    draw_sub(0.9, 1.6, 3.2, 0.85, "Local Session Storage", "JWT Token Cache & Role Claims", "#0D9488", "#FFFFFF")

    # Server Side (Right)
    s_box = FancyBboxPatch((6.1, 1.2), 3.8, 4.0, boxstyle="round,pad=0.15", 
                           edgecolor="#1E3A8A", facecolor="#EFF6FF", linewidth=2.0)
    ax.add_patch(s_box)
    ax.text(8.0, 4.85, "SERVER TIER\n(Spring Boot REST & MySQL)", 
            fontsize=10.5, weight='bold', ha='center', va='center', color="#1E3A8A")

    # Server subcomponents
    draw_sub(6.4, 3.7, 3.2, 0.75, "Spring Security Gateway", "JWT Filter & RBAC Authorization", "#1E3A8A", "#FFFFFF")
    draw_sub(6.4, 2.7, 3.2, 0.75, "Business Services & APIs", "Attendance, CIE Marks, Resources", "#1E3A8A", "#FFFFFF")
    draw_sub(6.4, 1.6, 3.2, 0.85, "MySQL Database & JPA", "Relational Storage & ACID Tx", "#1E3A8A", "#FFFFFF")

    # Arrows in between
    # Request arrow
    ax.annotate('', xy=(6.0, 3.5), xytext=(4.5, 3.5),
                arrowprops=dict(arrowstyle='->', color='#2563EB', lw=2.2))
    ax.text(5.25, 3.75, "HTTP / HTTPS Requests\n(JSON Payloads + Bearer JWT)", fontsize=7.5, weight='bold', ha='center', color="#1D4ED8")

    # Response arrow
    ax.annotate('', xy=(4.5, 2.3), xytext=(6.0, 2.3),
                arrowprops=dict(arrowstyle='->', color='#059669', lw=2.2))
    ax.text(5.25, 2.05, "JSON REST Responses\n(Status Codes, Data, Tokens)", fontsize=7.5, weight='bold', ha='center', color="#047857")

    plt.tight_layout()
    plt.savefig('design_fig4_client_server.png', dpi=300)
    plt.close()
    print("Generated design_fig4_client_server.png")


def create_state_models():
    # 1. User Auth & Session State Model
    fig, ax = plt.subplots(figsize=(10.5, 5.0), dpi=300)
    ax.axis('off')
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 5.0)

    ax.text(5.25, 4.6, 'Figure 5.2.1: User Authentication & Session State Model', 
            fontsize=11.5, weight='bold', ha='center', fontfamily='serif', color='#0F2942')

    # Initial state
    init = Ellipse((0.8, 2.5), 0.25, 0.25, facecolor="#000000", edgecolor="#000000")
    ax.add_patch(init)

    def draw_state(x, y, w, h, t1, t2, border, fill):
        b = FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle="round,pad=0.1", edgecolor=border, facecolor=fill, lw=1.4)
        ax.add_patch(b)
        ax.text(x, y + 0.12, t1, fontsize=8, weight='bold', ha='center', va='center', color=border)
        ax.text(x, y - 0.14, t2, fontsize=7, ha='center', va='center', color="#334155")

    draw_state(2.3, 2.5, 1.8, 0.9, "Logged Out", "Public Access Only", "#475569", "#F1F5F9")
    draw_state(5.0, 3.6, 2.2, 0.9, "Authenticating", "BCrypt & Credential Check", "#B45309", "#FEF3C7")
    draw_state(8.2, 2.5, 2.4, 1.0, "Authenticated Active", "Valid JWT Token Cached", "#059669", "#ECFDF5")
    draw_state(5.0, 1.4, 2.2, 0.9, "Session Expired", "JWT Expiration (24h)", "#DC2626", "#FEF2F2")

    # Transitions
    ax.annotate('', xy=(1.4, 2.5), xytext=(0.95, 2.5), arrowprops=dict(arrowstyle='->', color='#334155', lw=1.2))
    
    # Logged Out -> Authenticating
    ax.annotate('', xy=(4.0, 3.5), xytext=(3.1, 2.8), arrowprops=dict(arrowstyle='->', color='#B45309', lw=1.3))
    ax.text(3.3, 3.3, "Submit login", fontsize=7, weight='bold', color='#B45309')

    # Authenticating -> Active
    ax.annotate('', xy=(7.1, 2.9), xytext=(6.1, 3.6), arrowprops=dict(arrowstyle='->', color='#059669', lw=1.3))
    ax.text(6.8, 3.4, "Success [Valid JWT]", fontsize=7, weight='bold', color='#059669')

    # Authenticating -> Logged Out (Failure)
    ax.annotate('', xy=(2.7, 2.05), xytext=(4.0, 3.2), arrowprops=dict(arrowstyle='->', color='#DC2626', lw=1.2, linestyle='--'))
    ax.text(3.1, 2.3, "Fail [Invalid]", fontsize=7, color='#DC2626')

    # Active -> Expired
    ax.annotate('', xy=(6.1, 1.4), xytext=(7.3, 2.1), arrowprops=dict(arrowstyle='->', color='#DC2626', lw=1.3))
    ax.text(6.9, 1.6, "Token timeout", fontsize=7, color='#DC2626')

    # Expired -> Logged Out
    ax.annotate('', xy=(3.1, 2.2), xytext=(3.9, 1.4), arrowprops=dict(arrowstyle='->', color='#475569', lw=1.3))
    ax.text(3.2, 1.6, "Clear storage", fontsize=7, color='#475569')

    # Active -> Logged Out (Manual)
    ax.annotate('', xy=(3.2, 2.5), xytext=(7.0, 2.5), arrowprops=dict(arrowstyle='->', color='#475569', lw=1.3))
    ax.text(5.1, 2.65, "User Logout", fontsize=7.5, weight='bold', color='#475569', ha='center')

    plt.tight_layout()
    plt.savefig('design_fig5_2_1_auth_state.png', dpi=300)
    plt.close()

    # 2. CIE Marks Lifecycle State Model
    fig, ax = plt.subplots(figsize=(10.5, 4.8), dpi=300)
    ax.axis('off')
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 4.8)

    ax.text(5.25, 4.4, 'Figure 5.2.3: Continuous Internal Evaluation (CIE) Marks Lifecycle State Model', 
            fontsize=11.5, weight='bold', ha='center', fontfamily='serif', color='#0F2942')

    init2 = Ellipse((0.8, 2.4), 0.25, 0.25, facecolor="#000000", edgecolor="#000000")
    ax.add_patch(init2)

    draw_state(2.3, 2.4, 2.0, 0.9, "Assessment Created", "IA1/IA2/Assignment", "#2563EB", "#EFF6FF")
    draw_state(5.0, 3.3, 2.2, 0.9, "Marks Draft Entry", "Faculty scoring grid", "#D97706", "#FFFBEB")
    draw_state(8.0, 3.3, 2.2, 0.9, "Validated & Saved", "Ceiling score check", "#059669", "#ECFDF5")
    draw_state(8.0, 1.5, 2.2, 0.9, "Published to Student", "Confidential view", "#7C3AED", "#F5F3FF")
    draw_state(4.5, 1.5, 2.2, 0.9, "NBA Audit Archived", "Exportable PDF sheet", "#475569", "#F1F5F9")

    # Transitions
    ax.annotate('', xy=(1.3, 2.4), xytext=(0.95, 2.4), arrowprops=dict(arrowstyle='->', color='#334155', lw=1.2))
    ax.annotate('', xy=(3.9, 3.1), xytext=(3.1, 2.7), arrowprops=dict(arrowstyle='->', color='#2563EB', lw=1.3))
    ax.text(3.3, 3.0, "Open test", fontsize=7)

    ax.annotate('', xy=(6.9, 3.3), xytext=(6.1, 3.3), arrowprops=dict(arrowstyle='->', color='#059669', lw=1.3))
    ax.text(6.5, 3.45, "Validate", fontsize=7, weight='bold', color='#059669')

    ax.annotate('', xy=(8.0, 2.0), xytext=(8.0, 2.85), arrowprops=dict(arrowstyle='->', color='#7C3AED', lw=1.3))
    ax.text(8.1, 2.4, "Publish", fontsize=7, weight='bold', color='#7C3AED')

    ax.annotate('', xy=(5.6, 1.5), xytext=(6.9, 1.5), arrowprops=dict(arrowstyle='->', color='#475569', lw=1.3))
    ax.text(6.2, 1.65, "Archive marks", fontsize=7, color='#475569')

    plt.tight_layout()
    plt.savefig('design_fig5_2_3_cie_state.png', dpi=300)
    plt.close()

    # 3. Department Circular State Model
    fig, ax = plt.subplots(figsize=(10.5, 4.6), dpi=300)
    ax.axis('off')
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 4.6)

    ax.text(5.25, 4.2, 'Figure 5.2.4: Department Circular & Urgent Announcement Lifecycle', 
            fontsize=11.5, weight='bold', ha='center', fontfamily='serif', color='#0F2942')

    init3 = Ellipse((0.8, 2.2), 0.25, 0.25, facecolor="#000000", edgecolor="#000000")
    ax.add_patch(init3)

    draw_state(2.3, 2.2, 2.0, 0.9, "Notice Drafted", "Title, body & PDF", "#2563EB", "#EFF6FF")
    draw_state(5.2, 3.1, 2.2, 0.9, "Broadcast Active", "Public & Student feed", "#059669", "#ECFDF5")
    draw_state(5.2, 1.3, 2.2, 0.9, "Urgent Alert Mode", "High-contrast ribbon", "#DC2626", "#FEF2F2")
    draw_state(8.5, 2.2, 2.2, 0.9, "Archived / Expired", "Moved from feed", "#475569", "#F1F5F9")

    # Transitions
    ax.annotate('', xy=(1.3, 2.2), xytext=(0.95, 2.2), arrowprops=dict(arrowstyle='->', color='#334155', lw=1.2))
    ax.annotate('', xy=(4.1, 2.9), xytext=(3.3, 2.5), arrowprops=dict(arrowstyle='->', color='#059669', lw=1.3))
    ax.text(3.5, 2.8, "Publish", fontsize=7)

    ax.annotate('', xy=(4.1, 1.5), xytext=(3.3, 1.9), arrowprops=dict(arrowstyle='->', color='#DC2626', lw=1.3))
    ax.text(3.3, 1.5, "Urgent flag", fontsize=7, color='#DC2626')

    ax.annotate('', xy=(7.4, 2.4), xytext=(6.3, 2.9), arrowprops=dict(arrowstyle='->', color='#475569', lw=1.3))
    ax.text(6.8, 2.8, "Expiry date", fontsize=7)

    ax.annotate('', xy=(7.4, 2.0), xytext=(6.3, 1.5), arrowprops=dict(arrowstyle='->', color='#475569', lw=1.3))
    ax.text(6.8, 1.6, "Dismiss / Archive", fontsize=7)

    plt.tight_layout()
    plt.savefig('design_fig5_2_4_circular_state.png', dpi=300)
    plt.close()
    print("Generated state models.")


def create_swimlane_activity_model():
    fig, ax = plt.subplots(figsize=(11.5, 8.5), dpi=300)
    ax.axis('off')
    ax.set_xlim(0, 11.5)
    ax.set_ylim(0, 8.5)

    ax.text(5.75, 8.15, 'Figure 6: Swimlane Activity Model — Attendance Recording & Shortage Alert Workflow', 
            fontsize=12, weight='bold', ha='center', fontfamily='serif', color='#0F2942')

    # Swimlanes (4 vertical lanes)
    lanes = [
        ("Course Faculty", 0.5, 2.8, "#B45309", "#FEF3C7"),
        ("React.js Frontend UI", 3.3, 2.8, "#0D9488", "#CCFBF1"),
        ("Spring Boot Backend API", 6.1, 2.8, "#1E3A8A", "#DBEAFE"),
        ("MySQL Database Layer", 8.9, 2.3, "#C2410C", "#FFEDD5")
    ]

    for title, x, w, border_col, bg_col in lanes:
        # Lane box
        r = Rectangle((x, 0.4), w, 7.4, edgecolor="#94A3B8", facecolor="#FAFAFA", lw=1.2)
        ax.add_patch(r)
        # Header box
        hdr = Rectangle((x, 7.3), w, 0.5, edgecolor=border_col, facecolor=bg_col, lw=1.2)
        ax.add_patch(hdr)
        ax.text(x + w/2, 7.55, title, fontsize=8.5, weight='bold', ha='center', va='center', color=border_col)

    # Initial Node
    init = Ellipse((1.9, 6.9), 0.22, 0.22, facecolor="#000000", edgecolor="#000000")
    ax.add_patch(init)

    def draw_act(x, y, w, h, text, color="#1E3A8A", fill="#EFF6FF"):
        b = FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle="round,pad=0.08", edgecolor=color, facecolor=fill, lw=1.2)
        ax.add_patch(b)
        ax.text(x, y, text, fontsize=7.2, weight='bold', ha='center', va='center', color=color)

    def draw_dec(x, y, w, h):
        pts = np.array([[x, y + h/2], [x + w/2, y], [x, y - h/2], [x - w/2, y]])
        poly = Polygon(pts, closed=True, edgecolor="#B45309", facecolor="#FEF3C7", lw=1.2)
        ax.add_patch(poly)

    # Steps
    # 1. Faculty selects course
    draw_act(1.9, 6.2, 2.3, 0.45, "Select Course & Date", "#B45309", "#FFFFFF")
    ax.annotate('', xy=(1.9, 6.45), xytext=(1.9, 6.78), arrowprops=dict(arrowstyle='->', color='#334155', lw=1.2))

    # 2. Frontend requests roster
    draw_act(4.7, 6.2, 2.4, 0.45, "Dispatch GET /roster", "#0D9488", "#FFFFFF")
    ax.annotate('', xy=(3.5, 6.2), xytext=(3.05, 6.2), arrowprops=dict(arrowstyle='->', color='#334155', lw=1.2))

    # 3. Backend queries database
    draw_act(7.5, 6.2, 2.4, 0.45, "Execute Student Query", "#1E3A8A", "#FFFFFF")
    ax.annotate('', xy=(6.3, 6.2), xytext=(5.9, 6.2), arrowprops=dict(arrowstyle='->', color='#334155', lw=1.2))

    # 4. DB fetches roster
    draw_act(10.05, 5.4, 1.8, 0.45, "Fetch Roster Rows", "#C2410C", "#FFFFFF")
    ax.annotate('', xy=(9.15, 5.4), xytext=(8.7, 6.0), arrowprops=dict(arrowstyle='->', color='#334155', lw=1.2))

    # 5. UI renders attendance grid
    draw_act(4.7, 5.4, 2.4, 0.45, "Render Attendance Grid\n(Default: All Present)", "#0D9488", "#FFFFFF")
    ax.annotate('', xy=(5.9, 5.4), xytext=(9.15, 5.4), arrowprops=dict(arrowstyle='->', color='#059669', lw=1.2, linestyle='--'))

    # 6. Faculty toggles absentees & submits
    draw_act(1.9, 4.6, 2.4, 0.45, "Toggle Absentees (P/A)\n& Click 'Submit'", "#B45309", "#FFFFFF")
    ax.annotate('', xy=(1.9, 4.85), xytext=(3.5, 5.4), arrowprops=dict(arrowstyle='->', color='#334155', lw=1.2))

    # 7. Frontend submits POST
    draw_act(4.7, 4.6, 2.4, 0.45, "POST /api/attendance/mark\n(Bearer JWT + Records)", "#0D9488", "#FFFFFF")
    ax.annotate('', xy=(3.5, 4.6), xytext=(3.1, 4.6), arrowprops=dict(arrowstyle='->', color='#334155', lw=1.2))

    # 8. Backend validates JWT & Role
    draw_act(7.5, 4.6, 2.4, 0.45, "Validate JWT & Claims", "#1E3A8A", "#FFFFFF")
    ax.annotate('', xy=(6.3, 4.6), xytext=(5.9, 4.6), arrowprops=dict(arrowstyle='->', color='#334155', lw=1.2))

    # Decision: Valid?
    draw_dec(7.5, 3.7, 1.6, 0.55)
    ax.text(7.5, 3.7, "Role ==\nFACULTY?", fontsize=6.8, ha='center', va='center', weight='bold', color="#B45309")
    ax.annotate('', xy=(7.5, 4.0), xytext=(7.5, 4.35), arrowprops=dict(arrowstyle='->', color='#334155', lw=1.2))

    # Reject branch
    ax.annotate('', xy=(4.7, 3.7), xytext=(6.7, 3.7), arrowprops=dict(arrowstyle='->', color='#DC2626', lw=1.2))
    ax.text(5.7, 3.85, "[No: 403 Forbidden]", fontsize=6.8, weight='bold', color='#DC2626')

    # Accept branch: Insert into DB
    draw_act(10.05, 3.7, 1.9, 0.5, "Batch INSERT into\nattendance_logs", "#C2410C", "#FFFFFF")
    ax.annotate('', xy=(9.1, 3.7), xytext=(8.3, 3.7), arrowprops=dict(arrowstyle='->', color='#059669', lw=1.2))
    ax.text(8.7, 3.85, "[Yes]", fontsize=6.8, weight='bold', color='#059669')

    # Backend computes percentages
    draw_act(7.5, 2.7, 2.4, 0.5, "Compute Cumulative %\n& Flag <75% Shortage", "#1E3A8A", "#FFFFFF")
    ax.annotate('', xy=(8.7, 2.7), xytext=(9.1, 3.4), arrowprops=dict(arrowstyle='->', color='#334155', lw=1.2))

    # Return HTTP 200 to Frontend
    draw_act(4.7, 2.7, 2.4, 0.45, "Return HTTP 200 OK\n+ Shortage Badges", "#0D9488", "#FFFFFF")
    ax.annotate('', xy=(5.9, 2.7), xytext=(6.3, 2.7), arrowprops=dict(arrowstyle='->', color='#059669', lw=1.2))

    # Faculty UI shows success toast
    draw_act(1.9, 2.7, 2.3, 0.45, "Display Success Toast\n& Shortage Summary", "#B45309", "#FFFFFF")
    ax.annotate('', xy=(3.05, 2.7), xytext=(3.5, 2.7), arrowprops=dict(arrowstyle='->', color='#059669', lw=1.2))

    # Student portal update
    draw_act(4.7, 1.6, 2.4, 0.45, "Auto-refresh Student\nDashboard Gauges", "#0D9488", "#FFFFFF")
    ax.annotate('', xy=(4.7, 1.85), xytext=(4.7, 2.45), arrowprops=dict(arrowstyle='->', color='#334155', lw=1.2))

    # Final Node
    fin_outer = Ellipse((4.7, 0.85), 0.3, 0.3, facecolor="none", edgecolor="#000000", lw=1.4)
    fin_inner = Ellipse((4.7, 0.85), 0.18, 0.18, facecolor="#000000", edgecolor="#000000")
    ax.add_patch(fin_outer)
    ax.add_patch(fin_inner)
    ax.annotate('', xy=(4.7, 1.0), xytext=(4.7, 1.35), arrowprops=dict(arrowstyle='->', color='#334155', lw=1.2))

    plt.tight_layout()
    plt.savefig('design_fig6_swimlane.png', dpi=300)
    plt.close()
    print("Generated design_fig6_swimlane.png")


def create_ui_mockups():
    # Helper for UI frame
    def draw_browser_frame(ax, title):
        # Window outer
        win = FancyBboxPatch((0.2, 0.2), 9.6, 5.6, boxstyle="round,pad=0.08", edgecolor="#64748B", facecolor="#FFFFFF", lw=1.5)
        ax.add_patch(win)
        # Title bar
        tbar = FancyBboxPatch((0.2, 5.3), 9.6, 0.5, boxstyle="round,pad=0", edgecolor="#64748B", facecolor="#F1F5F9", lw=1.2)
        ax.add_patch(tbar)
        # Window buttons
        ax.add_patch(Ellipse((0.5, 5.55), 0.14, 0.14, facecolor="#EF4444", edgecolor="none"))
        ax.add_patch(Ellipse((0.75, 5.55), 0.14, 0.14, facecolor="#F59E0B", edgecolor="none"))
        ax.add_patch(Ellipse((1.0, 5.55), 0.14, 0.14, facecolor="#10B981", edgecolor="none"))
        # Address bar
        addr = FancyBboxPatch((1.6, 5.4), 6.8, 0.3, boxstyle="round,pad=0.04", edgecolor="#CBD5E1", facecolor="#FFFFFF", lw=1.0)
        ax.add_patch(addr)
        ax.text(1.8, 5.55, f"https://ise.sdmcet.ac.in/{title}", fontsize=7.5, va='center', color="#475569")

    # UI 1: Public Landing Page
    fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
    ax.axis('off')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    draw_browser_frame(ax, "home")

    # Navbar
    nav = Rectangle((0.2, 4.6), 9.6, 0.7, facecolor="#003366", edgecolor="none")
    ax.add_patch(nav)
    ax.text(0.5, 4.95, "SDMCET - Dept of Information Science & Engineering", fontsize=9.5, weight='bold', color="#FFFFFF", va='center')
    ax.text(8.8, 4.95, "Login [Portal]", fontsize=8, weight='bold', color="#FEF08A", va='center')
    ax.text(6.2, 4.95, "About   Faculty   Syllabus   Placements   Events", fontsize=7.5, color="#E2E8F0", va='center')

    # Hero Banner
    hero = Rectangle((0.2, 3.2), 9.6, 1.4, facecolor="#EBF8FF", edgecolor="none")
    ax.add_patch(hero)
    ax.text(5.0, 4.1, "Empowering Future Innovators with Excellence in Information Science", fontsize=11, weight='bold', color="#1E3A8A", ha='center')
    ax.text(5.0, 3.65, "Autonomous Institution Affiliated to VTU | Accredited by NBA & NAAC 'A' Grade", fontsize=8.5, color="#3B82F6", ha='center')

    # 3 Feature Cards
    def draw_card(x, title, val, sub):
        c = FancyBboxPatch((x, 1.2), 2.8, 1.7, boxstyle="round,pad=0.06", edgecolor="#CBD5E1", facecolor="#F8FAFC", lw=1.2)
        ax.add_patch(c)
        ax.text(x + 1.4, 2.55, title, fontsize=8.5, weight='bold', ha='center', color="#0F172A")
        ax.text(x + 1.4, 2.05, val, fontsize=16, weight='bold', ha='center', color="#2563EB")
        ax.text(x + 1.4, 1.55, sub, fontsize=7.2, ha='center', color="#64748B")

    draw_card(0.5, "Placement Record", "94.2%", "Highest Package: 24.5 LPA")
    draw_card(3.6, "Faculty Profiles", "18 Ph.D & M.Tech", "AI, Cloud & Cyber Security")
    draw_card(6.7, "Continuous Evaluation", "100% Digital", "Instant Attendance & Marks")

    ax.text(5.0, 0.5, "Figure 7.1: UI Mockup — Public Department Landing Page", fontsize=9.5, weight='bold', ha='center', color="#0F2942")
    plt.tight_layout()
    plt.savefig('ui_mockup_1_landing.png', dpi=300)
    plt.close()

    # UI 2: Faculty Attendance Interface
    fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
    ax.axis('off')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    draw_browser_frame(ax, "faculty/attendance")

    # Header bar
    nav2 = Rectangle((0.2, 4.7), 9.6, 0.6, facecolor="#1E3A8A", edgecolor="none")
    ax.add_patch(nav2)
    ax.text(0.5, 5.0, "Faculty Academic Console | Attendance Entry", fontsize=9, weight='bold', color="#FFFFFF", va='center')
    ax.text(8.8, 5.0, "Prof. Rajesh K. [Logout]", fontsize=7.5, color="#BFDBFE", va='center')

    # Controls row
    ax.text(0.5, 4.3, "Course: 22IS52 - Software Engineering   |   Date: 27-Oct-2026   |   Hour Slot: 3 (11:00 AM)", fontsize=8, weight='bold', color="#1E293B")
    togg = FancyBboxPatch((7.6, 4.15), 2.0, 0.35, boxstyle="round,pad=0.04", edgecolor="#059669", facecolor="#ECFDF5")
    ax.add_patch(togg)
    ax.text(8.6, 4.32, "[✓] Mark All Present", fontsize=7.5, weight='bold', color="#059669", ha='center', va='center')

    # Attendance Table Header
    th = Rectangle((0.5, 3.65), 9.0, 0.35, facecolor="#E2E8F0", edgecolor="#CBD5E1")
    ax.add_patch(th)
    ax.text(0.8, 3.82, "USN", fontsize=7.5, weight='bold', va='center')
    ax.text(2.6, 3.82, "Student Full Name", fontsize=7.5, weight='bold', va='center')
    ax.text(5.6, 3.82, "Attended / Total", fontsize=7.5, weight='bold', va='center')
    ax.text(7.2, 3.82, "Attendance %", fontsize=7.5, weight='bold', va='center')
    ax.text(8.6, 3.82, "Today Status", fontsize=7.5, weight='bold', va='center')

    # Table rows
    rows = [
        ("2SD23IS001", "Amogha N.", "28 / 30", "93.3% [OK]", "[ P ]", "#059669"),
        ("2SD23IS015", "Kiran Desai", "21 / 30", "70.0% [ALERT]", "[ A ]", "#DC2626"),
        ("2SD23IS046", "Sneha R.", "29 / 30", "96.6% [OK]", "[ P ]", "#059669"),
        ("2SD23IS049", "Soumya B.", "27 / 30", "90.0% [OK]", "[ P ]", "#059669"),
        ("2SD23IS060", "Megha C. B.", "22 / 30", "73.3% [ALERT]", "[ A ]", "#DC2626")
    ]
    for idx, (usn, name, cnt, pct, stat, col) in enumerate(rows):
        y = 3.25 - idx*0.35
        ax.plot([0.5, 9.5], [y - 0.05, y - 0.05], color="#E2E8F0", lw=0.8)
        ax.text(0.8, y + 0.1, usn, fontsize=7.2, va='center')
        ax.text(2.6, y + 0.1, name, fontsize=7.2, va='center')
        ax.text(5.6, y + 0.1, cnt, fontsize=7.2, va='center')
        ax.text(7.2, y + 0.1, pct, fontsize=7.2, weight='bold', color=col, va='center')
        ax.text(8.6, y + 0.1, stat, fontsize=7.5, weight='bold', color=col, va='center')

    # Save button
    s_btn = FancyBboxPatch((4.0, 1.0), 2.2, 0.45, boxstyle="round,pad=0.06", edgecolor="#1D4ED8", facecolor="#2563EB")
    ax.add_patch(s_btn)
    ax.text(5.1, 1.22, "Save & Commit Attendance", fontsize=8, weight='bold', color="#FFFFFF", ha='center', va='center')

    ax.text(5.0, 0.4, "Figure 7.6: UI Mockup — Faculty Daily Attendance Entry Interface", fontsize=9.5, weight='bold', ha='center', color="#0F2942")
    plt.tight_layout()
    plt.savefig('ui_mockup_3_attendance_console.png', dpi=300)
    plt.close()

    # UI 3: Student Dashboard
    fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
    ax.axis('off')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    draw_browser_frame(ax, "student/dashboard")

    # Nav
    nav3 = Rectangle((0.2, 4.7), 9.6, 0.6, facecolor="#0F766E", edgecolor="none")
    ax.add_patch(nav3)
    ax.text(0.5, 5.0, "Student Academic Self-Service Portal", fontsize=9, weight='bold', color="#FFFFFF", va='center')
    ax.text(8.8, 5.0, "USN: 2SD23IS046 [Logout]", fontsize=7.5, color="#CCFBF1", va='center')

    # Student Overview Card
    p_card = FancyBboxPatch((0.5, 3.2), 4.3, 1.3, boxstyle="round,pad=0.06", edgecolor="#CBD5E1", facecolor="#F0FDF4")
    ax.add_patch(p_card)
    ax.text(0.8, 4.15, "Overall Attendance Standing", fontsize=8.5, weight='bold', color="#166534")
    ax.text(0.8, 3.65, "91.4%  [ELIGIBLE]", fontsize=14, weight='bold', color="#15803D")
    ax.text(0.8, 3.35, "Above 75% threshold across all registered subjects", fontsize=6.8, color="#475569")

    # Alert Card
    a_card = FancyBboxPatch((5.2, 3.2), 4.3, 1.3, boxstyle="round,pad=0.06", edgecolor="#FCA5A5", facecolor="#FEF2F2")
    ax.add_patch(a_card)
    ax.text(5.5, 4.15, "Continuous Evaluation (CIE) Standing", fontsize=8.5, weight='bold', color="#991B1B")
    ax.text(5.5, 3.65, "IA-1 Average: 26.5 / 30", fontsize=13, weight='bold', color="#B91C1C")
    ax.text(5.5, 3.35, "Next Assessment: IA-2 scheduled on Nov 12, 2026", fontsize=6.8, color="#475569")

    # Subject Progress list
    ax.text(0.5, 2.8, "Registered Subject Attendance & CIE Breakdown (5th Sem ISE):", fontsize=8, weight='bold', color="#1E293B")
    subs = [
        ("22IS51 - Computer Networks", "Attendance: 94%", "IA1: 28/30", "#059669"),
        ("22IS52 - Software Engineering", "Attendance: 96%", "IA1: 27/30", "#059669"),
        ("22IS53 - Database Systems", "Attendance: 88%", "IA1: 25/30", "#059669"),
        ("22IS54 - Cloud Computing", "Attendance: 87%", "IA1: 26/30", "#059669")
    ]
    for i, (code, att, ia, col) in enumerate(subs):
        y = 2.4 - i*0.42
        r_box = FancyBboxPatch((0.5, y - 0.1), 9.0, 0.35, boxstyle="round,pad=0.04", edgecolor="#E2E8F0", facecolor="#F8FAFC")
        ax.add_patch(r_box)
        ax.text(0.8, y + 0.08, code, fontsize=7.2, weight='bold', va='center')
        ax.text(5.0, y + 0.08, att, fontsize=7.2, weight='bold', color=col, va='center')
        ax.text(7.5, y + 0.08, ia, fontsize=7.2, va='center')

    ax.text(5.0, 0.35, "Figure 7.8: UI Mockup — Student Academic Dashboard & Progress View", fontsize=9.5, weight='bold', ha='center', color="#0F2942")
    plt.tight_layout()
    plt.savefig('ui_mockup_5_student_dashboard.png', dpi=300)
    plt.close()
    print("Generated UI mockups.")

if __name__ == '__main__':
    create_client_server_model()
    create_state_models()
    create_swimlane_activity_model()
    create_ui_mockups()
