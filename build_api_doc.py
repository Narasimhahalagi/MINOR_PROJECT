import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

def create_api_summary_document(output_path="ISE_Department_Portal_API_Format_Summary.docx"):
    doc = Document()
    
    # Page Setup: Letter, 0.55 in margins (exactly matches DevNexus_API_Format_Summary-S.docx)
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11.0)
    section.top_margin = Inches(0.55)
    section.bottom_margin = Inches(0.55)
    section.left_margin = Inches(0.55)
    section.right_margin = Inches(0.55)
    
    # Set default style font to Times New Roman
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(11)
    font.color.rgb = RGBColor(0, 0, 0)
    
    # Title Paragraph
    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(6)
    p_title.paragraph_format.line_spacing = 1.0
    run_title = p_title.add_run("Total number of API endpoints in the project: 37")
    run_title.font.name = "Times New Roman"
    run_title.font.size = Pt(12)
    run_title.font.bold = True
    
    # Data structure for APIs
    # Structure:
    # ("SECTION", "Section Title")
    # ("API", endpoint, method, input_data, output_data, purpose)
    api_data = [
        ("SECTION", "Authentication & User Profile Management"),
        ("API", "/api/auth/login", "POST", "Username / USN, Password", "JWT auth token, User role, Profile summary", "Authenticate student or faculty member and issue JWT"),
        ("API", "/api/auth/me", "GET", "Bearer JWT token", "User identity, Role, Permissions", "Retrieve currently authenticated user profile"),
        ("API", "/api/auth/logout", "POST", "Auth token", "Logout status confirmation", "End authenticated session and invalidate JWT token"),
        ("API", "/api/auth/change-password", "PUT", "Auth token, Old password, New password", "Password change confirmation", "Update user account login credentials"),
        ("API", "/api/profile", "PUT", "Auth token, Contact details, Profile updates", "Updated profile details", "Update faculty qualifications or student contact details"),

        ("SECTION", "Department Showcase & Public Information"),
        ("API", "/api/public/department/about", "GET", "None", "Vision, Mission, PEOs, POs, About ISE", "Retrieve department overview and accreditation statements"),
        ("API", "/api/public/faculty", "GET", "Designation, Research area", "Faculty member directory list", "Retrieve public directory of ISE faculty profiles"),
        ("API", "/api/public/faculty/{id}", "GET", "Faculty ID", "Faculty bio, Qualifications, Research publications, Email", "View comprehensive profile of a specific faculty member"),
        ("API", "/api/public/placements", "GET", "Academic year, Company filter", "Placement statistics, Recruiter list, Salary packages", "View department placement history and recruiting companies"),
        ("API", "/api/public/events", "GET", "Event type, Academic year", "Event archives, Seminar list, Workshop gallery", "Browse departmental technical symposiums and guest lectures"),
        ("API", "/api/public/events/{id}", "GET", "Event ID", "Complete event schedule, Guest speakers, Gallery photos", "View details and media of a specific departmental event"),

        ("SECTION", "Academic Scheme, Syllabus & Timetable"),
        ("API", "/api/academics/syllabus", "GET", "Semester, Scheme (e.g., 2022 Scheme)", "Subject list, Syllabus PDF URLs, Credit distribution", "Retrieve academic scheme and course syllabus documents"),
        ("API", "/api/academics/courses", "GET", "Semester, Department", "Course offerings, Subject codes, Assigned faculty", "List active semester courses and subject-faculty mappings"),
        ("API", "/api/academics/timetable", "GET", "Semester, Section, Academic year", "Weekly lecture schedule matrix, Room numbers", "View class timetable and lecture schedule breakdown"),
        ("API", "/api/academics/timetable", "POST", "Auth token (Faculty), Semester, Section, Timetable payload", "Upload confirmation, Timetable ID", "Create or update semester class timetable schedule"),

        ("SECTION", "Attendance Management Subsystem"),
        ("API", "/api/attendance/mark", "POST", "Auth token (Faculty), Course ID, Date, Hour, Student attendance records", "Submission status, Number of records logged", "Record daily period-wise class attendance for students"),
        ("API", "/api/attendance/update", "PUT", "Auth token (Faculty), Attendance ID, Updated status (P/A), Reason", "Updated attendance record confirmation", "Correct or modify previously recorded student attendance"),
        ("API", "/api/attendance/course/{courseId}", "GET", "Auth token (Faculty), Course ID, Date range", "Cumulative attendance register, Session dates", "View complete course attendance sheet and aggregate logs"),
        ("API", "/api/attendance/student/me", "GET", "Auth token (Student), Semester", "Subject-wise attendance %, Shortage alerts", "Retrieve real-time attendance percentage for logged-in student"),
        ("API", "/api/attendance/shortage-list", "GET", "Auth token (Faculty/HOD), Course ID, Threshold % (75%)", "List of detained / at-risk students", "Generate shortage alert list for students below 75% attendance"),

        ("SECTION", "Continuous Internal Evaluation (CIE) & Marks"),
        ("API", "/api/marks/entry", "POST", "Auth token (Faculty), Course ID, Assessment type (IA1/IA2/IA3/Assignment), Student scores", "Submission status, Recorded count", "Enter continuous internal assessment test and assignment marks"),
        ("API", "/api/marks/update", "PUT", "Auth token (Faculty), Marks ID, Revised score, Justification", "Updated mark status confirmation", "Edit or correct submitted internal assessment marks"),
        ("API", "/api/marks/course/{courseId}", "GET", "Auth token (Faculty), Course ID, Assessment type", "Course marks roster, Class average, Highest score", "View class-wide internal assessment performance summary"),
        ("API", "/api/marks/student/me", "GET", "Auth token (Student), Semester", "Subject-wise IA scores, Assignment marks, Total CIE", "View confidential continuous internal evaluation grades"),
        ("API", "/api/marks/report/{courseId}", "GET", "Auth token (Faculty), Course ID, Export format (PDF/Excel)", "Generated marks sheet report file", "Export consolidated internal marks register for NBA accreditation"),

        ("SECTION", "Study Materials & Digital Resource Repository"),
        ("API", "/api/resources", "GET", "Semester, Subject code, Unit/Module filter", "Course materials list, Question banks, Notes", "Search and filter downloadable study materials and lab manuals"),
        ("API", "/api/resources/upload", "POST", "Auth token (Faculty), Course ID, Unit, Title, File attachment", "Resource ID, Upload confirmation", "Upload lecture notes, presentation slides, and question banks"),
        ("API", "/api/resources/{id}/download", "GET", "Resource ID", "Binary file stream (PDF/Doc/ZIP)", "Download study resource file or laboratory manual"),
        ("API", "/api/resources/{id}", "DELETE", "Auth token (Faculty), Resource ID", "Deletion status confirmation", "Remove obsolete or superseded course materials"),

        ("SECTION", "Departmental Circulars & Urgent Announcements"),
        ("API", "/api/announcements", "GET", "Category (Exam, Placement, General), Urgency flag", "Active circulars list, Attachments", "Retrieve departmental circulars, exam notices, and event alerts"),
        ("API", "/api/announcements", "POST", "Auth token (Faculty), Title, Content, Category, Urgency, Expiry", "Announcement ID, Publish status", "Broadcast official departmental announcement or urgent alert"),
        ("API", "/api/announcements/{id}", "DELETE", "Auth token (Faculty), Announcement ID", "Deletion status", "Remove or archive expired departmental notice"),

        ("SECTION", "Student Feedback & Academic Grievance"),
        ("API", "/api/feedback/submit", "POST", "Auth token (Student), Course ID, Faculty ID, Metric ratings (1-5), Comments", "Submission acknowledgement status", "Submit anonymous end-semester course and teaching feedback"),
        ("API", "/api/feedback/course/{courseId}", "GET", "Auth token (Faculty/HOD), Course ID", "Aggregated rating metrics, Feedback analytics", "View anonymized student feedback scores and metric breakdown"),

        ("SECTION", "Academic Dashboards & Centralized Analytics"),
        ("API", "/api/dashboard/faculty", "GET", "Auth token (Faculty)", "Assigned courses, Pending attendance count, Marks status, Recent circulars", "Display centralized teaching dashboard and quick actions"),
        ("API", "/api/dashboard/student", "GET", "Auth token (Student)", "Overall attendance %, Latest CIE marks, Upcoming tests, Notices", "Display personalized academic progress tracking dashboard"),
        ("API", "/api/dashboard/admin", "GET", "Auth token (HOD/Admin), Academic year", "Total students, Faculty count, Department attendance rate, Placement %", "Display executive departmental analytics and accreditation KPI overview")
    ]
    
    # Table creation
    table = doc.add_table(rows=0, cols=5)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    # Set table properties directly in tblPr
    tblPr = table._tbl.tblPr
    tblCellMar = parse_xml(
        f'<w:tblCellMar {nsdecls("w")}>'
        f'<w:top w:w="40" w:type="dxa"/>'
        f'<w:left w:w="108" w:type="dxa"/>'
        f'<w:bottom w:w="40" w:type="dxa"/>'
        f'<w:right w:w="108" w:type="dxa"/>'
        f'</w:tblCellMar>'
    )
    tblPr.append(tblCellMar)
    
    col_widths = [Inches(1.48), Inches(0.85), Inches(1.75), Inches(1.65), Inches(1.67)]
    
    def set_cell_props(cell, width, fill_hex=None, grid_span=None):
        tcPr = cell._tc.get_or_add_tcPr()
        tcW = parse_xml(f'<w:tcW {nsdecls("w")} w:w="{int(width.inches * 1440)}" w:type="dxa"/>')
        tcPr.append(tcW)
        if fill_hex:
            shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}" w:val="clear"/>')
            tcPr.append(shd)
        if grid_span and grid_span > 1:
            gs = parse_xml(f'<w:gridSpan {nsdecls("w")} w:val="{grid_span}"/>')
            tcPr.append(gs)

    # 1. Header Row
    hdr_row = table.add_row()
    trPr = hdr_row._tr.get_or_add_trPr()
    trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
    trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
    
    headers = ["API Endpoint", "Method", "Input", "Output", "Purpose"]
    for c_idx, text in enumerate(headers):
        cell = hdr_row.cells[c_idx]
        set_cell_props(cell, col_widths[c_idx], fill_hex="B7DEE8")
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.0
        run = p.add_run(text)
        run.font.name = "Times New Roman"
        run.font.size = Pt(12)
        run.font.bold = True
        
    # 2. Add Content Rows
    for item in api_data:
        row = table.add_row()
        r_trPr = row._tr.get_or_add_trPr()
        r_trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        
        if item[0] == "SECTION":
            section_title = item[1]
            # Merge all 5 cells into 1
            cell = row.cells[0]
            for other_c in row.cells[1:]:
                cell.merge(other_c)
            set_cell_props(cell, Inches(7.4), fill_hex="D9D9D9", grid_span=5)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.0
            run = p.add_run(section_title)
            run.font.name = "Times New Roman"
            run.font.size = Pt(11)
            run.font.bold = True
        else:
            _, endpoint, method, inp, out, purpose = item
            row_data = [endpoint, method, inp, out, purpose]
            for c_idx, text in enumerate(row_data):
                cell = row.cells[c_idx]
                set_cell_props(cell, col_widths[c_idx])
                p = cell.paragraphs[0]
                p.paragraph_format.space_before = Pt(1.5)
                p.paragraph_format.space_after = Pt(1.5)
                p.paragraph_format.line_spacing = 1.0
                run = p.add_run(text)
                run.font.name = "Times New Roman"
                if c_idx == 0:
                    run.font.size = Pt(8.5)
                elif c_idx == 1:
                    run.font.size = Pt(10.5)
                    run.font.bold = True
                else:
                    run.font.size = Pt(10.0)
                    
    doc.save(output_path)
    print(f"Successfully saved API Summary document: {output_path}")

if __name__ == "__main__":
    create_api_summary_document()
