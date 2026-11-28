import matplotlib.pyplot as plt
import matplotlib.patches as patches

def generate_diagrams():
    # 1. System Architecture Diagram
    fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
    ax.axis('off')
    
    # Title
    ax.text(5, 5.7, 'Three-Tier System Architecture (Client-Server-Database)', 
            fontsize=14, weight='bold', ha='center', fontfamily='serif', color='#1A365D')

    # Presentation Tier
    p_box = patches.FancyBboxPatch((0.5, 3.8), 9.0, 1.5, boxstyle="round,pad=0.1", 
                                   edgecolor="#2B6CB0", facecolor="#EBF8FF", linewidth=1.5)
    ax.add_patch(p_box)
    ax.text(0.8, 5.0, "Presentation Layer (Frontend - React.js)", fontsize=11, weight='bold', color="#2B6CB0")
    
    # Frontend subcomponents
    f1 = patches.FancyBboxPatch((0.8, 4.0), 3.9, 0.8, boxstyle="round,pad=0.08", edgecolor="#3182CE", facecolor="#FFFFFF")
    ax.add_patch(f1)
    ax.text(2.75, 4.5, "Public Portal\n(Vision, Mission, PEOs/POs, Placements, Events)", fontsize=8.5, ha='center', va='center')
    
    f2 = patches.FancyBboxPatch((5.3, 4.0), 3.9, 0.8, boxstyle="round,pad=0.08", edgecolor="#3182CE", facecolor="#FFFFFF")
    ax.add_patch(f2)
    ax.text(7.25, 4.5, "Academic Portal (RBAC Auth)\n(Faculty Management & Student View)", fontsize=8.5, ha='center', va='center')

    # Arrow Down / Up
    ax.annotate('', xy=(5, 3.3), xytext=(5, 3.8),
                arrowprops=dict(arrowstyle='<|-|>', color='#2D3748', lw=2))
    ax.text(5.2, 3.55, 'RESTful APIs (JSON / HTTPS) + JWT Auth', fontsize=8.5, color='#4A5568', weight='bold')

    # Business Logic Tier
    b_box = patches.FancyBboxPatch((0.5, 1.8), 9.0, 1.4, boxstyle="round,pad=0.1", 
                                   edgecolor="#2F855A", facecolor="#F0FFF4", linewidth=1.5)
    ax.add_patch(b_box)
    ax.text(0.8, 2.9, "Business Logic Layer (Backend - Java Spring Boot)", fontsize=11, weight='bold', color="#2F855A")

    # Backend subcomponents
    b1 = patches.FancyBboxPatch((0.8, 2.0), 2.5, 0.7, boxstyle="round,pad=0.05", edgecolor="#38A169", facecolor="#FFFFFF")
    ax.add_patch(b1)
    ax.text(2.05, 2.35, "REST Controllers\n& Spring Security", fontsize=8, ha='center', va='center')

    b2 = patches.FancyBboxPatch((3.7, 2.0), 2.6, 0.7, boxstyle="round,pad=0.05", edgecolor="#38A169", facecolor="#FFFFFF")
    ax.add_patch(b2)
    ax.text(5.0, 2.35, "Service Modules\n(Attendance, Marks, Notes)", fontsize=8, ha='center', va='center')

    b3 = patches.FancyBboxPatch((6.7, 2.0), 2.5, 0.7, boxstyle="round,pad=0.05", edgecolor="#38A169", facecolor="#FFFFFF")
    ax.add_patch(b3)
    ax.text(7.95, 2.35, "Spring Data JPA\n& Hibernate ORM", fontsize=8, ha='center', va='center')

    # Arrow Down / Up
    ax.annotate('', xy=(5, 1.3), xytext=(5, 1.8),
                arrowprops=dict(arrowstyle='<|-|>', color='#2D3748', lw=2))
    ax.text(5.2, 1.55, 'JDBC / SQL Dialect Queries', fontsize=8.5, color='#4A5568', weight='bold')

    # Database Tier
    d_box = patches.FancyBboxPatch((0.5, 0.2), 9.0, 1.0, boxstyle="round,pad=0.1", 
                                   edgecolor="#C05621", facecolor="#FFFAF0", linewidth=1.5)
    ax.add_patch(d_box)
    ax.text(0.8, 0.95, "Database Layer (Relational Storage - MySQL / PostgreSQL)", fontsize=11, weight='bold', color="#C05621")

    # DB subcomponents
    d1 = patches.FancyBboxPatch((0.8, 0.35), 4.0, 0.55, boxstyle="round,pad=0.05", edgecolor="#DD6B20", facecolor="#FFFFFF")
    ax.add_patch(d1)
    ax.text(2.8, 0.62, "Institutional Tables (Faculty, Events, Syllabus)", fontsize=8, ha='center', va='center')

    d2 = patches.FancyBboxPatch((5.2, 0.35), 4.0, 0.55, boxstyle="round,pad=0.05", edgecolor="#DD6B20", facecolor="#FFFFFF")
    ax.add_patch(d2)
    ax.text(7.2, 0.62, "Academic Tables (Attendance, Marks, Materials)", fontsize=8, ha='center', va='center')

    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    plt.tight_layout()
    plt.savefig('architecture_diagram.png', dpi=300)
    plt.close()

    # 2. Work Breakdown / Module Flow Diagram
    fig, ax = plt.subplots(figsize=(10, 5), dpi=300)
    ax.axis('off')
    ax.text(5, 4.7, 'ISE Department Portal Functional Flow & Role Interaction', 
            fontsize=13, weight='bold', ha='center', fontfamily='serif', color='#1A365D')

    # Users
    u1 = patches.FancyBboxPatch((0.5, 3.2), 2.5, 1.0, boxstyle="round,pad=0.1", edgecolor="#4A5568", facecolor="#EDF2F7")
    ax.add_patch(u1)
    ax.text(1.75, 3.7, "Visitors / Students\n(Public Access)", fontsize=9, ha='center', va='center', weight='bold')

    u2 = patches.FancyBboxPatch((0.5, 1.7), 2.5, 1.0, boxstyle="round,pad=0.1", edgecolor="#2B6CB0", facecolor="#EBF8FF")
    ax.add_patch(u2)
    ax.text(1.75, 2.2, "Student Account\n(Auth: VIEW-ONLY)", fontsize=9, ha='center', va='center', weight='bold')

    u3 = patches.FancyBboxPatch((0.5, 0.2), 2.5, 1.0, boxstyle="round,pad=0.1", edgecolor="#9B2C2C", facecolor="#FFF5F5")
    ax.add_patch(u3)
    ax.text(1.75, 0.7, "Faculty / Admin\n(Auth: CRUD Update)", fontsize=9, ha='center', va='center', weight='bold')

    # Core Hub
    hub = patches.FancyBboxPatch((4.0, 1.2), 2.2, 2.5, boxstyle="round,pad=0.1", edgecolor="#2F855A", facecolor="#F0FFF4")
    ax.add_patch(hub)
    ax.text(5.1, 2.45, "Security &\nAccess Gateway\n(Spring Security\n+ JWT Filters)", fontsize=9, ha='center', va='center', weight='bold')

    # Actions/Destinations
    a1 = patches.FancyBboxPatch((7.0, 3.4), 2.6, 0.8, boxstyle="round,pad=0.08", edgecolor="#4A5568", facecolor="#FFFFFF")
    ax.add_patch(a1)
    ax.text(8.3, 3.8, "Public Info Hub\nVision, Syllabus, Events", fontsize=8, ha='center', va='center')

    a2 = patches.FancyBboxPatch((7.0, 2.2), 2.6, 0.8, boxstyle="round,pad=0.08", edgecolor="#2B6CB0", facecolor="#FFFFFF")
    ax.add_patch(a2)
    ax.text(8.3, 2.6, "Student Dashboard\nAttendance, Notes, Marks", fontsize=8, ha='center', va='center')

    a3 = patches.FancyBboxPatch((7.0, 1.0), 2.6, 0.8, boxstyle="round,pad=0.08", edgecolor="#9B2C2C", facecolor="#FFFFFF")
    ax.add_patch(a3)
    ax.text(8.3, 1.4, "Faculty Console\nMarking, Upload, Notices", fontsize=8, ha='center', va='center')

    # Connections
    ax.annotate('', xy=(4.0, 3.7), xytext=(3.0, 3.7), arrowprops=dict(arrowstyle='->', color='#4A5568', lw=1.5))
    ax.annotate('', xy=(7.0, 3.8), xytext=(6.2, 3.0), arrowprops=dict(arrowstyle='->', color='#4A5568', lw=1.5))

    ax.annotate('', xy=(4.0, 2.3), xytext=(3.0, 2.2), arrowprops=dict(arrowstyle='->', color='#2B6CB0', lw=1.5))
    ax.annotate('', xy=(7.0, 2.6), xytext=(6.2, 2.4), arrowprops=dict(arrowstyle='->', color='#2B6CB0', lw=1.5))

    ax.annotate('', xy=(4.0, 1.8), xytext=(3.0, 0.7), arrowprops=dict(arrowstyle='->', color='#9B2C2C', lw=1.5))
    ax.annotate('', xy=(7.0, 1.4), xytext=(6.2, 1.8), arrowprops=dict(arrowstyle='->', color='#9B2C2C', lw=1.5))

    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    plt.tight_layout()
    plt.savefig('flow_diagram.png', dpi=300)
    plt.close()
    print("Diagrams successfully generated.")

if __name__ == '__main__':
    generate_diagrams()
