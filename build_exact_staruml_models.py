import json
import base64
import uuid

def gen_id():
    return "AAAAAAG" + base64.b64encode(uuid.uuid4().bytes).decode('ascii').replace('=', '').replace('+', 'A').replace('/', 'B')[:12] + "="

proj_id = gen_id()
root_model_id = gen_id()

# Main Project Structure
mdj = {
    "_type": "Project",
    "_id": proj_id,
    "name": "ISE Department Portal - StarUML Design Models",
    "ownedElements": [
        {
            "_type": "UMLModel",
            "_id": root_model_id,
            "_parent": {"$ref": proj_id},
            "name": "Design_Phase_UML_Models",
            "ownedElements": []
        }
    ]
}

root = mdj["ownedElements"][0]["ownedElements"]

# -------------------------------------------------------------
# 1. FIG 5.3.1: USE CASE MODEL
# -------------------------------------------------------------
uc_pkg_id = gen_id()
uc_diag_id = gen_id()

actors = [
    ("Guest / Public User", 60, 240),
    ("Student User", 60, 480),
    ("Faculty Member", 880, 240),
    ("HOD / Administrator", 880, 520)
]

use_cases = [
    # Public
    ("View Department Overview & Accreditation", 260, 100, 240, 45),
    ("Browse Faculty Profiles & Research", 260, 160, 230, 45),
    ("Access Public Notices, Circulars & News", 260, 220, 240, 45),
    ("Submit Guest Contact & Admission Query", 260, 280, 240, 45),
    # Student
    ("Authenticate via Role JWT Login", 270, 360, 220, 45),
    ("Inspect Real-time Attendance & Alerts", 260, 430, 240, 45),
    ("View Continuous Internal Evaluation Marks", 260, 500, 245, 45),
    ("Stream & Download Course Notes & Question Banks", 255, 570, 255, 45),
    # Faculty
    ("Execute Period-wise Daily Attendance Entry", 560, 160, 250, 45),
    ("Record IA Tests & Assignment CIE Marks", 560, 230, 245, 45),
    ("Publish Course Notes, Lab Manuals & Circulars", 555, 300, 255, 45),
    ("Compute Subject Attendance Eligibility Analytics", 555, 370, 255, 45),
    # HOD / Admin
    ("Manage Department User Credentials & Roles", 560, 460, 250, 45),
    ("Generate NBA / NAAC Departmental Audit Reports", 555, 530, 255, 45),
    ("Sanction Department Circular Broadcasts", 560, 600, 245, 45)
]

actor_elements = {}
for aname, ax, ay in actors:
    aid = gen_id()
    actor_elements[aname] = aid
    root.append({"_type": "UMLActor", "_id": aid, "_parent": {"$ref": root_model_id}, "name": aname})

uc_elements = {}
for uname, ux, uy, uw, uh in use_cases:
    uid = gen_id()
    uc_elements[uname] = uid
    root.append({"_type": "UMLUseCase", "_id": uid, "_parent": {"$ref": root_model_id}, "name": uname})

uc_views = []
# Add Actor Views
for aname, ax, ay in actors:
    aid = actor_elements[aname]
    v_id = gen_id()
    nc_id = gen_id()
    uc_views.append({
        "_type": "UMLActorView",
        "_id": v_id,
        "_parent": {"$ref": uc_diag_id},
        "model": {"$ref": aid},
        "subViews": [
            {
                "_type": "UMLNameCompartmentView",
                "_id": nc_id,
                "_parent": {"$ref": v_id},
                "model": {"$ref": aid},
                "subViews": [
                    {"_type": "LabelView", "_id": gen_id(), "visible": False, "font": "Arial;13;0"},
                    {"_type": "LabelView", "_id": gen_id(), "font": "Arial;12;1", "text": aname, "left": ax-25, "top": ay+65, "width": 110, "height": 13}
                ],
                "font": "Arial;12;0", "left": ax-25, "top": ay+65, "width": 110, "height": 20
            }
        ],
        "font": "Arial;12;0", "left": ax, "top": ay, "width": 55, "height": 65
    })

# Add Use Case Views
for uname, ux, uy, uw, uh in use_cases:
    uid = uc_elements[uname]
    uv_id = gen_id()
    nc_id = gen_id()
    uc_views.append({
        "_type": "UMLUseCaseView",
        "_id": uv_id,
        "_parent": {"$ref": uc_diag_id},
        "model": {"$ref": uid},
        "subViews": [
            {
                "_type": "UMLNameCompartmentView",
                "_id": nc_id,
                "_parent": {"$ref": uv_id},
                "model": {"$ref": uid},
                "subViews": [
                    {"_type": "LabelView", "_id": gen_id(), "visible": False, "font": "Arial;13;0"},
                    {"_type": "LabelView", "_id": gen_id(), "font": "Arial;11;1", "text": uname, "left": ux+8, "top": uy+12, "width": uw-16, "height": 12}
                ],
                "font": "Arial;11;0", "left": ux+5, "top": uy+10, "width": uw-10, "height": 25
            }
        ],
        "font": "Arial;11;0", "left": ux, "top": uy, "width": uw, "height": uh
    })

root.append({
    "_type": "UMLUseCaseDiagram",
    "_id": uc_diag_id,
    "_parent": {"$ref": root_model_id},
    "name": "Fig_5.3.1_Use_Case_Model",
    "ownedViews": uc_views
})


# -------------------------------------------------------------
# 2. FIG 5.1: CLASS DIAGRAM
# -------------------------------------------------------------
cd_diag_id = gen_id()
classes_def = [
    {
        "name": "Users",
        "x": 380, "y": 30, "w": 220, "h": 150,
        "attrs": [("+ user_id", "Long [PK]"), ("+ username", "String"), ("+ password_hash", "String"), ("+ email", "String"), ("+ role", "RoleType"), ("+ is_active", "Boolean")],
        "ops": [("+ authenticate(token)", "Boolean"), ("+ updateCredential()", "Void")]
    },
    {
        "name": "Faculty",
        "x": 80, "y": 240, "w": 240, "h": 140,
        "attrs": [("+ faculty_id", "Long [PK]"), ("+ employee_code", "String"), ("+ full_name", "String"), ("+ designation", "String"), ("+ specialization", "String")],
        "ops": [("+ logAttendance(session)", "Void"), ("+ enterCIE(marks)", "Void"), ("+ uploadMaterial()", "Void")]
    },
    {
        "name": "Students",
        "x": 680, "y": 240, "w": 230, "h": 140,
        "attrs": [("+ student_id", "Long [PK]"), ("+ usn", "String [Unique]"), ("+ full_name", "String"), ("+ semester", "Integer"), ("+ section", "Char"), ("+ batch_year", "String")],
        "ops": [("+ fetchAttendance()", "List<Log>"), ("+ fetchCIERecords()", "List<CIE>")]
    },
    {
        "name": "Courses",
        "x": 380, "y": 320, "w": 220, "h": 130,
        "attrs": [("+ course_id", "Long [PK]"), ("+ course_code", "String"), ("+ course_title", "String"), ("+ semester", "Integer"), ("+ credit_units", "Integer")],
        "ops": [("+ getEnrolledStudents()", "List<Student>"), ("+ getFacultyAssigned()", "Faculty")]
    },
    {
        "name": "Attendance_Logs",
        "x": 80, "y": 520, "w": 230, "h": 130,
        "attrs": [("+ attendance_id", "Long [PK]"), ("+ date_stamp", "Date"), ("+ hour_slot", "Integer"), ("+ status", "AttendanceStatus"), ("+ remarks", "String")],
        "ops": [("+ verifyThreshold()", "Boolean"), ("+ alertShortage()", "Void")]
    },
    {
        "name": "CIE_Marks",
        "x": 380, "y": 520, "w": 220, "h": 130,
        "attrs": [("+ cie_id", "Long [PK]"), ("+ ia1_score", "Integer"), ("+ ia2_score", "Integer"), ("+ ia3_score", "Integer"), ("+ assignment_score", "Integer"), ("+ total_cie", "Integer")],
        "ops": [("+ computeAggregate()", "Integer"), ("+ lockForAudit()", "Void")]
    },
    {
        "name": "Course_Notes",
        "x": 680, "y": 520, "w": 220, "h": 120,
        "attrs": [("+ note_id", "Long [PK]"), ("+ resource_title", "String"), ("+ file_storage_path", "String"), ("+ upload_timestamp", "DateTime")],
        "ops": [("+ downloadPayload()", "Blob"), ("+ archiveResource()", "Void")]
    },
    {
        "name": "Circulars_Announcements",
        "x": 960, "y": 520, "w": 240, "h": 120,
        "attrs": [("+ notice_id", "Long [PK]"), ("+ title", "String"), ("+ category", "NoticeCategory"), ("+ is_urgent", "Boolean"), ("+ expiry_date", "Date")],
        "ops": [("+ broadcastNotice()", "Void"), ("+ expireNotice()", "Void")]
    }
]

cd_views = []
for cinfo in classes_def:
    cid = gen_id()
    attrs = [{"_type": "UMLAttribute", "_id": gen_id(), "name": a[0], "type": a[1]} for a in cinfo["attrs"]]
    ops = [{"_type": "UMLOperation", "_id": gen_id(), "name": o[0]} for o in cinfo["ops"]]
    root.append({
        "_type": "UMLClass",
        "_id": cid,
        "_parent": {"$ref": root_model_id},
        "name": cinfo["name"],
        "attributes": attrs,
        "operations": ops
    })
    
    cx, cy, cw, ch = cinfo["x"], cinfo["y"], cinfo["w"], cinfo["h"]
    cd_views.append({
        "_type": "UMLClassView",
        "_id": gen_id(),
        "_parent": {"$ref": cd_diag_id},
        "model": {"$ref": cid},
        "subViews": [
            {
                "_type": "UMLNameCompartmentView",
                "_id": gen_id(),
                "model": {"$ref": cid},
                "subViews": [
                    {"_type": "LabelView", "_id": gen_id(), "visible": False, "font": "Arial;13;0"},
                    {"_type": "LabelView", "_id": gen_id(), "font": "Arial;12;1", "text": cinfo["name"], "left": cx+5, "top": cy+5, "width": cw-10, "height": 13}
                ],
                "font": "Arial;12;0", "left": cx, "top": cy, "width": cw, "height": 25
            },
            {
                "_type": "UMLAttributeCompartmentView",
                "_id": gen_id(),
                "model": {"$ref": cid},
                "font": "Arial;11;0", "left": cx, "top": cy+25, "width": cw, "height": 55
            },
            {
                "_type": "UMLOperationCompartmentView",
                "_id": gen_id(),
                "model": {"$ref": cid},
                "font": "Arial;11;0", "left": cx, "top": cy+80, "width": cw, "height": 40
            }
        ],
        "font": "Arial;11;0", "left": cx, "top": cy, "width": cw, "height": ch
    })

root.append({
    "_type": "UMLClassDiagram",
    "_id": cd_diag_id,
    "_parent": {"$ref": root_model_id},
    "name": "Fig_5.1_Class_Diagram",
    "ownedViews": cd_views
})


# -------------------------------------------------------------
# 3. FIG 5.3.2: SEQUENCE MODEL - ATTENDANCE LOGGING
# -------------------------------------------------------------
seq_collab_id = gen_id()
seq_inter_id = gen_id()
seq_diag_id = gen_id()

seq_lifelines = [
    ("FacultyMember", 50),
    ("ReactFrontend", 220),
    ("JWTAuthFilter", 390),
    ("AttendanceController", 580),
    ("MySQLDatabase", 790)
]

l_models = {}
for lname, lx in seq_lifelines:
    lid = gen_id()
    l_models[lname] = lid

root.append({
    "_type": "UMLCollaboration",
    "_id": seq_collab_id,
    "_parent": {"$ref": root_model_id},
    "name": "Attendance_Sequence_Context",
    "ownedElements": [
        {
            "_type": "UMLInteraction",
            "_id": seq_inter_id,
            "_parent": {"$ref": seq_collab_id},
            "name": "Daily_Attendance_Logging_Interaction",
            "participants": [
                {"_type": "UMLLifeline", "_id": lid, "_parent": {"$ref": seq_inter_id}, "name": lname}
                for lname, lid in l_models.items()
            ],
            "ownedElements": [
                {
                    "_type": "UMLSequenceDiagram",
                    "_id": seq_diag_id,
                    "_parent": {"$ref": seq_inter_id},
                    "name": "Fig_5.3.2_Sequence_Attendance_Logging",
                    "ownedViews": [
                        {
                            "_type": "UMLLifelineView",
                            "_id": gen_id(),
                            "_parent": {"$ref": seq_diag_id},
                            "model": {"$ref": lid},
                            "subViews": [
                                {
                                    "_type": "UMLNameCompartmentView",
                                    "_id": gen_id(),
                                    "model": {"$ref": lid},
                                    "subViews": [
                                        {"_type": "LabelView", "_id": gen_id(), "visible": False, "font": "Arial;13;0"},
                                        {"_type": "LabelView", "_id": gen_id(), "font": "Arial;12;1", "text": lname}
                                    ],
                                    "font": "Arial;12;0"
                                }
                            ],
                            "font": "Arial;12;0", "left": lx, "top": 50, "width": 140, "height": 620
                        }
                        for lname, lx in seq_lifelines
                    ]
                }
            ]
        }
    ]
})


# -------------------------------------------------------------
# 4. FIG 6: SWIMLANE ACTIVITY MODEL
# -------------------------------------------------------------
act_model_id = gen_id()
act_diag_id = gen_id()

act_steps = [
    ("Initial Node", 180, 50, 20, 20, True),
    ("Course Faculty selects Course, Date & Slot", 90, 110, 210, 45, False),
    ("Dispatch API Request for Student Roster", 330, 180, 210, 45, False),
    ("Query Enrolled Students from DB", 580, 250, 200, 45, False),
    ("Return Enrolled Student Records", 800, 320, 190, 45, False),
    ("Faculty marks Absentees & submits", 90, 390, 210, 45, False),
    ("Validate JWT & Commit Attendance Rows", 580, 460, 220, 45, False),
    ("Check Attendance >= 75% Threshold?", 590, 530, 200, 45, False),
    ("Trigger Shortage Alert Warning Banner", 330, 600, 220, 45, False),
    ("Final Activity State", 420, 680, 24, 24, True)
]

act_views = []
for name, ax, ay, aw, ah, is_ctrl in act_steps:
    if is_ctrl:
        act_views.append({
            "_type": "UMLControlNodeView",
            "_id": gen_id(),
            "_parent": {"$ref": act_diag_id},
            "font": "Arial;12;0", "left": ax, "top": ay, "width": aw, "height": ah
        })
    else:
        act_views.append({
            "_type": "UMLActionView",
            "_id": gen_id(),
            "_parent": {"$ref": act_diag_id},
            "subViews": [
                {
                    "_type": "UMLNameCompartmentView",
                    "_id": gen_id(),
                    "subViews": [
                        {"_type": "LabelView", "_id": gen_id(), "font": "Arial;11;1", "text": name}
                    ],
                    "font": "Arial;11;0"
                }
            ],
            "font": "Arial;11;0", "left": ax, "top": ay, "width": aw, "height": ah
        })

root.append({
    "_type": "UMLActivity",
    "_id": act_model_id,
    "_parent": {"$ref": root_model_id},
    "name": "Attendance_Shortage_Activity_Workflow",
    "ownedElements": [
        {
            "_type": "UMLActivityDiagram",
            "_id": act_diag_id,
            "_parent": {"$ref": act_model_id},
            "name": "Fig_6_Swimlane_Activity_Model",
            "ownedViews": act_views
        }
    ]
})


# -------------------------------------------------------------
# 5. FIG 5.2.1: USER AUTH & SESSION STATE MODEL
# -------------------------------------------------------------
sm1_id = gen_id(); reg1_id = gen_id(); diag1_id = gen_id()
s1_list = [("Logged_Out", 60, 100), ("Authenticating", 240, 100), ("Authenticated_Active", 440, 100), ("Session_Expired", 660, 100)]
views1 = [
    {
        "_type": "UMLStateView", "_id": gen_id(), "_parent": {"$ref": diag1_id},
        "subViews": [{"_type": "UMLNameCompartmentView", "_id": gen_id(), "subViews": [{"_type": "LabelView", "_id": gen_id(), "font": "Arial;12;1", "text": sname}], "font": "Arial;12;0"}],
        "font": "Arial;12;0", "left": sx, "top": sy, "width": 150, "height": 55
    }
    for sname, sx, sy in s1_list
]
root.append({
    "_type": "UMLStateMachine", "_id": sm1_id, "_parent": {"$ref": root_model_id}, "name": "Auth_Session_State_Machine",
    "regions": [{"_type": "UMLRegion", "_id": reg1_id, "_parent": {"$ref": sm1_id}, "name": "Region",
                 "ownedElements": [{"_type": "UMLStatechartDiagram", "_id": diag1_id, "_parent": {"$ref": reg1_id}, "name": "Fig_5.2.1_User_Auth_Session_State", "ownedViews": views1}]}]
})


# -------------------------------------------------------------
# 6. FIG 5.2.2: ATTENDANCE STANDING STATE MODEL
# -------------------------------------------------------------
sm2_id = gen_id(); reg2_id = gen_id(); diag2_id = gen_id()
s2_list = [("Enrolled_Active (100%)", 50, 100), ("Good_Standing (>=85%)", 250, 100), ("Warning_Standing (75-84%)", 470, 100), ("Shortage_Alert_Detained (<75%)", 700, 100)]
views2 = [
    {
        "_type": "UMLStateView", "_id": gen_id(), "_parent": {"$ref": diag2_id},
        "subViews": [{"_type": "UMLNameCompartmentView", "_id": gen_id(), "subViews": [{"_type": "LabelView", "_id": gen_id(), "font": "Arial;11;1", "text": sname}], "font": "Arial;11;0"}],
        "font": "Arial;11;0", "left": sx, "top": sy, "width": 180, "height": 55
    }
    for sname, sx, sy in s2_list
]
root.append({
    "_type": "UMLStateMachine", "_id": sm2_id, "_parent": {"$ref": root_model_id}, "name": "Attendance_Standing_State_Machine",
    "regions": [{"_type": "UMLRegion", "_id": reg2_id, "_parent": {"$ref": sm2_id}, "name": "Region",
                 "ownedElements": [{"_type": "UMLStatechartDiagram", "_id": diag2_id, "_parent": {"$ref": reg2_id}, "name": "Fig_5.2.2_Attendance_Standing_State", "ownedViews": views2}]}]
})


# -------------------------------------------------------------
# 7. FIG 5.2.3: CIE MARKS LIFECYCLE STATE MODEL
# -------------------------------------------------------------
sm3_id = gen_id(); reg3_id = gen_id(); diag3_id = gen_id()
s3_list = [("Assessment_Created", 50, 100), ("Marks_Draft_Entry", 240, 100), ("Validated_and_Saved", 430, 100), ("Published_to_Student", 630, 100), ("NBA_Audit_Archived", 840, 100)]
views3 = [
    {
        "_type": "UMLStateView", "_id": gen_id(), "_parent": {"$ref": diag3_id},
        "subViews": [{"_type": "UMLNameCompartmentView", "_id": gen_id(), "subViews": [{"_type": "LabelView", "_id": gen_id(), "font": "Arial;11;1", "text": sname}], "font": "Arial;11;0"}],
        "font": "Arial;11;0", "left": sx, "top": sy, "width": 160, "height": 55
    }
    for sname, sx, sy in s3_list
]
root.append({
    "_type": "UMLStateMachine", "_id": sm3_id, "_parent": {"$ref": root_model_id}, "name": "CIE_Marks_State_Machine",
    "regions": [{"_type": "UMLRegion", "_id": reg3_id, "_parent": {"$ref": sm3_id}, "name": "Region",
                 "ownedElements": [{"_type": "UMLStatechartDiagram", "_id": diag3_id, "_parent": {"$ref": reg3_id}, "name": "Fig_5.2.3_CIE_Marks_Lifecycle_State", "ownedViews": views3}]}]
})


# -------------------------------------------------------------
# 8. FIG 5.2.4: CIRCULAR & ANNOUNCEMENT LIFECYCLE STATE MODEL
# -------------------------------------------------------------
sm4_id = gen_id(); reg4_id = gen_id(); diag4_id = gen_id()
s4_list = [("Notice_Drafted", 60, 100), ("Broadcast_Active", 270, 100), ("Urgent_Alert_Mode", 480, 100), ("Archived_Expired", 700, 100)]
views4 = [
    {
        "_type": "UMLStateView", "_id": gen_id(), "_parent": {"$ref": diag4_id},
        "subViews": [{"_type": "UMLNameCompartmentView", "_id": gen_id(), "subViews": [{"_type": "LabelView", "_id": gen_id(), "font": "Arial;11;1", "text": sname}], "font": "Arial;11;0"}],
        "font": "Arial;11;0", "left": sx, "top": sy, "width": 160, "height": 55
    }
    for sname, sx, sy in s4_list
]
root.append({
    "_type": "UMLStateMachine", "_id": sm4_id, "_parent": {"$ref": root_model_id}, "name": "Circular_Announcement_State_Machine",
    "regions": [{"_type": "UMLRegion", "_id": reg4_id, "_parent": {"$ref": sm4_id}, "name": "Region",
                 "ownedElements": [{"_type": "UMLStatechartDiagram", "_id": diag4_id, "_parent": {"$ref": reg4_id}, "name": "Fig_5.2.4_Circular_Announcement_State", "ownedViews": views4}]}]
})


# Save Updated MDJ
out_mdj = r"D:\MINOR_PROJECT\ISE_Department_Portal.mdj"
with open(out_mdj, "w", encoding="utf-8") as f:
    json.dump(mdj, f, indent=2)

print("Updated StarUML project generated successfully with all 8 Design Report diagrams!")
