import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn
import os

def set_cell_border(cell, sz='4', color='000000', val='single'):
    tcPr = cell._element.get_or_add_tcPr()
    tcBorders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(tcBorders)

def set_cell_background(cell, fill_hex='FFFFFF'):
    tcPr = cell._element.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_padding(cell, top=50, bottom=50, left=100, right=100):
    tcPr = cell._element.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def format_table(table, col_widths, font_size=9.5, header_bg='F2F2F2'):
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for r_idx, row in enumerate(table.rows):
        trPr = row._tr.get_or_add_trPr()
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        
        if r_idx == 0:
            trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
            for c_idx, cell in enumerate(row.cells):
                cell.width = Inches(col_widths[c_idx])
                set_cell_border(cell, sz='6', color='000000')
                set_cell_background(cell, header_bg)
                set_cell_padding(cell, top=60, bottom=60, left=90, right=90)
                for p in cell.paragraphs:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p.paragraph_format.space_before = Pt(0)
                    p.paragraph_format.space_after = Pt(0)
                    p.paragraph_format.line_spacing = 1.0
                    for r in p.runs:
                        r.font.name = 'Times New Roman'
                        r.font.size = Pt(10)
                        r.font.bold = True
                        r.font.color.rgb = RGBColor(0, 0, 0)
        else:
            for c_idx, cell in enumerate(row.cells):
                cell.width = Inches(col_widths[c_idx])
                set_cell_border(cell, sz='4', color='000000')
                set_cell_background(cell, 'FFFFFF')
                set_cell_padding(cell, top=45, bottom=45, left=90, right=90)
                for p in cell.paragraphs:
                    p.paragraph_format.space_before = Pt(0)
                    p.paragraph_format.space_after = Pt(0)
                    p.paragraph_format.line_spacing = 1.05
                    for r in p.runs:
                        r.font.name = 'Times New Roman'
                        r.font.size = Pt(font_size)
                        r.font.color.rgb = RGBColor(0, 0, 0)

def add_heading_14(doc, text, space_before=0, space_after=6):
    h = doc.add_paragraph()
    h.paragraph_format.space_before = Pt(space_before)
    h.paragraph_format.space_after = Pt(space_after)
    h.paragraph_format.keep_with_next = True
    r = h.add_run(text)
    r.font.name = 'Times New Roman'
    r.font.size = Pt(14)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0, 0, 0)
    return h

def add_body_12(doc, text, bold_prefix="", italic=False, space_after=6, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    p.alignment = align
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.font.name = 'Times New Roman'
        rb.font.size = Pt(12)
        rb.font.bold = True
        rb.font.color.rgb = RGBColor(0, 0, 0)
    r = p.add_run(text)
    r.font.name = 'Times New Roman'
    r.font.size = Pt(12)
    r.font.italic = italic
    r.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_bullet_12(doc, bold_prefix, text, space_after=4):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.font.name = 'Times New Roman'
        rb.font.size = Pt(11.5)
        rb.font.bold = True
        rb.font.color.rgb = RGBColor(0, 0, 0)
    r = p.add_run(text)
    r.font.name = 'Times New Roman'
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_page_number_to_footer(section):
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run("Page ")
    run.font.name = 'Times New Roman'
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(0, 0, 0)
    
    # Add page number XML
    fldSimple = parse_xml(r'<w:fldSimple %s w:instr="PAGE"/>' % nsdecls('w'))
    p._p.append(fldSimple)

def generate_strict_single_page_synopsis():
    doc = docx.Document()

    # Set page margins to standard 0.8 inches
    for s in doc.sections:
        s.top_margin = Inches(0.8)
        s.bottom_margin = Inches(0.8)
        s.left_margin = Inches(0.8)
        s.right_margin = Inches(0.8)
        add_page_number_to_footer(s)

    # -------------------------------------------------------------
    # PAGE 1: TITLE & TABLE OF CONTENTS (With Page Number Column)
    # -------------------------------------------------------------
    tp = doc.add_paragraph()
    tp.paragraph_format.space_before = Pt(0)
    tp.paragraph_format.space_after = Pt(2)
    tp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    tr = tp.add_run("ISE DEPARTMENT WEB PORTAL AND ACADEMIC MANAGEMENT SYSTEM")
    tr.font.name = 'Times New Roman'
    tr.font.size = Pt(16)
    tr.font.bold = True
    tr.font.color.rgb = RGBColor(0, 0, 0)

    sub_p = doc.add_paragraph()
    sub_p.paragraph_format.space_before = Pt(0)
    sub_p.paragraph_format.space_after = Pt(8)
    sub_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub_r = sub_p.add_run("Department of Information Science and Engineering | SDMCET Dharwad\nMinor Project Synopsis - 5th Semester B.E.")
    sub_r.font.name = 'Times New Roman'
    sub_r.font.size = Pt(11)
    sub_r.font.bold = True
    sub_r.font.color.rgb = RGBColor(0, 0, 0)

    add_heading_14(doc, "TABLE OF CONTENTS", space_before=0, space_after=6)
    
    # Table of contents with explicit Page Numbers
    toc_data = [
        ("1", "ABSTRACT", "Executive summary of the portal, dual-subsystem framework, and core tech stack", "2"),
        ("2", "INTRODUCTION", "Institutional background, SDMCET ISE reference, and dual operational model", "3"),
        ("3", "PROBLEM STATEMENT", "Existing communication barriers, manual tracking, and proposed digital solutions", "4"),
        ("4", "HARDWARE AND SOFTWARE REQUIREMENTS", "Detailed hardware specifications, React frontend, Spring Boot backend, and SQL database", "5"),
        ("5", "LITERATURE SURVEY", "Comparative analysis of academic management systems and identified practical gaps", "6"),
        ("6", "OBJECTIVE OF THE PROPOSED WORK", "Strategic institutional goals for public showcase and authenticated RBAC workflows", "7"),
        ("7", "PROPOSED METHODOLOGY", "System architecture, functional workflow, role permissions, and API matrix", "8 - 9"),
        ("8", "EXPECTED OUTCOME OF THE PROPOSED WORK", "Tangible deliverables, operational efficiencies, and academic benefits", "10"),
        ("9", "APPLICATION", "Institutional accreditation (NBA/NAAC), prospective engagement, and mentoring", "11"),
        ("10", "SUMMARY & REFERENCES", "Summary synthesis, coordinator/HOD signatures, and standard IEEE references", "12")
    ]
    
    toc_table = doc.add_table(rows=len(toc_data) + 1, cols=4)
    headers = ["Sl. No.", "Section Title", "Contents / Scope Description", "Page No."]
    for j, h in enumerate(headers):
        toc_table.rows[0].cells[j].paragraphs[0].text = h
        
    for i, (sl, st, sc, pg) in enumerate(toc_data):
        row = toc_table.rows[i+1]
        row.cells[0].paragraphs[0].text = sl
        row.cells[1].paragraphs[0].text = st
        row.cells[2].paragraphs[0].text = sc
        row.cells[3].paragraphs[0].text = pg
        row.cells[0].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        row.cells[3].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Total width: 0.6 + 2.3 + 3.1 + 0.9 = 6.9 inches (exact printable width)
    format_table(toc_table, [0.6, 2.3, 3.1, 0.9], font_size=9.0)

    # -------------------------------------------------------------
    # PAGE 2: ABSTRACT
    # -------------------------------------------------------------
    doc.add_page_break()
    add_heading_14(doc, "ABSTRACT", space_before=0, space_after=8)

    add_body_12(doc,
        "Modern higher educational institutions require unified, reliable, and high-performance web systems capable of serving both external stakeholders and internal academic users. The Department of Information Science and Engineering (ISE) at SDMCET requires a dedicated digital web portal that bridges the gap between public departmental outreach and day-to-day academic administration. This project delivers an enterprise-grade full-stack web application developed using React.js for the dynamic, responsive frontend, Java Spring Boot for the robust, secure RESTful API backend, and a relational SQL database (MySQL) for reliable, transactional data management."
    )
    add_body_12(doc,
        "The web portal is designed with a deliberate, cohesive dual-layer structure:",
        bold_prefix=""
    )
    add_bullet_12(doc, "1. Public Departmental Hub: ",
        "A responsive, publicly accessible portal showcasing the authentic profile of the ISE Department (referenced from sdmcet.ac.in). It highlights the Department Overview, Vision & Mission, Program Educational Objectives (PEOs) and Program Outcomes (POs), Faculty Profiles with research credentials, Academic Syllabus, Timetables, Placement Statistics, and Conducted Departmental Events."
    )
    add_bullet_12(doc, "2. Authenticated Academic Management Subsystem: ",
        "A secure, role-based workflow system protected by JSON Web Token (JWT) authentication. It features dedicated operational environments for two major personas: (a) Faculty, who possess update privileges to record attendance, enter internal marks, upload syllabus lecture notes, broadcast urgent notices, and review student feedback; and (b) Students, who have dedicated, tamper-proof read-only access to view their real-time attendance percentages, test marks, lecture materials, and departmental announcements."
    )
    add_body_12(doc,
        "By replacing uncoordinated communication media (such as physical notice boards, offline spreadsheets, and informal messaging groups), the proposed system establishes a single source of truth for the department. It minimizes administrative latency, eliminates grading and attendance computation errors, guarantees role-based data security, and presents an impressive digital presence for prospective students, visiting recruiters, and accreditation bodies."
    )

    # -------------------------------------------------------------
    # PAGE 3: INTRODUCTION
    # -------------------------------------------------------------
    doc.add_page_break()
    add_heading_14(doc, "INTRODUCTION", space_before=0, space_after=8)

    add_body_12(doc,
        "In contemporary technical education, an engineering department's website is the primary gateway for academic communication, public engagement, and institutional accreditation. The Department of Information Science and Engineering (ISE) at SDM College of Engineering & Technology (SDMCET), Dharwad, represents an active community of educators, researchers, and aspiring engineers. Providing prospective students, parents, visiting recruiters, and regulatory agencies with authentic and immediate access to departmental information is of vital importance."
    )
    add_body_12(doc,
        "However, in many existing setups, departmental web pages are either embedded as static, rarely updated sections within a larger institutional website, or remain decoupled from the actual day-to-day academic workflows of the department. Faculty frequently manage attendance on physical ledgers or offline spreadsheets, share lecture notes through informal chat channels, and post notices on physical notice boards. This lack of integration leads to delayed communication, loss of academic resources, and poor visibility for students regarding their continuous academic standing."
    )
    add_body_12(doc,
        "To overcome these limitations, this project implements a specialized, comprehensive ISE Department Website combining public engagement with role-based internal academic management. Built upon an enterprise architecture using React.js, Java Spring Boot, and SQL, the system is segmented into two unified pillars:",
        bold_prefix=""
    )
    add_bullet_12(doc, "Public Department Showcase: ",
        "Presents the department's institutional heritage, Vision and Mission statements, Program Outcomes (POs/PEOs), complete faculty directories, scheme and syllabus, class timetables, historical placement records, and technical symposiums/events."
    )
    add_bullet_12(doc, "Academic Governance System: ",
        "Provides authenticated, role-based access for Faculty and Students. Faculty members are granted streamlined interfaces to record attendance, post internal assessment marks, upload subject notes, broadcast circulars, and monitor student feedback. Students are equipped with personalized view-only dashboards to track their attendance records, marks performance, download materials, and read notices."
    )
    add_body_12(doc,
        "This integrated approach creates an all-in-one digital home for the ISE department, establishing high operational efficiency and ensuring accreditation readiness."
    )

    # -------------------------------------------------------------
    # PAGE 4: PROBLEM STATEMENT (Entire table and text on Page 4)
    # -------------------------------------------------------------
    doc.add_page_break()
    add_heading_14(doc, "PROBLEM STATEMENT", space_before=0, space_after=6)

    add_body_12(doc,
        "Academic departments in higher education face recurring operational challenges due to decentralized information delivery and fragmented record management. The key challenges and their corresponding digital solutions are outlined below:",
        space_after=6
    )

    ps_records = [
        ("Information Dissemination", "Prospective students and recruiters cannot easily locate up-to-date departmental details, faculty achievements, or syllabus matrices on bulky college sites.", "Dedicated, reactive public portal featuring Vision, Mission, PEOs/POs, faculty profiles, and placement records."),
        ("Attendance Record-keeping", "Manual attendance recording on paper registers is time-consuming, prone to calculation errors, and prevents timely notification of attendance shortages.", "Role-based faculty interface for instant attendance updates with automated percentage calculation and shortage alerts."),
        ("Internal Assessment Marks", "Assessment scores shared via printed sheets or offline registers cause delayed feedback and lack of accessible student performance tracking.", "Centralized internal assessment (CIE) marks entry by faculty with immediate, confidential student view access."),
        ("Study Resource Distribution", "Subject notes, lab manuals, and syllabus files shared across messaging apps get misplaced, deleted, or become expired over time.", "Organized digital course repository indexed by semester and subject code for seamless, long-term student downloads."),
        ("Announcements & Notices", "Important academic and placement notices posted on physical boards or chat groups are frequently missed by students.", "Centralized real-time notification board categorizing academic, placement, and event circulars.")
    ]
    
    ps_tbl = doc.add_table(rows=len(ps_records) + 1, cols=3)
    ps_head = ["Problem Domain", "Current Operational Inefficiency", "Proposed Digital Solution"]
    for j, h in enumerate(ps_head):
        ps_tbl.rows[0].cells[j].paragraphs[0].text = h
        
    for i, r_vals in enumerate(ps_records):
        row = ps_tbl.rows[i+1]
        row.cells[0].paragraphs[0].text = r_vals[0]
        row.cells[1].paragraphs[0].text = r_vals[1]
        row.cells[2].paragraphs[0].text = r_vals[2]
        
    format_table(ps_tbl, [1.8, 2.5, 2.6], font_size=9.0)

    p_end = doc.add_paragraph()
    p_end.paragraph_format.space_before = Pt(6)
    p_end.paragraph_format.space_after = Pt(0)
    p_end.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r_end = p_end.add_run("Addressing these challenges through an integrated web application eliminates administrative friction, secures student academic records, and modernizes institutional transparency.")
    r_end.font.name = 'Times New Roman'
    r_end.font.size = Pt(11)
    r_end.font.color.rgb = RGBColor(0, 0, 0)

    # -------------------------------------------------------------
    # PAGE 5: HARDWARE AND SOFTWARE REQUIREMENTS (Entire table on Page 5)
    # -------------------------------------------------------------
    doc.add_page_break()
    add_heading_14(doc, "HARDWARE AND SOFTWARE REQUIREMENTS", space_before=0, space_after=6)

    add_body_12(doc,
        "The system has been engineered using enterprise-grade specifications to guarantee high availability, rapid response times, cross-browser compatibility, and secure data storage:",
        space_after=6
    )

    req_items = [
        ("Hardware (Client)", "Client Processor & RAM", "Intel Core i3 / AMD Ryzen 3 or higher; 4 GB RAM minimum"),
        ("Hardware (Client)", "Display & Connectivity", "Standard 1080p display; High-speed broadband internet connectivity"),
        ("Hardware (Server)", "Host Processor & RAM", "Intel Core i5 / Cloud vCPU (2.4 GHz+); 8 GB to 16 GB RAM"),
        ("Hardware (Server)", "Storage", "256 GB SSD (Development); 500 GB+ High IOPS SSD (Production)"),
        ("Software (Frontend)", "UI Framework & Styling", "React.js 18.x, HTML5, CSS3, JavaScript (ES6+), Tailwind CSS"),
        ("Software (Frontend)", "Routing & HTTP Client", "Axios HTTP Client, React Router DOM (v6), Vite Build Tool"),
        ("Software (Backend)", "Application Framework", "Java 17 / 21 LTS, Spring Boot 3.x, Spring Data JPA (Hibernate)"),
        ("Software (Security)", "Authentication & Token", "Spring Security with stateless JSON Web Tokens (JWT), BCrypt Hashing"),
        ("Software (Database)", "Relational Database", "MySQL 8.0+ / Relational SQL (ACID-compliant storage engine)")
    ]
    
    req_tbl = doc.add_table(rows=len(req_items) + 1, cols=3)
    req_hdrs = ["Category", "Requirement / Component", "Detailed Technical Specification"]
    for j, h in enumerate(req_hdrs):
        req_tbl.rows[0].cells[j].paragraphs[0].text = h
        
    for i, (c, r, s) in enumerate(req_items):
        row = req_tbl.rows[i+1]
        row.cells[0].paragraphs[0].text = c
        row.cells[1].paragraphs[0].text = r
        row.cells[2].paragraphs[0].text = s
        
    format_table(req_tbl, [1.7, 2.2, 3.0], font_size=9.0)

    p_req = doc.add_paragraph()
    p_req.paragraph_format.space_before = Pt(6)
    p_req.paragraph_format.space_after = Pt(0)
    p_req.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r_req = p_req.add_run("These hardware and software specifications establish a dependable infrastructure capable of handling concurrent faculty and student academic requests without latency.")
    r_req.font.name = 'Times New Roman'
    r_req.font.size = Pt(11)
    r_req.font.color.rgb = RGBColor(0, 0, 0)

    # -------------------------------------------------------------
    # PAGE 6: LITERATURE SURVEY (Entire table on Page 6)
    # -------------------------------------------------------------
    doc.add_page_break()
    add_heading_14(doc, "LITERATURE SURVEY", space_before=0, space_after=6)

    add_body_12(doc,
        "A rigorous review of academic portals, enterprise education management systems, and web architectures was conducted to evaluate current implementations and identify key practical gaps:",
        space_after=6
    )

    lit_rows = [
        ("[1] Sharma et al. (2022)", "Integrated University MIS", "PHP, Apache, MySQL", "Centralized data store for campus-wide administrative operations.", "Lacks responsive SPA frontend; rigid architecture with no fine-grained role APIs."),
        ("[2] Chen & Patel (2021)", "Microservice Academic ERP", "Spring Cloud, Angular, PostgreSQL", "Modular scaling; robust separation of academic microservices.", "High operational complexity and memory footprint unsuitable for single-department use."),
        ("[3] Kumar & Rao (2023)", "Automated Attendance Portal", "Python Django, SQLite, Bootstrap", "Rapid prototyping; integrated grading calculations.", "SQLite lacks concurrent multi-user scalability; no public institutional showcase modules."),
        ("[4] Williams et al. (2020)", "Securing Portals Using JWT", "Node.js, Express, MongoDB, JWT", "Stateless session handling; scalable authentication token management.", "NoSQL document model creates data inconsistency for rigid relational marks records."),
        ("[5] SDMCET ISE (2024)", "Department Portal Standards", "WordPress CMS & Static Templates", "Clean visual presentation of faculty profiles and curriculum.", "Purely static dissemination; zero internal operational capabilities for live attendance, marks, or feedback.")
    ]
    
    lit_tbl = doc.add_table(rows=len(lit_rows) + 1, cols=5)
    lit_hdrs = ["Ref / Author", "Title / System", "Technology Used", "Key Advantages", "Identified Practical Gap"]
    for j, h in enumerate(lit_hdrs):
        lit_tbl.rows[0].cells[j].paragraphs[0].text = h
        
    for i, r_vals in enumerate(lit_rows):
        row = lit_tbl.rows[i+1]
        row.cells[0].paragraphs[0].text = r_vals[0]
        row.cells[1].paragraphs[0].text = r_vals[1]
        row.cells[2].paragraphs[0].text = r_vals[2]
        row.cells[3].paragraphs[0].text = r_vals[3]
        row.cells[4].paragraphs[0].text = r_vals[4]
        
    format_table(lit_tbl, [1.1, 1.4, 1.3, 1.5, 1.6], font_size=8.5)

    p_lit = doc.add_paragraph()
    p_lit.paragraph_format.space_before = Pt(6)
    p_lit.paragraph_format.space_after = Pt(0)
    p_lit.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r_lit = p_lit.add_run("The literature confirms the need for an agile, decoupled architecture uniting a modern React public presentation portal with an authenticated, robust Spring Boot and SQL management system.")
    r_lit.font.name = 'Times New Roman'
    r_lit.font.size = Pt(11)
    r_lit.font.color.rgb = RGBColor(0, 0, 0)

    # -------------------------------------------------------------
    # PAGE 7: OBJECTIVE OF THE PROPOSED WORK (Entire table on Page 7)
    # -------------------------------------------------------------
    doc.add_page_break()
    add_heading_14(doc, "OBJECTIVE OF THE PROPOSED WORK", space_before=0, space_after=6)

    add_body_12(doc,
        "The overarching objective is to develop and deploy an integrated, secure, and user-friendly web portal for the Department of Information Science and Engineering (ISE), SDMCET, addressing the following targets:",
        space_after=6
    )

    obj_rows = [
        ("1", "Public Departmental Showcase", "Develop a responsive React.js public interface featuring the Overview, Vision & Mission, PEOs & POs, Faculty Directory, Syllabus, Timetables, Placement Records, and Conducted Events."),
        ("2", "Role-Based Security Infrastructure", "Implement a stateless authentication gateway using Java Spring Security and JWT tokens, establishing strict access boundaries between Faculty and Students."),
        ("3", "Faculty Academic Management", "Provide faculty with authenticated CRUD access to record and update student daily attendance, enter Continuous Internal Evaluation (CIE) test marks, upload notes, publish announcements, and review feedback."),
        ("4", "Student Self-Service Dashboard", "Provide enrolled students with a tamper-proof view-only dashboard to check real-time attendance percentages, view assessment marks, download lecture materials, and read notices."),
        ("5", "Relational Database Design", "Architect a normalized SQL schema guaranteeing ACID compliance, relational integrity across academic entities, and rapid query response times."),
        ("6", "RESTful API Integration", "Build standardized, well-documented REST APIs in Spring Boot connecting the React frontend with transactional database operations.")
    ]
    
    obj_tbl = doc.add_table(rows=len(obj_rows) + 1, cols=3)
    obj_hdrs = ["Sl. No.", "Objective Domain", "Target Scope & Milestone"]
    for j, h in enumerate(obj_hdrs):
        obj_tbl.rows[0].cells[j].paragraphs[0].text = h
        
    for i, r_vals in enumerate(obj_rows):
        row = obj_tbl.rows[i+1]
        row.cells[0].paragraphs[0].text = r_vals[0]
        row.cells[1].paragraphs[0].text = r_vals[1]
        row.cells[2].paragraphs[0].text = r_vals[2]
        row.cells[0].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        
    format_table(obj_tbl, [0.7, 2.4, 3.8], font_size=9.0)

    p_obj = doc.add_paragraph()
    p_obj.paragraph_format.space_before = Pt(6)
    p_obj.paragraph_format.space_after = Pt(0)
    p_obj.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r_obj = p_obj.add_run("Achieving these objectives ensures that both external prospective visitors and internal academic users receive an optimized, reliable, and secure experience.")
    r_obj.font.name = 'Times New Roman'
    r_obj.font.size = Pt(11)
    r_obj.font.color.rgb = RGBColor(0, 0, 0)

    # -------------------------------------------------------------
    # PAGE 8: PROPOSED METHODOLOGY - PART 1 (3-Tier Architecture)
    # -------------------------------------------------------------
    doc.add_page_break()
    add_heading_14(doc, "PROPOSED METHODOLOGY - SYSTEM ARCHITECTURE", space_before=0, space_after=6)

    add_body_12(doc,
        "The project follows an Agile Software Development Life Cycle (SDLC) model combined with a 3-Tier Enterprise Client-Server Architecture. This decoupled architecture separates presentation, business logic, and persistent storage, allowing independent development and scaling.",
        space_after=4
    )

    if os.path.exists('architecture_diagram.png'):
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(2)
        p_cap.paragraph_format.space_after = Pt(2)
        rc = p_cap.add_run("Figure 1: Three-Tier System Architecture (React - Spring Boot - SQL)")
        rc.font.name = 'Times New Roman'
        rc.font.size = Pt(10)
        rc.font.bold = True
        rc.font.color.rgb = RGBColor(0, 0, 0)

        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_after = Pt(6)
        p_img.add_run().add_picture('architecture_diagram.png', width=Inches(5.6))

    add_body_12(doc,
        "1. Presentation Layer (Frontend - React.js): Responsive single-page application built using modern component structures, Tailwind CSS styling, React Router for dynamic routing, and Axios for asynchronous API communication.",
        space_after=4
    )
    add_body_12(doc,
        "2. Business Logic Layer (Backend - Spring Boot): Handles HTTP RESTful requests, enforces role-based access control via Spring Security and JWT, executes business logic for academic data, and coordinates database transactions via Hibernate/JPA.",
        space_after=4
    )
    add_body_12(doc,
        "3. Database Layer (MySQL): Manages relational tables for student profiles, faculty records, course offerings, attendance logs, assessment marks, announcements, and feedback responses.",
        space_after=0
    )

    # -------------------------------------------------------------
    # PAGE 9: PROPOSED METHODOLOGY - PART 2 (Functional Flow & Table)
    # -------------------------------------------------------------
    doc.add_page_break()
    add_heading_14(doc, "PROPOSED METHODOLOGY - FUNCTIONAL WORKFLOW & ROLES", space_before=0, space_after=6)

    if os.path.exists('flow_diagram.png'):
        p_cap2 = doc.add_paragraph()
        p_cap2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap2.paragraph_format.space_before = Pt(0)
        p_cap2.paragraph_format.space_after = Pt(2)
        rc2 = p_cap2.add_run("Figure 2: Functional Role Interaction and System Access Flow")
        rc2.font.name = 'Times New Roman'
        rc2.font.size = Pt(10)
        rc2.font.bold = True
        rc2.font.color.rgb = RGBColor(0, 0, 0)

        p_img2 = doc.add_paragraph()
        p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img2.paragraph_format.space_after = Pt(6)
        p_img2.add_run().add_picture('flow_diagram.png', width=Inches(5.6))

    add_body_12(doc, "Role-Based Functional Allocation Matrix:", bold_prefix="", space_after=4)

    role_data = [
        ("General Public / Visitors", "Open Public Access", "Browse Department Overview, Vision & Mission, PEOs & POs, Faculty Credentials, Syllabus Schemes, Timetables, Placements, and Event Archives."),
        ("Faculty Members", "Authenticated (CRUD Updates)", "Secure login; create and update period-wise student attendance; upload CIE test marks; publish lecture notes/PDFs; post urgent circulars; view student feedback."),
        ("Enrolled Students", "Authenticated (View-Only)", "Secure login; personalized dashboard to inspect cumulative and subject-wise attendance; view test scores; download study materials; view official notifications.")
    ]
    
    role_tbl = doc.add_table(rows=len(role_data) + 1, cols=3)
    role_hdrs = ["User Persona", "Access Permission", "Functional Capabilities & Operations"]
    for j, h in enumerate(role_hdrs):
        role_tbl.rows[0].cells[j].paragraphs[0].text = h
        
    for i, (p, a, c) in enumerate(role_data):
        row = role_tbl.rows[i+1]
        row.cells[0].paragraphs[0].text = p
        row.cells[1].paragraphs[0].text = a
        row.cells[2].paragraphs[0].text = c
        
    format_table(role_tbl, [1.8, 1.8, 3.3], font_size=9.0)

    # -------------------------------------------------------------
    # PAGE 10: EXPECTED OUTCOME OF THE PROPOSED WORK (Entire table on Page 10)
    # -------------------------------------------------------------
    doc.add_page_break()
    add_heading_14(doc, "EXPECTED OUTCOME OF THE PROPOSED WORK", space_before=0, space_after=6)

    add_body_12(doc,
        "The completion of this project will result in tangible technical deliverables and substantial operational improvements for the ISE Department, SDMCET:",
        space_after=6
    )

    out_rows = [
        ("Public Institutional Portal", "Fully responsive web application detailing SDMCET ISE department profile.", "High digital visibility for prospective engineering aspirants, parents, and industry recruiters."),
        ("Attendance Management", "Real-time faculty attendance update module with automatic percentage calculation.", "Saves over 70% of manual calculation time and alerts students before they fall below required attendance limits."),
        ("Academic Performance Tracking", "Centralized internal assessment (CIE) test marks recording module.", "Eliminates grading discrepancies and provides students with immediate, transparent performance feedback."),
        ("Resource Repository", "Semester-indexed digital course repository and real-time announcement board.", "Replaces scattered chat channels with a permanent, organized library of lecture notes and circulars."),
        ("Role-Based Security", "Stateless JWT authentication backed by normalized relational SQL tables.", "Protects sensitive student data while ensuring fast, concurrent access across all user sessions.")
    ]
    
    out_tbl = doc.add_table(rows=len(out_rows) + 1, cols=3)
    out_hdrs = ["Outcome Area", "Expected System Deliverable", "Practical Benefit & Impact"]
    for j, h in enumerate(out_hdrs):
        out_tbl.rows[0].cells[j].paragraphs[0].text = h
        
    for i, r_vals in enumerate(out_rows):
        row = out_tbl.rows[i+1]
        row.cells[0].paragraphs[0].text = r_vals[0]
        row.cells[1].paragraphs[0].text = r_vals[1]
        row.cells[2].paragraphs[0].text = r_vals[2]
        
    format_table(out_tbl, [1.8, 2.5, 2.6], font_size=9.0)

    p_out = doc.add_paragraph()
    p_out.paragraph_format.space_before = Pt(6)
    p_out.paragraph_format.space_after = Pt(0)
    p_out.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r_out = p_out.add_run("These outcomes collectively modernize the department's operations, ensuring efficient communication, data integrity, and high stakeholder satisfaction.")
    r_out.font.name = 'Times New Roman'
    r_out.font.size = Pt(11)
    r_out.font.color.rgb = RGBColor(0, 0, 0)

    # -------------------------------------------------------------
    # PAGE 11: APPLICATION
    # -------------------------------------------------------------
    doc.add_page_break()
    add_heading_14(doc, "APPLICATION", space_before=0, space_after=8)

    add_body_12(doc,
        "The ISE Department Web Portal and Academic Management System provides significant utility across various academic and institutional dimensions:"
    )

    add_bullet_12(doc, "1. Institutional Accreditation & Audits: ",
        "The system systematically organizes faculty credentials, student continuous evaluation records, course outcomes, and attendance summaries. This provides verified, structured data for accreditation bodies such as NBA (National Board of Accreditation), NAAC, and NIRF audits without tedious manual preparation."
    )
    add_bullet_12(doc, "2. Prospective Student & Public Engagement: ",
        "Acts as the official public face of the department, giving aspiring engineering candidates and parents direct insight into the curriculum, laboratories, faculty specializations, and placement achievements."
    )
    add_bullet_12(doc, "3. Paperless Academic Governance: ",
        "Replaces paper attendance registers, printed score sheets, physical notice boards, and manual feedback forms with instant digital workflows, reducing institutional paper consumption and record loss."
    )
    add_bullet_12(doc, "4. Academic Proctoring and Mentorship: ",
        "Empowers faculty proctors and mentors to monitor student academic health in real time, enabling timely academic counseling for students exhibiting low attendance or subpar assessment performance."
    )
    add_bullet_12(doc, "5. Scalable Institutional Blueprint: ",
        "The modular architecture (React + Spring Boot + SQL) can be readily adapted and deployed by other engineering departments across the institution, creating a uniform standard of digital academic administration."
    )

    # -------------------------------------------------------------
    # PAGE 12: SUMMARY & REFERENCES
    # -------------------------------------------------------------
    doc.add_page_break()
    add_heading_14(doc, "SUMMARY", space_before=0, space_after=6)

    add_body_12(doc,
        "The ISE Department Web Portal and Academic Management System provides a unified, secure, and modern digital platform tailored specifically for the Department of Information Science & Engineering, SDMCET. By coupling an engaging React.js public portal with an enterprise Java Spring Boot backend and an ACID-compliant SQL database, the project achieves optimal harmony between external institutional showcase and internal academic operations. The system eliminates the administrative inefficiencies of paper logs and scattered messaging channels, enforces strict role-based data security, and delivers a robust foundation for academic governance.",
        space_after=6
    )

    add_heading_14(doc, "REFERENCES", space_before=6, space_after=6)

    references_list = [
        "[1] V. Sharma, A. Gupta, and R. Nair, \"Design and Implementation of Unified University Management Information Systems,\" IEEE Transactions on Learning Technologies, vol. 15, no. 3, pp. 342-354, Jun. 2022.",
        "[2] L. Chen and K. Patel, \"A Scalable Microservice-Oriented ERP Framework for Technical Institutions,\" International Journal of Computer Science & Information Security, vol. 19, no. 4, pp. 88-97, Apr. 2021.",
        "[3] M. Kumar and B. Rao, \"Web-Based Automated Attendance Monitoring and Continuous Evaluation Analytics,\" in Proc. IEEE Int. Conf. on Computing, Communication and Automation (ICCCA), Greater Noida, India, pp. 210-215, 2023.",
        "[4] E. Williams, D. Miller, and S. Taylor, \"Securing Multi-Tenant Educational Web Portals Using Stateless JSON Web Tokens (JWT),\" ACM Computing Surveys, vol. 53, no. 5, pp. 101-115, Oct. 2020.",
        "[5] SDM College of Engineering & Technology, \"Department of Information Science and Engineering Official Curriculum, Vision, Mission & Accreditation Guidelines,\" SDMCET Institutional Academic Archive, 2024. [Online]. Available: https://sdmcet.ac.in/ug/information-science-engineering/",
        "[6] C. Walls, Spring in Action, 6th ed., Shelter Island, NY, USA: Manning Publications, 2022.",
        "[7] A. Banks and E. Porcello, Learning React: Modern Patterns for Developing React Applications, 2nd ed., Sebastopol, CA, USA: O'Reilly Media, 2020."
    ]

    for ref in references_list:
        p_ref = doc.add_paragraph()
        p_ref.paragraph_format.space_before = Pt(0)
        p_ref.paragraph_format.space_after = Pt(2)
        p_ref.paragraph_format.line_spacing = 1.10
        p_ref.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        r_ref = p_ref.add_run(ref)
        r_ref.font.name = 'Times New Roman'
        r_ref.font.size = Pt(8)
        r_ref.font.italic = True
        r_ref.font.color.rgb = RGBColor(0, 0, 0)

    p_sig_gap = doc.add_paragraph()
    p_sig_gap.paragraph_format.space_before = Pt(8)
    p_sig_gap.paragraph_format.space_after = Pt(0)

    sig_p = doc.add_paragraph()
    sig_p.paragraph_format.space_before = Pt(10)
    sig_p.paragraph_format.space_after = Pt(0)
    sig_r = sig_p.add_run("Coordinator Signature: _______________________                       HOD - ISE: _______________________")
    sig_r.font.name = 'Times New Roman'
    sig_r.font.size = Pt(11)
    sig_r.font.bold = True
    sig_r.font.color.rgb = RGBColor(0, 0, 0)

    out_file = "ISE_Department_Website_Synopsis.docx"
    doc.save(out_file)
    print("Added Page Number column to Table of Contents with dynamic page footer!")

if __name__ == '__main__':
    generate_strict_single_page_synopsis()
