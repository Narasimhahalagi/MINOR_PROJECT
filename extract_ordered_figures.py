import docx
import re
import os

doc = docx.Document(r"D:\MINOR_PROJECT\ISE_Department_Portal_Design_Phase_Report.docx")
out_dir = r"D:\MINOR_PROJECT\DESIGN_REPORT_FINAL_DIAGRAMS"
os.makedirs(out_dir, exist_ok=True)

figures_info = [
    ("Fig_01_ER_Diagram.png", "Fig 1: ER diagram of ISE Department Web Portal and Academic Management System"),
    ("Fig_02_DFD_Level_1.png", "Fig 2: Data flow diagram (Level 1 DFD)"),
    ("Fig_03_Architectural_Design_3Tier.png", "Fig 3: Architectural design (Three-Tier Enterprise Architecture)"),
    ("Fig_04_Client_Server_Model.png", "Fig 4: Client server model"),
    ("Fig_05_1_Class_Diagram.png", "Fig 5.1: Class diagram of ISE Department Domain Model"),
    ("Fig_05_2_1_User_Auth_Session_State.png", "Fig 5.2.1: User Authentication & Session State Model"),
    ("Fig_05_2_2_Attendance_Standing_State.png", "Fig 5.2.2: Student Attendance Standing Lifecycle State Model"),
    ("Fig_05_2_3_CIE_Marks_Lifecycle_State.png", "Fig 5.2.3: Continuous Internal Evaluation (CIE) Marks Lifecycle State Model"),
    ("Fig_05_2_4_Circular_Announcement_State.png", "Fig 5.2.4: Department Circular & Urgent Announcement Lifecycle"),
    ("Fig_05_3_1_Use_Case_Model.png", "Fig 5.3.1: Use case model of ISE Department Portal"),
    ("Fig_05_3_2_Sequence_Attendance_Logging.png", "Fig 5.3.2: Sequence model - Daily Attendance Logging Workflow"),
    ("Fig_06_Swimlane_Activity_Model.png", "Fig 6: Swim lane activity model - Attendance Recording & Shortage Alert Workflow"),
    ("Fig_07_1_Snapshot_Public_Landing.png", "Fig 7.1: Snapshot of the Public Department Landing Page"),
    ("Fig_07_2_Snapshot_Faculty_Attendance_UI.png", "Fig 7.2: Snapshot of the Faculty Attendance Entry Interface"),
    ("Fig_07_3_Snapshot_Student_Dashboard_UI.png", "Fig 7.3: Snapshot of the Student Academic Dashboard & Progress View")
]

rId_to_image = {rId: part.blob for rId, part in doc.part.related_parts.items() if "image" in part.content_type}
ordered_blobs = []
for p in doc.paragraphs:
    xml = p._p.xml
    if "drawing" in xml:
        embeds = re.findall(r'r:embed="([^"]+)"', xml)
        for emb in embeds:
            if emb in rId_to_image:
                ordered_blobs.append(rId_to_image[emb])

print(f"Total figures extracted: {len(ordered_blobs)}")
for idx, blob in enumerate(ordered_blobs):
    if idx < len(figures_info):
        fname, desc = figures_info[idx]
        with open(os.path.join(out_dir, fname), "wb") as f:
            f.write(blob)
        print(f"[{idx+1:02d}] Saved {fname} ({len(blob):,} bytes) -> {desc}")
