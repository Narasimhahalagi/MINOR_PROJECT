"""
ISE Department Portal — Final UML Diagram Generator
Generates all 9 diagrams as high-quality PNG files into D:/MINOR_PROJECT/UML_Diagrams/
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import matplotlib.patheffects as pe
import numpy as np
import os

OUT = r"D:\MINOR_PROJECT\UML_Diagrams"
os.makedirs(OUT, exist_ok=True)

PRIMARY   = "#003366"
ACCENT    = "#0EA5E9"
LIGHT_BG  = "#EFF6FF"
WHITE     = "#FFFFFF"
GRAY      = "#64748B"
LIGHTGRAY = "#F1F5F9"
GREEN     = "#16A34A"
ORANGE    = "#EA580C"
PURPLE    = "#7C3AED"
RED       = "#DC2626"

def save(fig, name):
    path = os.path.join(OUT, name)
    fig.savefig(path, dpi=150, bbox_inches='tight', facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"Saved: {name}")

def title_banner(ax, title, subtitle=""):
    ax.text(0.5, 0.97, title, transform=ax.transAxes,
            fontsize=15, fontweight='bold', color=PRIMARY,
            ha='center', va='top')
    if subtitle:
        ax.text(0.5, 0.93, subtitle, transform=ax.transAxes,
                fontsize=9, color=GRAY, ha='center', va='top')

def box(ax, x, y, w, h, text, bg=LIGHT_BG, border=PRIMARY, fontsize=9,
        bold=False, radius=0.3, color=PRIMARY, multiline=False):
    fancy = FancyBboxPatch((x - w/2, y - h/2), w, h,
                           boxstyle=f"round,pad=0.05,rounding_size={radius}",
                           facecolor=bg, edgecolor=border, linewidth=1.5, zorder=3)
    ax.add_patch(fancy)
    weight = 'bold' if bold else 'normal'
    ax.text(x, y, text, ha='center', va='center', fontsize=fontsize,
            color=color, fontweight=weight, zorder=4,
            wrap=True, multialignment='center')

def oval(ax, x, y, w, h, text, bg=LIGHT_BG, border=PRIMARY, fontsize=8.5, color=PRIMARY):
    ellipse = mpatches.Ellipse((x, y), w, h, facecolor=bg, edgecolor=border, linewidth=1.5, zorder=3)
    ax.add_patch(ellipse)
    ax.text(x, y, text, ha='center', va='center', fontsize=fontsize,
            color=color, fontweight='normal', zorder=4, multialignment='center')

def arrow(ax, x1, y1, x2, y2, label='', color=PRIMARY, style='->', lw=1.5, dashed=False):
    ls = '--' if dashed else '-'
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle=style, color=color, lw=lw,
                                linestyle=ls, connectionstyle='arc3,rad=0'))
    if label:
        mx, my = (x1+x2)/2, (y1+y2)/2
        ax.text(mx+0.05, my+0.05, label, fontsize=7.5, color=color,
                ha='center', va='bottom', style='italic')

def stick_figure(ax, x, y, scale=0.18, label='', color=PRIMARY):
    # head
    head = plt.Circle((x, y + scale*1.1), scale*0.35, color=color, fill=False, linewidth=1.5, zorder=4)
    ax.add_patch(head)
    # body
    ax.plot([x, x], [y+scale*0.75, y-scale*0.3], color=color, lw=1.5, zorder=4)
    # arms
    ax.plot([x-scale*0.5, x+scale*0.5], [y+scale*0.4, y+scale*0.4], color=color, lw=1.5, zorder=4)
    # legs
    ax.plot([x, x-scale*0.4], [y-scale*0.3, y-scale*0.9], color=color, lw=1.5, zorder=4)
    ax.plot([x, x+scale*0.4], [y-scale*0.3, y-scale*0.9], color=color, lw=1.5, zorder=4)
    if label:
        ax.text(x, y - scale*1.1, label, ha='center', va='top', fontsize=8,
                color=color, fontweight='bold', zorder=4)

# ─────────────────────────────────────────────
# 1. USE CASE DIAGRAM
# ─────────────────────────────────────────────
def make_usecase():
    fig, ax = plt.subplots(figsize=(14, 10))
    fig.patch.set_facecolor(WHITE)
    ax.set_xlim(0, 14); ax.set_ylim(0, 10)
    ax.axis('off')

    # Title
    ax.text(7, 9.7, "USE CASE DIAGRAM", fontsize=16, fontweight='bold',
            color=PRIMARY, ha='center', va='top')
    ax.text(7, 9.3, "ISE Department Portal — SDMCET Dharwad", fontsize=9,
            color=GRAY, ha='center', va='top')

    # System boundary
    sys_box = FancyBboxPatch((2.8, 0.4), 8.4, 8.5,
                              boxstyle="round,pad=0.1", facecolor="#F8FAFF",
                              edgecolor=PRIMARY, linewidth=2.5, zorder=1)
    ax.add_patch(sys_box)
    ax.text(7, 8.7, "«system»\nISE Department Portal", ha='center', fontsize=9,
            color=PRIMARY, fontweight='bold', va='top')

    # Actors (outside boundary)
    actors = [
        (1.3, 7.5, "Guest"),
        (1.3, 4.5, "Student"),
        (1.3, 1.5, "Faculty"),
        (12.7, 4.5, "HOD /\nAdmin"),
    ]
    for ax_x, ax_y, lbl in actors:
        stick_figure(ax, ax_x, ax_y, label=lbl)

    # Use Cases (inside)
    uc_guest  = [(5.5, 8.0, "View Dept Info"),
                 (5.5, 7.2, "View Faculty Profiles"),
                 (5.5, 6.4, "View Notices & Events")]

    uc_student= [(7.5, 5.5, "Login / Logout"),
                 (5.5, 5.5, "View Attendance"),
                 (5.5, 4.7, "View CIE Marks"),
                 (5.5, 3.9, "Download Circulars")]

    uc_faculty= [(7.5, 3.0, "Enter CIE Marks"),
                 (7.5, 2.2, "Mark Attendance"),
                 (7.5, 1.4, "Upload Circulars"),
                 (9.5, 3.0, "Manage Students")]

    uc_hod    = [(10.5, 5.5, "Manage Users"),
                 (10.5, 4.7, "View Reports"),
                 (10.5, 3.9, "Approve Circulars"),
                 (10.5, 6.3, "System Config")]

    for x, y, t in uc_guest + uc_student + uc_faculty + uc_hod:
        oval(ax, x, y, 2.4, 0.58, t, bg="#DBEAFE", border=ACCENT, color=PRIMARY)

    # Connections: Guest
    for _, uy, _ in uc_guest:
        ax.annotate('', xy=(5.5-1.2, uy), xytext=(1.9, 7.5),
                    arrowprops=dict(arrowstyle='-', color=PRIMARY, lw=1.2))

    # Student
    for ux, uy, _ in uc_student:
        ax.annotate('', xy=(ux-1.2, uy), xytext=(1.9, 4.5),
                    arrowprops=dict(arrowstyle='-', color=PRIMARY, lw=1.2))

    # Faculty
    for ux, uy, _ in uc_faculty:
        ax.annotate('', xy=(ux-1.2, uy), xytext=(1.9, 1.5),
                    arrowprops=dict(arrowstyle='-', color=PRIMARY, lw=1.2))

    # HOD
    for ux, uy, _ in uc_hod:
        ax.annotate('', xy=(ux+1.2, uy), xytext=(12.1, 4.5),
                    arrowprops=dict(arrowstyle='-', color=PRIMARY, lw=1.2))

    # <<include>> Login
    for ux, uy, _ in [uc_student[1], uc_student[2], uc_student[3]]:
        ax.annotate('', xy=(7.5-1.2, 5.5), xytext=(ux+1.2, uy),
                    arrowprops=dict(arrowstyle='->', color=ACCENT, lw=1.0,
                                    linestyle='--'))
    ax.text(6.3, 5.1, '«include»', fontsize=6.5, color=ACCENT, style='italic')

    fig.tight_layout()
    save(fig, "01_Use_Case_Diagram.png")


# ─────────────────────────────────────────────
# 2. CLASS DIAGRAM
# ─────────────────────────────────────────────
def make_class():
    fig, ax = plt.subplots(figsize=(16, 12))
    fig.patch.set_facecolor(WHITE)
    ax.set_xlim(0, 16); ax.set_ylim(0, 12)
    ax.axis('off')
    ax.text(8, 11.7, "CLASS DIAGRAM", fontsize=16, fontweight='bold',
            color=PRIMARY, ha='center')
    ax.text(8, 11.35, "ISE Department Portal — SDMCET Dharwad", fontsize=9,
            color=GRAY, ha='center')

    def class_box(ax, x, y, name, attrs, ops, w=3.2, bg=LIGHT_BG):
        row_h = 0.32
        header_h = 0.45
        n_attrs = len(attrs); n_ops = len(ops)
        total_h = header_h + n_attrs*row_h + 0.15 + n_ops*row_h + 0.15
        top = y + total_h/2

        # Outer border
        outer = FancyBboxPatch((x - w/2, y - total_h/2), w, total_h,
                               boxstyle="square,pad=0", facecolor=bg,
                               edgecolor=PRIMARY, linewidth=1.8, zorder=3)
        ax.add_patch(outer)

        # Header
        hdr = FancyBboxPatch((x - w/2, top - header_h), w, header_h,
                              boxstyle="square,pad=0", facecolor=PRIMARY,
                              edgecolor=PRIMARY, linewidth=0, zorder=4)
        ax.add_patch(hdr)
        ax.text(x, top - header_h/2, name, ha='center', va='center',
                fontsize=9, color=WHITE, fontweight='bold', zorder=5)

        cur_y = top - header_h
        # Divider
        ax.plot([x-w/2, x+w/2], [cur_y, cur_y], color=PRIMARY, lw=1, zorder=4)

        # Attributes
        for i, attr in enumerate(attrs):
            ay = cur_y - (i+0.5)*row_h
            ax.text(x - w/2 + 0.1, ay, attr, ha='left', va='center',
                    fontsize=7, color="#1E293B", zorder=5)
        cur_y -= n_attrs*row_h + 0.05

        # Divider2
        ax.plot([x-w/2, x+w/2], [cur_y, cur_y], color=PRIMARY, lw=1,
                linestyle='--', zorder=4)

        # Operations
        for i, op in enumerate(ops):
            oy = cur_y - (i+0.5)*row_h
            ax.text(x - w/2 + 0.1, oy, op, ha='left', va='center',
                    fontsize=7, color="#475569", style='italic', zorder=5)

        return {'top': top, 'bottom': y - total_h/2,
                'left': x - w/2, 'right': x + w/2, 'cx': x, 'cy': y}

    entities = {
        'User':       class_box(ax,  8,  10.0, "User",
                        ["+ userId: Long", "+ username: String", "+ email: String",
                         "+ password: String", "+ role: Role", "+ isActive: boolean"],
                        ["+ login(): boolean", "+ logout(): void"]),

        'Faculty':    class_box(ax,  3.5, 7.0, "Faculty",
                        ["+ facultyId: Long", "+ name: String",
                         "+ designation: String", "+ specialization: String"],
                        ["+ uploadCIE(): void", "+ getStudents(): List"]),

        'Student':    class_box(ax, 12.5, 7.0, "Student",
                        ["+ studentId: Long", "+ usn: String",
                         "+ name: String", "+ semester: int", "+ section: String"],
                        ["+ getAttendance(): List", "+ getCIEMarks(): List"]),

        'Course':     class_box(ax,  8,  6.5, "Course",
                        ["+ courseId: Long", "+ courseCode: String",
                         "+ courseName: String", "+ semester: int", "+ credits: int"],
                        ["+ getEnrolledStudents(): List"]),

        'Attendance': class_box(ax,  2.2, 3.2, "Attendance",
                        ["+ attendId: Long", "+ date: LocalDate",
                         "+ status: Status", "+ sessionType: String"],
                        ["+ getPercentage(): double"]),

        'CIEMark':    class_box(ax,  5.8, 3.2, "CIEMark",
                        ["+ markId: Long", "+ cie1: int",
                         "+ cie2: int", "+ cie3: int", "+ total: int"],
                        ["+ computeTotal(): int"]),

        'Circular':   class_box(ax, 10.0, 3.2, "Circular",
                        ["+ circularId: Long", "+ title: String",
                         "+ fileUrl: String", "+ createdAt: DateTime"],
                        ["+ publish(): void"]),

        'Notice':     class_box(ax, 13.8, 3.2, "Notice",
                        ["+ noticeId: Long", "+ title: String",
                         "+ description: String", "+ isPublic: boolean"],
                        ["+ archive(): void"]),
    }

    def rel(a, b, atype='association', label='', mult_a='', mult_b=''):
        ea = entities[a]; eb = entities[b]
        x1, y1 = ea['cx'], ea['cy']
        x2, y2 = eb['cx'], eb['cy']
        lstyle = '--' if atype == 'dependency' else '-'
        head   = 'triangle' if atype == 'generalization' else '->'
        col    = ACCENT if atype == 'generalization' else GRAY
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle=f'-|>' if atype=='generalization' else '->',
                                    color=col, lw=1.5, linestyle=lstyle))
        mx, my = (x1+x2)/2, (y1+y2)/2
        if label:
            ax.text(mx+0.1, my+0.1, label, fontsize=7, color=GRAY, style='italic')
        if mult_a:
            ax.text(x1+(x2-x1)*0.12, y1+(y2-y1)*0.12, mult_a, fontsize=7, color=PRIMARY)
        if mult_b:
            ax.text(x1+(x2-x1)*0.85, y1+(y2-y1)*0.85, mult_b, fontsize=7, color=PRIMARY)

    rel('User', 'Faculty', 'generalization')
    rel('User', 'Student', 'generalization')
    rel('Faculty', 'Course', label='teaches', mult_a='1', mult_b='*')
    rel('Student', 'Attendance', label='has', mult_a='1', mult_b='*')
    rel('Student', 'CIEMark', label='scores', mult_a='1', mult_b='*')
    rel('Course', 'Attendance', label='recorded in', mult_a='1', mult_b='*')
    rel('Course', 'CIEMark', label='assessed by', mult_a='1', mult_b='*')
    rel('Faculty', 'Circular', label='uploads', mult_a='1', mult_b='*')
    rel('Faculty', 'Notice', label='creates', mult_a='1', mult_b='*')

    save(fig, "02_Class_Diagram.png")


# ─────────────────────────────────────────────
# 3. SEQUENCE DIAGRAM
# ─────────────────────────────────────────────
def make_sequence():
    fig, ax = plt.subplots(figsize=(16, 11))
    fig.patch.set_facecolor(WHITE)
    ax.set_xlim(0, 16); ax.set_ylim(0, 11)
    ax.axis('off')

    ax.text(8, 10.7, "SEQUENCE DIAGRAM", fontsize=16, fontweight='bold',
            color=PRIMARY, ha='center')
    ax.text(8, 10.35, "Faculty Login & CIE Mark Entry — ISE Department Portal",
            fontsize=9, color=GRAY, ha='center')

    lifelines = [
        (1.2,  "Faculty\n(User)"),
        (3.6,  "React UI\n(Browser)"),
        (6.0,  "Auth\nController"),
        (8.4,  "JWT\nService"),
        (10.8, "CIE\nController"),
        (13.2, "MySQL\nDatabase"),
    ]
    top_y = 9.9
    bottom_y = 0.4

    # Draw lifeline headers and dashed lines
    for lx, lname in lifelines:
        hdr = FancyBboxPatch((lx-0.9, top_y-0.5), 1.8, 0.5,
                              boxstyle="round,pad=0.05", facecolor=PRIMARY,
                              edgecolor=PRIMARY, linewidth=1.5, zorder=3)
        ax.add_patch(hdr)
        ax.text(lx, top_y-0.25, lname, ha='center', va='center',
                fontsize=7.5, color=WHITE, fontweight='bold', zorder=4)
        ax.plot([lx, lx], [top_y-0.5, bottom_y], color=PRIMARY,
                lw=1, linestyle='--', zorder=2, alpha=0.6)

    # Activation boxes
    def activation(lx, y_start, y_end, color=ACCENT):
        ab = FancyBboxPatch((lx-0.12, y_end), 0.24, y_start-y_end,
                             boxstyle="square,pad=0", facecolor=color,
                             edgecolor=PRIMARY, linewidth=1, alpha=0.7, zorder=3)
        ax.add_patch(ab)

    # Messages
    msgs = [
        # (from_x, to_x, y, label, dashed, return_msg)
        (1.2,  3.6,  9.2, "enter credentials",               False, False),
        (3.6,  6.0,  8.7, "POST /api/auth/login",            False, False),
        (6.0, 13.2,  8.2, "findByUsername(email)",           False, False),
        (13.2, 6.0,  7.7, "return User object",              True,  True),
        (6.0,  8.4,  7.2, "generateToken(user)",             False, False),
        (8.4,  6.0,  6.7, "return JWT token",                True,  True),
        (6.0,  3.6,  6.2, "200 OK + {token, role}",          True,  True),
        (3.6,  1.2,  5.7, "redirect → Dashboard",           True,  True),

        # Separator
        (None, None, 5.3, "── CIE Entry Phase ──",           False, False),

        (1.2,  3.6,  4.9, "open CIE Marks page",             False, False),
        (3.6, 10.8,  4.4, "GET /api/cie/marks (JWT header)", False, False),
        (10.8,13.2,  3.9, "fetchMarks(courseId, semester)",  False, False),
        (13.2,10.8,  3.4, "return mark records",             True,  True),
        (10.8, 3.6,  2.9, "200 OK + marks JSON",             True,  True),
        (1.2,  3.6,  2.4, "fill & submit marks form",        False, False),
        (3.6, 10.8,  1.9, "PUT /api/cie/marks  (JWT)",       False, False),
        (10.8,13.2,  1.4, "updateMarks(data)",               False, False),
        (13.2,10.8,  0.9, "success",                         True,  True),
        (10.8, 3.6,  0.55,"200 OK — marks saved",            True,  True),
    ]

    for from_x, to_x, y, label, dashed, is_ret in msgs:
        if from_x is None:
            # Separator label
            ax.text(8, y, label, ha='center', va='center', fontsize=8,
                    color=ACCENT, fontweight='bold',
                    bbox=dict(boxstyle='round,pad=0.3', facecolor='#EFF6FF',
                              edgecolor=ACCENT, alpha=0.8))
            continue

        ls = '--' if dashed else '-'
        col = GRAY if is_ret else PRIMARY
        ax.annotate('', xy=(to_x, y), xytext=(from_x, y),
                    arrowprops=dict(arrowstyle='->', color=col,
                                    lw=1.4, linestyle=ls))
        mid_x = (from_x + to_x)/2
        offset = 0.1
        ax.text(mid_x, y+offset, label, ha='center', va='bottom',
                fontsize=7.2, color=col,
                style='italic' if is_ret else 'normal')

    save(fig, "03_Sequence_Diagram.png")


# ─────────────────────────────────────────────
# 4. ACTIVITY / SWIMLANE DIAGRAM
# ─────────────────────────────────────────────
def make_activity():
    fig, ax = plt.subplots(figsize=(16, 13))
    fig.patch.set_facecolor(WHITE)
    ax.set_xlim(0, 16); ax.set_ylim(0, 13)
    ax.axis('off')

    ax.text(8, 12.7, "ACTIVITY DIAGRAM (SWIMLANE)", fontsize=16, fontweight='bold',
            color=PRIMARY, ha='center')
    ax.text(8, 12.35, "Portal Interaction Flow — ISE Department Portal",
            fontsize=9, color=GRAY, ha='center')

    # Swimlane columns
    lanes = [
        (0.1,  4.0,  "Guest",   "#F0F9FF"),
        (4.1,  8.0,  "Student", "#F0FDF4"),
        (8.1, 12.0,  "Faculty", "#FFF7ED"),
        (12.1,15.9,  "System",  "#F5F3FF"),
    ]
    lane_colors = {l[2]: l[3] for l in lanes}

    for lx1, lx2, lname, lbg in lanes:
        bg = FancyBboxPatch((lx1, 0.1), lx2-lx1, 11.9,
                             boxstyle="square,pad=0", facecolor=lbg,
                             edgecolor=PRIMARY, linewidth=1.5, zorder=1)
        ax.add_patch(bg)
        hdr = FancyBboxPatch((lx1, 11.6), lx2-lx1, 0.65,
                              boxstyle="square,pad=0", facecolor=PRIMARY,
                              edgecolor=PRIMARY, linewidth=0, zorder=2)
        ax.add_patch(hdr)
        ax.text((lx1+lx2)/2, 11.9, lname, ha='center', va='center',
                fontsize=10, color=WHITE, fontweight='bold', zorder=3)

    def act(ax, x, y, text, w=1.8, h=0.45, bg=LIGHT_BG, border=PRIMARY):
        b = FancyBboxPatch((x-w/2, y-h/2), w, h,
                            boxstyle="round,pad=0.07", facecolor=bg,
                            edgecolor=border, linewidth=1.4, zorder=4)
        ax.add_patch(b)
        ax.text(x, y, text, ha='center', va='center', fontsize=7.5,
                color=PRIMARY, fontweight='normal', zorder=5, multialignment='center')

    def diamond(ax, x, y, label, w=1.4, h=0.55):
        pts = np.array([[x, y+h/2], [x+w/2, y], [x, y-h/2], [x-w/2, y]])
        d = plt.Polygon(pts, facecolor="#FEF3C7", edgecolor=ORANGE, lw=1.5, zorder=4)
        ax.add_patch(d)
        ax.text(x, y, label, ha='center', va='center', fontsize=7,
                color=ORANGE, fontweight='bold', zorder=5, multialignment='center')

    def start_node(ax, x, y):
        c = plt.Circle((x, y), 0.18, color=PRIMARY, zorder=5)
        ax.add_patch(c)

    def end_node(ax, x, y):
        c1 = plt.Circle((x, y), 0.22, color=WHITE, ec=PRIMARY, lw=2, zorder=5)
        c2 = plt.Circle((x, y), 0.13, color=PRIMARY, zorder=6)
        ax.add_patch(c1); ax.add_patch(c2)

    def fl(ax, x1, y1, x2, y2, label=''):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle='->', color=PRIMARY, lw=1.3))
        if label:
            ax.text((x1+x2)/2+0.15, (y1+y2)/2, label, fontsize=6.5,
                    color=GRAY, style='italic')

    # ── GUEST LANE (x centre ~2.05) ──
    gx = 2.05
    start_node(ax, gx, 11.0)
    act(ax, gx, 10.3, "Visit Portal")
    act(ax, gx, 9.5,  "Browse\nPublic Info")
    act(ax, gx, 8.7,  "View Faculty\n& Notices")
    diamond(ax, gx, 7.85, "Want to\nLogin?")
    act(ax, gx, 6.9,  "Exit / Continue\nBrowsing")
    end_node(ax, gx, 6.1)

    fl(ax, gx, 11.0, gx, 10.55)
    fl(ax, gx, 10.05, gx, 9.73)
    fl(ax, gx, 9.27, gx, 8.95)
    fl(ax, gx, 8.45, gx, 8.12)
    fl(ax, gx, 7.57, gx, 7.12)
    fl(ax, gx, 6.67, gx, 6.28)
    ax.text(gx+0.35, 7.57, 'No', fontsize=7, color=ORANGE, fontweight='bold')

    # Arrow "Yes" → Student lane
    ax.annotate('', xy=(6.05, 7.85), xytext=(gx+0.7, 7.85),
                arrowprops=dict(arrowstyle='->', color=GREEN, lw=1.3))
    ax.text(4.0, 7.95, 'Yes →', fontsize=7, color=GREEN, fontweight='bold')

    # ── STUDENT LANE (x centre ~6.05) ──
    sx = 6.05
    act(ax, sx, 7.3,  "Student Login")
    act(ax, sx, 6.5,  "View Dashboard")
    diamond(ax, sx, 5.7, "Choose\nAction?")
    act(ax, sx, 4.7, "View\nAttendance %")
    act(ax, 4.5, 4.7, "View\nCIE Marks")
    act(ax, 7.6, 4.7, "Download\nCircular")
    end_node(ax, sx, 3.6)

    fl(ax, sx, 7.85, sx, 7.52)
    fl(ax, sx, 7.08, sx, 6.73)
    fl(ax, sx, 6.27, sx, 5.97)
    fl(ax, sx, 5.42, sx, 4.92)
    fl(ax, 4.5, 5.42, 4.5, 4.92)
    fl(ax, 7.6, 5.42, 7.6, 4.92)
    fl(ax, sx, 4.47, sx, 3.82)

    # ── FACULTY LANE (x centre ~10.05) ──
    fx = 10.05
    act(ax, fx, 7.3,  "Faculty Login")
    act(ax, fx, 6.5,  "Faculty Dashboard")
    diamond(ax, fx, 5.7, "Choose\nTask?")
    act(ax, 8.8, 4.65, "Enter\nCIE Marks")
    act(ax, fx, 4.65,  "Mark\nAttendance")
    act(ax, 11.3, 4.65, "Upload\nCircular")
    # submit flows to system
    fl(ax, fx, 5.42, fx, 4.88)
    fl(ax, 8.8, 5.42, 8.8, 4.88)
    fl(ax, 11.3, 5.42, 11.3, 4.88)
    fl(ax, fx, 7.85, fx, 7.52)
    fl(ax, fx, 7.08, fx, 6.73)
    fl(ax, fx, 6.27, fx, 5.97)

    # Submit to system
    ax.annotate('', xy=(13.9, 4.65), xytext=(11.3+0.9, 4.65),
                arrowprops=dict(arrowstyle='->', color=PURPLE, lw=1.3))

    # ── SYSTEM LANE (x centre ~14.0) ──
    sysx = 14.0
    act(ax, sysx, 7.3,  "Validate\nCredentials", bg="#EDE9FE", border=PURPLE)
    act(ax, sysx, 6.5,  "Generate\nJWT Token",   bg="#EDE9FE", border=PURPLE)
    act(ax, sysx, 5.7,  "Return Token\n& Role",  bg="#EDE9FE", border=PURPLE)
    act(ax, sysx, 4.65, "Save to\nDatabase",      bg="#EDE9FE", border=PURPLE)
    act(ax, sysx, 3.7,  "Send\nNotification",     bg="#EDE9FE", border=PURPLE)
    end_node(ax, sysx, 2.9)

    fl(ax, sysx, 7.08, sysx, 6.73)
    fl(ax, sysx, 6.27, sysx, 5.93)
    fl(ax, sysx, 5.47, sysx, 4.88)
    fl(ax, sysx, 4.42, sysx, 3.93)
    fl(ax, sysx, 3.47, sysx, 3.07)

    # Login → system
    ax.annotate('', xy=(13.1, 7.3), xytext=(11.3+0.9+0.0, 7.3),
                arrowprops=dict(arrowstyle='->', color=GRAY, lw=1.2, linestyle='--'))

    save(fig, "04_Activity_Swimlane_Diagram.png")


# ─────────────────────────────────────────────
# 5. STATE MACHINE — Authentication
# ─────────────────────────────────────────────
def make_state_auth():
    fig, ax = plt.subplots(figsize=(12, 8))
    fig.patch.set_facecolor(WHITE)
    ax.set_xlim(0, 12); ax.set_ylim(0, 8)
    ax.axis('off')

    ax.text(6, 7.7, "STATE MACHINE DIAGRAM — User Authentication",
            fontsize=14, fontweight='bold', color=PRIMARY, ha='center')
    ax.text(6, 7.35, "ISE Department Portal — SDMCET Dharwad",
            fontsize=9, color=GRAY, ha='center')

    def state(ax, x, y, label, w=2.4, h=0.65, bg=LIGHT_BG, border=PRIMARY):
        b = FancyBboxPatch((x-w/2, y-h/2), w, h,
                            boxstyle="round,pad=0.12", facecolor=bg,
                            edgecolor=border, linewidth=2, zorder=3)
        ax.add_patch(b)
        ax.text(x, y, label, ha='center', va='center',
                fontsize=9, color=PRIMARY, fontweight='bold', zorder=4)

    def init(ax, x, y):
        c = plt.Circle((x, y), 0.2, color=PRIMARY, zorder=5)
        ax.add_patch(c)

    def final(ax, x, y):
        c1 = plt.Circle((x, y), 0.24, color=WHITE, ec=PRIMARY, lw=2, zorder=5)
        c2 = plt.Circle((x, y), 0.14, color=PRIMARY, zorder=6)
        ax.add_patch(c1); ax.add_patch(c2)

    def trans(ax, x1, y1, x2, y2, label, rad=0.0, color=PRIMARY):
        style = f'arc3,rad={rad}'
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle='->', color=color, lw=1.5,
                                    connectionstyle=style))
        mx = (x1+x2)/2; my = (y1+y2)/2
        offset_x = 0.15 * (-1 if x2 < x1 else 1)
        ax.text(mx+offset_x, my+0.12, label, ha='center', fontsize=7.5,
                color=color, style='italic',
                bbox=dict(facecolor='white', alpha=0.7, edgecolor='none', pad=1))

    init(ax, 6, 6.8)
    state(ax, 6,    6.1, "Unauthenticated", bg="#FEF2F2", border=RED)
    state(ax, 6,    4.8, "Authenticating",  bg="#FFF7ED", border=ORANGE)
    state(ax, 3.0,  3.2, "Login Failed",    bg="#FEF2F2", border=RED)
    state(ax, 6,    3.2, "Authenticated",   bg="#F0FDF4", border=GREEN)
    state(ax, 9.0,  3.2, "Active Session",  bg="#EFF6FF", border=ACCENT)
    state(ax, 9.0,  1.5, "Session Expired", bg="#FFF7ED", border=ORANGE)
    final(ax, 6,    0.6)

    ax.annotate('', xy=(6, 6.45), xytext=(6, 6.6),
                arrowprops=dict(arrowstyle='->', color=PRIMARY, lw=1.5))

    trans(ax, 6, 5.77, 6, 5.12,  "submit credentials")
    trans(ax, 6, 4.47, 6, 3.52,  "valid credentials",  color=GREEN)
    trans(ax, 5.3, 4.6, 3.0, 3.52, "invalid (3 attempts)", rad=-0.2, color=RED)
    trans(ax, 3.0, 2.87, 6, 5.1,  "retry login", rad=-0.3, color=ORANGE)
    trans(ax, 6.0, 2.87, 6, 2.87, "", color=GRAY)
    trans(ax, 6, 2.87,  9.0, 3.2,   "access granted",  color=GREEN)
    trans(ax, 9.0, 2.87, 9.0, 1.83, "idle > 30 min",   color=ORANGE)
    trans(ax, 9.0-1.2, 3.2, 6, 3.2+0.0, "logout",      color=RED)
    trans(ax, 9.0, 1.17, 6, 4.47,  "re-login",        rad=0.3, color=ACCENT)
    ax.annotate('', xy=(6, 0.84), xytext=(6, 2.87),
                arrowprops=dict(arrowstyle='->', color=GRAY, lw=1.2, linestyle='--'))
    ax.text(6.2, 1.7, 'session end', fontsize=7, color=GRAY, style='italic')

    save(fig, "05_State_Auth_Diagram.png")


# ─────────────────────────────────────────────
# 6. STATE MACHINE — CIE Marks
# ─────────────────────────────────────────────
def make_state_cie():
    fig, ax = plt.subplots(figsize=(13, 7))
    fig.patch.set_facecolor(WHITE)
    ax.set_xlim(0, 13); ax.set_ylim(0, 7)
    ax.axis('off')

    ax.text(6.5, 6.7, "STATE MACHINE DIAGRAM — CIE Marks Lifecycle",
            fontsize=14, fontweight='bold', color=PRIMARY, ha='center')
    ax.text(6.5, 6.35, "ISE Department Portal — SDMCET Dharwad",
            fontsize=9, color=GRAY, ha='center')

    def state(ax, x, y, label, w=2.3, h=0.62, bg=LIGHT_BG, border=PRIMARY):
        b = FancyBboxPatch((x-w/2, y-h/2), w, h,
                            boxstyle="round,pad=0.1", facecolor=bg,
                            edgecolor=border, linewidth=2, zorder=3)
        ax.add_patch(b)
        ax.text(x, y, label, ha='center', va='center',
                fontsize=9, color=PRIMARY, fontweight='bold', zorder=4)

    def trans(ax, x1, y1, x2, y2, label, rad=0.0, color=PRIMARY):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle='->', color=color, lw=1.5,
                                    connectionstyle=f'arc3,rad={rad}'))
        mx = (x1+x2)/2; my = (y1+y2)/2
        ax.text(mx, my+0.15, label, ha='center', fontsize=7.5, color=color,
                style='italic',
                bbox=dict(facecolor='white', alpha=0.7, edgecolor='none', pad=1))

    # Initial
    c = plt.Circle((1.3, 4.8), 0.18, color=PRIMARY, zorder=5)
    ax.add_patch(c)

    states_pos = {
        "Draft":           (2.8,  4.8),
        "Submitted":       (5.2,  4.8),
        "Under Review":    (7.8,  4.8),
        "Published":       (10.4, 4.8),
        "Locked /\nFinalized": (10.4, 2.8),
    }
    colors = {
        "Draft":           ("#FFF7ED", ORANGE),
        "Submitted":       ("#EFF6FF", ACCENT),
        "Under Review":    ("#FEF9C3", "#CA8A04"),
        "Published":       ("#F0FDF4", GREEN),
        "Locked /\nFinalized": ("#F5F3FF", PURPLE),
    }

    for lbl, (x, y) in states_pos.items():
        bg, bd = colors[lbl]
        state(ax, x, y, lbl, bg=bg, border=bd)

    # Final node
    c1 = plt.Circle((10.4, 1.2), 0.22, color=WHITE, ec=PRIMARY, lw=2, zorder=5)
    c2 = plt.Circle((10.4, 1.2), 0.13, color=PRIMARY, zorder=6)
    ax.add_patch(c1); ax.add_patch(c2)

    # Transitions
    ax.annotate('', xy=(2.8-1.15, 4.8), xytext=(1.5, 4.8),
                arrowprops=dict(arrowstyle='->', color=PRIMARY, lw=1.5))

    trans(ax, 2.8+1.15, 4.8, 5.2-1.15, 4.8, "Faculty submits")
    trans(ax, 5.2+1.15, 4.8, 7.8-1.15, 4.8, "HOD reviews")
    trans(ax, 7.8+1.15, 4.8, 10.4-1.15, 4.8, "Approved ✓",  color=GREEN)
    trans(ax, 7.8,  4.47, 5.2, 4.47, "Rejected — return", rad=0.3, color=RED)
    trans(ax, 5.2,  4.47, 2.8, 4.47, "Revise & resubmit", rad=0.3, color=ORANGE)
    trans(ax, 10.4, 4.47, 10.4, 3.12, "Admin locks", color=PURPLE)
    ax.annotate('', xy=(10.4, 1.42), xytext=(10.4, 2.58),
                arrowprops=dict(arrowstyle='->', color=GRAY, lw=1.2))

    save(fig, "06_State_CIE_Diagram.png")


# ─────────────────────────────────────────────
# 7. STATE MACHINE — Circular Approval
# ─────────────────────────────────────────────
def make_state_circular():
    fig, ax = plt.subplots(figsize=(14, 6))
    fig.patch.set_facecolor(WHITE)
    ax.set_xlim(0, 14); ax.set_ylim(0, 6)
    ax.axis('off')

    ax.text(7, 5.7, "STATE MACHINE DIAGRAM — Circular Lifecycle",
            fontsize=14, fontweight='bold', color=PRIMARY, ha='center')
    ax.text(7, 5.35, "ISE Department Portal — SDMCET Dharwad",
            fontsize=9, color=GRAY, ha='center')

    def state(ax, x, y, label, w=2.2, h=0.62, bg=LIGHT_BG, border=PRIMARY):
        b = FancyBboxPatch((x-w/2, y-h/2), w, h,
                            boxstyle="round,pad=0.1", facecolor=bg,
                            edgecolor=border, linewidth=2, zorder=3)
        ax.add_patch(b)
        ax.text(x, y, label, ha='center', va='center',
                fontsize=9, color=PRIMARY, fontweight='bold', zorder=4)

    def trans(ax, x1, y1, x2, y2, label, rad=0.0, color=PRIMARY):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle='->', color=color, lw=1.5,
                                    connectionstyle=f'arc3,rad={rad}'))
        mx = (x1+x2)/2; my = (y1+y2)/2
        ax.text(mx, my+0.18, label, ha='center', fontsize=7.5, color=color,
                style='italic',
                bbox=dict(facecolor='white', alpha=0.7, edgecolor='none', pad=1))

    c = plt.Circle((1.0, 3.0), 0.18, color=PRIMARY, zorder=5)
    ax.add_patch(c)

    st = {
        "Created":          (2.5,  3.0),
        "Pending\nApproval":(5.0,  3.0),
        "Approved":         (7.6,  3.0),
        "Published":        (10.2, 3.0),
        "Archived":         (12.7, 3.0),
        "Rejected":         (5.0,  1.4),
    }
    cols = {
        "Created":          ("#FFF7ED", ORANGE),
        "Pending\nApproval":("#EFF6FF", ACCENT),
        "Approved":         ("#F0FDF4", GREEN),
        "Published":        ("#DBEAFE", PRIMARY),
        "Archived":         ("#F1F5F9", GRAY),
        "Rejected":         ("#FEF2F2", RED),
    }
    for lbl, (x, y) in st.items():
        bg, bd = cols[lbl]
        state(ax, x, y, lbl, bg=bg, border=bd)

    # Final
    c1 = plt.Circle((12.7, 1.4), 0.22, color=WHITE, ec=PRIMARY, lw=2, zorder=5)
    c2 = plt.Circle((12.7, 1.4), 0.13, color=PRIMARY, zorder=6)
    ax.add_patch(c1); ax.add_patch(c2)

    ax.annotate('', xy=(2.5-1.1, 3.0), xytext=(1.18, 3.0),
                arrowprops=dict(arrowstyle='->', color=PRIMARY, lw=1.5))
    trans(ax, 2.5+1.1, 3.0, 5.0-1.1, 3.0, "Faculty uploads")
    trans(ax, 5.0+1.1, 3.0, 7.6-1.1, 3.0, "HOD approves ✓",    color=GREEN)
    trans(ax, 7.6+1.1, 3.0, 10.2-1.1, 3.0,"Mark as Published",  color=ACCENT)
    trans(ax, 10.2+1.1, 3.0, 12.7-1.1, 3.0,"Archive",           color=GRAY)
    trans(ax, 5.0, 2.69, 5.0, 1.71, "HOD rejects", color=RED)
    trans(ax, 5.0-1.1, 1.4, 2.5, 2.7, "Revise & resubmit", rad=-0.3, color=ORANGE)
    ax.annotate('', xy=(12.7, 1.62), xytext=(12.7, 2.69),
                arrowprops=dict(arrowstyle='->', color=GRAY, lw=1.2))

    save(fig, "07_State_Circular_Diagram.png")


# ─────────────────────────────────────────────
# 8. DEPLOYMENT DIAGRAM
# ─────────────────────────────────────────────
def make_deployment():
    fig, ax = plt.subplots(figsize=(14, 9))
    fig.patch.set_facecolor(WHITE)
    ax.set_xlim(0, 14); ax.set_ylim(0, 9)
    ax.axis('off')

    ax.text(7, 8.7, "DEPLOYMENT DIAGRAM", fontsize=16, fontweight='bold',
            color=PRIMARY, ha='center')
    ax.text(7, 8.35, "System Infrastructure — ISE Department Portal",
            fontsize=9, color=GRAY, ha='center')

    def node_3d(ax, x, y, w, h, label, sublabel='', bg=LIGHT_BG, border=PRIMARY):
        depth = 0.28
        # top face
        top_pts = np.array([[x, y+h+depth],[x+w, y+h+depth],
                             [x+w+depth, y+h],[x+depth, y+h]])
        top = plt.Polygon(top_pts, facecolor=bg, edgecolor=border, lw=1.5, zorder=3)
        ax.add_patch(top)
        # right face
        right_pts = np.array([[x+w, y],[x+w+depth, y+depth-0.0],
                               [x+w+depth, y+h],[x+w, y+h]])
        right = plt.Polygon(right_pts, facecolor="#D1D5DB", edgecolor=border, lw=1.5, zorder=3)
        ax.add_patch(right)
        # front face
        front = FancyBboxPatch((x, y), w, h, boxstyle="square,pad=0",
                               facecolor=bg, edgecolor=border, lw=1.5, zorder=4)
        ax.add_patch(front)
        # Label
        ax.text(x + w/2, y + h - 0.22, f"«node»", ha='center', va='top',
                fontsize=7, color=border, style='italic', zorder=5)
        ax.text(x + w/2, y + h/2 + 0.05, label, ha='center', va='center',
                fontsize=9, color=PRIMARY, fontweight='bold', zorder=5)
        if sublabel:
            ax.text(x + w/2, y + 0.22, sublabel, ha='center', va='bottom',
                    fontsize=7, color=GRAY, zorder=5)

    def artifact(ax, x, y, w, h, label, bg="#DBEAFE"):
        dog = 0.18
        pts = [(x, y+h), (x+w-dog, y+h), (x+w, y+h-dog), (x+w, y), (x, y)]
        poly = plt.Polygon(pts, facecolor=bg, edgecolor=ACCENT, lw=1.3, zorder=6)
        ax.add_patch(poly)
        ax.plot([x+w-dog, x+w-dog, x+w], [y+h, y+h-dog, y+h-dog],
                color=ACCENT, lw=1, zorder=7)
        ax.text(x+w/2, y+h/2, label, ha='center', va='center',
                fontsize=7.5, color=PRIMARY, zorder=7)

    def comm(ax, x1, y1, x2, y2, label):
        ax.plot([x1, x2], [y1, y2], color=PRIMARY, lw=2, zorder=2)
        mx, my = (x1+x2)/2, (y1+y2)/2
        ax.text(mx, my+0.15, label, ha='center', fontsize=7.5, color=PRIMARY,
                style='italic',
                bbox=dict(facecolor='white', edgecolor=ACCENT, pad=2, alpha=0.85))

    # Client Node
    node_3d(ax, 0.5, 5.5, 3.5, 2.5, "Client Machine",
            "User's Browser", bg="#EFF6FF", border=ACCENT)
    artifact(ax, 0.8, 6.0, 2.9, 0.5, "React App (Vite)")
    artifact(ax, 0.8, 5.6, 2.9, 0.4, "Chrome / Firefox")

    # App Server Node
    node_3d(ax, 5.0, 5.5, 4.0, 2.5, "Application Server",
            "Ubuntu 22.04 / Windows", bg="#F0FDF4", border=GREEN)
    artifact(ax, 5.3, 6.6, 3.4, 0.5, "Spring Boot 3.3 (JAR)")
    artifact(ax, 5.3, 6.1, 3.4, 0.4, "Java 17 (JVM)")
    artifact(ax, 5.3, 5.6, 3.4, 0.4, "port: 8080")

    # DB Server Node
    node_3d(ax, 10.0, 5.5, 3.5, 2.5, "Database Server",
            "MySQL 8.0", bg="#FFF7ED", border=ORANGE)
    artifact(ax, 10.3, 6.6, 2.9, 0.5, "MySQL 8.0")
    artifact(ax, 10.3, 6.1, 2.9, 0.4, "ise_portal DB")
    artifact(ax, 10.3, 5.6, 2.9, 0.4, "port: 3306")

    # File Storage (optional)
    node_3d(ax, 5.0, 1.5, 4.0, 2.0, "File Storage",
            "Local / Cloud Storage", bg="#F5F3FF", border=PURPLE)
    artifact(ax, 5.3, 2.3, 3.4, 0.5, "Uploaded Files / Docs")
    artifact(ax, 5.3, 1.8, 3.4, 0.4, "Static Assets")

    # Communication paths
    comm(ax, 4.0, 6.75, 5.0, 6.75, "HTTPS / REST API\n(port 443 / 8080)")
    comm(ax, 9.0, 6.75, 10.0, 6.75, "JDBC\n(port 3306)")
    comm(ax, 7.0, 5.5, 7.0, 3.5, "File I/O")

    save(fig, "08_Deployment_Diagram.png")


# ─────────────────────────────────────────────
# 9. COMPONENT DIAGRAM
# ─────────────────────────────────────────────
def make_component():
    fig, ax = plt.subplots(figsize=(15, 10))
    fig.patch.set_facecolor(WHITE)
    ax.set_xlim(0, 15); ax.set_ylim(0, 10)
    ax.axis('off')

    ax.text(7.5, 9.7, "COMPONENT DIAGRAM", fontsize=16, fontweight='bold',
            color=PRIMARY, ha='center')
    ax.text(7.5, 9.35, "System Architecture — ISE Department Portal",
            fontsize=9, color=GRAY, ha='center')

    def layer_bg(ax, x, y, w, h, label, bg, border):
        b = FancyBboxPatch((x, y), w, h,
                            boxstyle="round,pad=0.12", facecolor=bg,
                            edgecolor=border, linewidth=2, zorder=1)
        ax.add_patch(b)
        ax.text(x+0.2, y+h-0.28, label, ha='left', va='top',
                fontsize=9, color=border, fontweight='bold', zorder=2,
                style='italic')

    def comp(ax, x, y, label, w=2.6, h=0.6, bg=WHITE, border=PRIMARY):
        b = FancyBboxPatch((x-w/2, y-h/2), w, h,
                            boxstyle="round,pad=0.08", facecolor=bg,
                            edgecolor=border, linewidth=1.8, zorder=4)
        ax.add_patch(b)
        # component icon (two small rectangles on left)
        iw, ih = 0.22, 0.12
        ix = x - w/2 + 0.12
        ax.add_patch(FancyBboxPatch((ix-iw/2, y+0.08), iw, ih,
                     boxstyle="square,pad=0", facecolor=border, zorder=5))
        ax.add_patch(FancyBboxPatch((ix-iw/2, y-0.08-ih), iw, ih,
                     boxstyle="square,pad=0", facecolor=border, zorder=5))
        ax.text(x+0.1, y, label, ha='center', va='center',
                fontsize=8, color=PRIMARY, fontweight='normal', zorder=5)

    def dep(ax, x1, y1, x2, y2, label=''):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle='->', color=GRAY,
                                    lw=1.4, linestyle='--'))
        if label:
            mx, my = (x1+x2)/2, (y1+y2)/2
            ax.text(mx+0.1, my+0.12, label, fontsize=7, color=GRAY, style='italic')

    # Frontend Layer
    layer_bg(ax, 0.3, 5.8, 4.4, 3.4, "«layer»  Frontend (React.js)", "#EFF6FF", ACCENT)
    comp(ax, 2.5, 8.7, "Navbar Component",   bg="#DBEAFE", border=ACCENT)
    comp(ax, 2.5, 8.0, "Auth Module (Login)",bg="#DBEAFE", border=ACCENT)
    comp(ax, 2.5, 7.3, "Dashboard Module",   bg="#DBEAFE", border=ACCENT)
    comp(ax, 2.5, 6.6, "CIE / Attendance UI",bg="#DBEAFE", border=ACCENT)
    comp(ax, 2.5, 5.95,"HTTP Client (Axios)", bg="#DBEAFE", border=ACCENT)

    # Backend Layer
    layer_bg(ax, 5.3, 2.5, 5.0, 6.7, "«layer»  Backend (Spring Boot)", "#F0FDF4", GREEN)
    comp(ax, 7.8, 8.7, "AuthController",       bg="#DCFCE7", border=GREEN)
    comp(ax, 7.8, 8.0, "CIEController",        bg="#DCFCE7", border=GREEN)
    comp(ax, 7.8, 7.3, "AttendanceController", bg="#DCFCE7", border=GREEN)
    comp(ax, 7.8, 6.6, "FacultyController",    bg="#DCFCE7", border=GREEN)
    comp(ax, 7.8, 5.9, "JWT Security Filter",  bg="#BBF7D0", border=GREEN)
    comp(ax, 7.8, 5.2, "Service Layer",        bg="#DCFCE7", border=GREEN)
    comp(ax, 7.8, 4.5, "JPA Repositories",     bg="#DCFCE7", border=GREEN)
    comp(ax, 7.8, 3.0, "Security Config",      bg="#BBF7D0", border=GREEN)

    # DB Layer
    layer_bg(ax, 10.8, 2.5, 3.9, 6.7, "«layer»  Database (MySQL)", "#FFF7ED", ORANGE)
    comp(ax, 12.75, 8.7, "users",       bg="#FFEDD5", border=ORANGE)
    comp(ax, 12.75, 8.0, "faculty",     bg="#FFEDD5", border=ORANGE)
    comp(ax, 12.75, 7.3, "students",    bg="#FFEDD5", border=ORANGE)
    comp(ax, 12.75, 6.6, "courses",     bg="#FFEDD5", border=ORANGE)
    comp(ax, 12.75, 5.9, "attendance",  bg="#FFEDD5", border=ORANGE)
    comp(ax, 12.75, 5.2, "cie_marks",   bg="#FFEDD5", border=ORANGE)
    comp(ax, 12.75, 4.5, "circulars",   bg="#FFEDD5", border=ORANGE)
    comp(ax, 12.75, 3.8, "notices",     bg="#FFEDD5", border=ORANGE)

    # Dependencies
    dep(ax, 4.7, 7.0, 5.3, 7.0, "«use» REST/HTTPS")
    dep(ax, 10.3, 6.5, 10.8, 6.5, "«use» JDBC")

    save(fig, "09_Component_Diagram.png")


# ─────────────────────────────────────────────
# RUN ALL
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("\nGenerating all UML diagrams for ISE Department Portal...\n")
    make_usecase()
    make_class()
    make_sequence()
    make_activity()
    make_state_auth()
    make_state_cie()
    make_state_circular()
    make_deployment()
    make_component()
    print(f"\nAll diagrams saved successfully to:\n   {OUT}\n")
