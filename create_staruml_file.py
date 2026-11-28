import json
import base64
import uuid

def gen_id():
    # StarUML uses base64-like strings for IDs
    return "AAAAAAG" + base64.b64encode(uuid.uuid4().bytes).decode('ascii').replace('=', '').replace('+', 'A').replace('/', 'B')[:12] + "="

proj_id = gen_id()
root_model_id = gen_id()

# We will create an actual StarUML .mdj project containing diagrams and elements
# 1. Use Case Diagram
# 2. Class Diagram
# 3. Sequence Diagram
# 4. Activity Diagram
# 5. State Machine Diagrams
# 6. Deployment Diagram
# 7. Component Diagram

# Let's generate a well-structured MDJ project file
mdj_project = {
    "_type": "Project",
    "_id": proj_id,
    "name": "ISE Department Portal",
    "ownedElements": [
        {
            "_type": "UMLModel",
            "_id": root_model_id,
            "_parent": {"$ref": proj_id},
            "name": "ISE_Department_Portal_Model",
            "ownedElements": []
        }
    ]
}

root_elements = mdj_project["ownedElements"][0]["ownedElements"]

# ----------------- 1. USE CASE DIAGRAM -----------------
uc_diag_id = gen_id()
actors = ["Guest", "Student", "Faculty", "HOD / Admin"]
use_cases = [
    "View Department Info", "View Faculty Profiles", "View Notices & Events",
    "User Login", "View Attendance", "View CIE Marks", "Download Circulars",
    "Enter CIE Marks", "Mark Attendance", "Upload Circulars", "Manage Student Records",
    "Manage Users", "Approve Circulars", "Generate Reports", "System Configuration"
]

model_actors = {}
for a in actors:
    a_id = gen_id()
    model_actors[a] = a_id
    root_elements.append({
        "_type": "UMLActor",
        "_id": a_id,
        "_parent": {"$ref": root_model_id},
        "name": a
    })

model_ucs = {}
for u in use_cases:
    u_id = gen_id()
    model_ucs[u] = u_id
    root_elements.append({
        "_type": "UMLUseCase",
        "_id": u_id,
        "_parent": {"$ref": root_model_id},
        "name": u
    })

# Add Associations
associations = [
    ("Guest", "View Department Info"),
    ("Guest", "View Faculty Profiles"),
    ("Guest", "View Notices & Events"),
    ("Student", "User Login"),
    ("Student", "View Attendance"),
    ("Student", "View CIE Marks"),
    ("Student", "Download Circulars"),
    ("Faculty", "User Login"),
    ("Faculty", "Enter CIE Marks"),
    ("Faculty", "Mark Attendance"),
    ("Faculty", "Upload Circulars"),
    ("Faculty", "Manage Student Records"),
    ("HOD / Admin", "User Login"),
    ("HOD / Admin", "Manage Users"),
    ("HOD / Admin", "Approve Circulars"),
    ("HOD / Admin", "Generate Reports"),
    ("HOD / Admin", "System Configuration"),
]

for act_name, uc_name in associations:
    assoc_id = gen_id()
    end1_id = gen_id()
    end2_id = gen_id()
    root_elements.append({
        "_type": "UMLAssociation",
        "_id": assoc_id,
        "_parent": {"$ref": model_actors[act_name]},
        "end1": {
            "_type": "UMLAssociationEnd",
            "_id": end1_id,
            "_parent": {"$ref": assoc_id},
            "reference": {"$ref": model_actors[act_name]}
        },
        "end2": {
            "_type": "UMLAssociationEnd",
            "_id": end2_id,
            "_parent": {"$ref": assoc_id},
            "reference": {"$ref": model_ucs[uc_name]}
        }
    })

# Construct UseCaseDiagram view
uc_views = []
# Place Actors on Left & Right
actor_coords = {
    "Guest": (80, 100),
    "Student": (80, 260),
    "Faculty": (80, 440),
    "HOD / Admin": (780, 280)
}

for a_name, (ax, ay) in actor_coords.items():
    v_id = gen_id()
    nc_id = gen_id()
    l1 = gen_id()
    l2 = gen_id()
    uc_views.append({
        "_type": "UMLActorView",
        "_id": v_id,
        "_parent": {"$ref": uc_diag_id},
        "model": {"$ref": model_actors[a_name]},
        "subViews": [
            {
                "_type": "UMLNameCompartmentView",
                "_id": nc_id,
                "_parent": {"$ref": v_id},
                "model": {"$ref": model_actors[a_name]},
                "subViews": [
                    {"_type": "LabelView", "_id": l1, "_parent": {"$ref": nc_id}, "visible": False, "font": "Arial;13;0", "left": ax, "top": ay, "height": 13},
                    {"_type": "LabelView", "_id": l2, "_parent": {"$ref": nc_id}, "font": "Arial;13;1", "left": ax-20, "top": ay+60, "width": 85, "height": 13, "text": a_name}
                ],
                "font": "Arial;13;0",
                "left": ax-20, "top": ay+60, "width": 85, "height": 15
            }
        ],
        "font": "Arial;13;0",
        "left": ax, "top": ay, "width": 45, "height": 60
    })

# Place Use Cases in the center
uc_coords = {
    "View Department Info": (280, 80),
    "View Faculty Profiles": (280, 135),
    "View Notices & Events": (280, 190),
    "User Login": (300, 250),
    "View Attendance": (280, 310),
    "View CIE Marks": (280, 365),
    "Download Circulars": (280, 420),
    "Enter CIE Marks": (490, 290),
    "Mark Attendance": (490, 345),
    "Upload Circulars": (490, 400),
    "Manage Student Records": (490, 455),
    "Manage Users": (520, 100),
    "Approve Circulars": (520, 155),
    "Generate Reports": (520, 210),
    "System Configuration": (520, 520)
}

for u_name, (ux, uy) in uc_coords.items():
    uv_id = gen_id()
    nc_id = gen_id()
    l1 = gen_id()
    l2 = gen_id()
    uc_views.append({
        "_type": "UMLUseCaseView",
        "_id": uv_id,
        "_parent": {"$ref": uc_diag_id},
        "model": {"$ref": model_ucs[u_name]},
        "subViews": [
            {
                "_type": "UMLNameCompartmentView",
                "_id": nc_id,
                "_parent": {"$ref": uv_id},
                "model": {"$ref": model_ucs[u_name]},
                "subViews": [
                    {"_type": "LabelView", "_id": l1, "_parent": {"$ref": nc_id}, "visible": False, "font": "Arial;13;0", "left": ux, "top": uy, "height": 13},
                    {"_type": "LabelView", "_id": l2, "_parent": {"$ref": nc_id}, "font": "Arial;13;1", "left": ux+10, "top": uy+10, "width": 150, "height": 13, "text": u_name}
                ],
                "font": "Arial;13;0",
                "left": ux+5, "top": uy+10, "width": 160, "height": 15
            }
        ],
        "font": "Arial;13;0",
        "left": ux, "top": uy, "width": 170, "height": 40
    })

root_elements.append({
    "_type": "UMLUseCaseDiagram",
    "_id": uc_diag_id,
    "_parent": {"$ref": root_model_id},
    "name": "01_System_Use_Case_Diagram",
    "ownedViews": uc_views
})


# ----------------- 2. CLASS DIAGRAM -----------------
cd_diag_id = gen_id()
classes_data = [
    {
        "name": "User",
        "x": 420, "y": 40, "w": 200, "h": 140,
        "attrs": [("userId", "Long"), ("username", "String"), ("email", "String"), ("password", "String"), ("role", "String"), ("isActive", "Boolean")],
        "ops": [("login()", "Boolean"), ("logout()", "Void")]
    },
    {
        "name": "Faculty",
        "x": 200, "y": 240, "w": 210, "h": 130,
        "attrs": [("facultyId", "Long"), ("name", "String"), ("designation", "String"), ("specialization", "String")],
        "ops": [("uploadCIE()", "Void"), ("markAttendance()", "Void")]
    },
    {
        "name": "Student",
        "x": 640, "y": 240, "w": 200, "h": 130,
        "attrs": [("studentId", "Long"), ("usn", "String"), ("name", "String"), ("semester", "Integer"), ("section", "String")],
        "ops": [("viewAttendance()", "List"), ("viewCIE()", "List")]
    },
    {
        "name": "Course",
        "x": 420, "y": 380, "w": 200, "h": 110,
        "attrs": [("courseId", "Long"), ("courseCode", "String"), ("courseName", "String"), ("semester", "Integer"), ("credits", "Integer")],
        "ops": [("getEnrolledStudents()", "List")]
    },
    {
        "name": "Attendance",
        "x": 160, "y": 550, "w": 180, "h": 100,
        "attrs": [("attendanceId", "Long"), ("date", "Date"), ("status", "String"), ("sessionType", "String")],
        "ops": [("computePercentage()", "Double")]
    },
    {
        "name": "CIEMark",
        "x": 390, "y": 550, "w": 180, "h": 110,
        "attrs": [("markId", "Long"), ("cie1", "Integer"), ("cie2", "Integer"), ("cie3", "Integer"), ("totalMarks", "Integer")],
        "ops": [("calculateTotal()", "Integer")]
    },
    {
        "name": "Circular",
        "x": 620, "y": 550, "w": 180, "h": 100,
        "attrs": [("circularId", "Long"), ("title", "String"), ("fileUrl", "String"), ("publishedDate", "Date")],
        "ops": [("publish()", "Void")]
    },
    {
        "name": "Notice",
        "x": 840, "y": 550, "w": 180, "h": 100,
        "attrs": [("noticeId", "Long"), ("title", "String"), ("description", "String"), ("isPublic", "Boolean")],
        "ops": [("archive()", "Void")]
    }
]

cd_views = []
model_classes = {}

for cinfo in classes_data:
    c_id = gen_id()
    model_classes[cinfo["name"]] = c_id
    
    # Create attributes
    attr_models = []
    for aname, atype in cinfo["attrs"]:
        attr_models.append({
            "_type": "UMLAttribute",
            "_id": gen_id(),
            "name": aname,
            "type": atype
        })
        
    op_models = []
    for oname, oret in cinfo["ops"]:
        op_models.append({
            "_type": "UMLOperation",
            "_id": gen_id(),
            "name": oname
        })
        
    class_obj = {
        "_type": "UMLClass",
        "_id": c_id,
        "_parent": {"$ref": root_model_id},
        "name": cinfo["name"],
        "attributes": attr_models,
        "operations": op_models
    }
    root_elements.append(class_obj)
    
    # Create Class View
    cv_id = gen_id()
    nc_id = gen_id()
    ac_id = gen_id()
    oc_id = gen_id()
    
    cx, cy, cw, ch = cinfo["x"], cinfo["y"], cinfo["w"], cinfo["h"]
    
    cd_views.append({
        "_type": "UMLClassView",
        "_id": cv_id,
        "_parent": {"$ref": cd_diag_id},
        "model": {"$ref": c_id},
        "subViews": [
            {
                "_type": "UMLNameCompartmentView",
                "_id": nc_id,
                "_parent": {"$ref": cv_id},
                "model": {"$ref": c_id},
                "subViews": [
                    {"_type": "LabelView", "_id": gen_id(), "_parent": {"$ref": nc_id}, "visible": False, "font": "Arial;13;0", "left": cx, "top": cy, "height": 13},
                    {"_type": "LabelView", "_id": gen_id(), "_parent": {"$ref": nc_id}, "font": "Arial;13;1", "left": cx+5, "top": cy+5, "width": cw-10, "height": 13, "text": cinfo["name"]}
                ],
                "font": "Arial;13;0", "left": cx, "top": cy, "width": cw, "height": 23
            },
            {
                "_type": "UMLAttributeCompartmentView",
                "_id": ac_id,
                "_parent": {"$ref": cv_id},
                "model": {"$ref": c_id},
                "font": "Arial;13;0", "left": cx, "top": cy+23, "width": cw, "height": 50
            },
            {
                "_type": "UMLOperationCompartmentView",
                "_id": oc_id,
                "_parent": {"$ref": cv_id},
                "model": {"$ref": c_id},
                "font": "Arial;13;0", "left": cx, "top": cy+73, "width": cw, "height": 30
            }
        ],
        "font": "Arial;13;0",
        "left": cx, "top": cy, "width": cw, "height": ch
    })

root_elements.append({
    "_type": "UMLClassDiagram",
    "_id": cd_diag_id,
    "_parent": {"$ref": root_model_id},
    "name": "02_Domain_Class_Diagram",
    "ownedViews": cd_views
})

# ----------------- 3. SEQUENCE DIAGRAM -----------------
collab_id = gen_id()
interaction_id = gen_id()
seq_diag_id = gen_id()

lifeline_names = ["Faculty", "React_UI", "AuthController", "JWTService", "CIEController", "MySQL_DB"]
lifeline_models = {}
for lname in lifeline_names:
    lid = gen_id()
    lifeline_models[lname] = lid

root_elements.append({
    "_type": "UMLCollaboration",
    "_id": collab_id,
    "_parent": {"$ref": root_model_id},
    "name": "Portal_Collaborations",
    "ownedElements": [
        {
            "_type": "UMLInteraction",
            "_id": interaction_id,
            "_parent": {"$ref": collab_id},
            "name": "Login_and_CIE_Flow",
            "participants": [
                {"_type": "UMLLifeline", "_id": lid, "_parent": {"$ref": interaction_id}, "name": lname}
                for lname, lid in lifeline_models.items()
            ],
            "ownedElements": [
                {
                    "_type": "UMLSequenceDiagram",
                    "_id": seq_diag_id,
                    "_parent": {"$ref": interaction_id},
                    "name": "03_Sequence_Login_and_CIE",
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
                                    "_parent": {"$ref": lid},
                                    "model": {"$ref": lid},
                                    "subViews": [
                                        {"_type": "LabelView", "_id": gen_id(), "visible": False, "font": "Arial;13;0"},
                                        {"_type": "LabelView", "_id": gen_id(), "font": "Arial;13;1", "text": lname}
                                    ],
                                    "font": "Arial;13;0"
                                }
                            ],
                            "font": "Arial;13;0",
                            "left": 60 + idx * 160,
                            "top": 50,
                            "width": 120,
                            "height": 550
                        }
                        for idx, (lname, lid) in enumerate(lifeline_models.items())
                    ]
                }
            ]
        }
    ]
})

# ----------------- 4. ACTIVITY DIAGRAM -----------------
act_pkg_id = gen_id()
activity_model_id = gen_id()
act_diag_id = gen_id()

act_steps = [
    ("Initial", 350, 40),
    ("Visit Department Portal", 280, 100),
    ("Browse Public Showcase", 280, 170),
    ("User Authentication (Login)", 280, 240),
    ("Load Role-Based Dashboard", 280, 310),
    ("Manage CIE / Attendance Records", 270, 380),
    ("Validate & Commit to Database", 275, 450),
    ("Publish Live Status & Circulars", 275, 520),
    ("Final State", 350, 590)
]

act_views = []
for name, ax, ay in act_steps:
    act_node_id = gen_id()
    if name == "Initial":
        act_views.append({
            "_type": "UMLControlNodeView",
            "_id": gen_id(),
            "_parent": {"$ref": act_diag_id},
            "font": "Arial;13;0", "left": ax, "top": ay, "width": 20, "height": 20
        })
    elif name == "Final State":
        act_views.append({
            "_type": "UMLControlNodeView",
            "_id": gen_id(),
            "_parent": {"$ref": act_diag_id},
            "font": "Arial;13;0", "left": ax, "top": ay, "width": 24, "height": 24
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
                        {"_type": "LabelView", "_id": gen_id(), "font": "Arial;13;1", "text": name}
                    ],
                    "font": "Arial;13;0"
                }
            ],
            "font": "Arial;13;0", "left": ax, "top": ay, "width": 200, "height": 45
        })

root_elements.append({
    "_type": "UMLActivity",
    "_id": activity_model_id,
    "_parent": {"$ref": root_model_id},
    "name": "Portal_Activity_Flow",
    "ownedElements": [
        {
            "_type": "UMLActivityDiagram",
            "_id": act_diag_id,
            "_parent": {"$ref": activity_model_id},
            "name": "04_Activity_Process_Flow",
            "ownedViews": act_views
        }
    ]
})

# ----------------- 5. STATE MACHINE DIAGRAM -----------------
sm_id = gen_id()
sm_region_id = gen_id()
sm_diag_id = gen_id()

sm_states = ["Unauthenticated", "Authenticating", "Authenticated_Session", "Access_Granted", "Session_Expired"]
sm_views = []
for idx, sname in enumerate(sm_states):
    sm_views.append({
        "_type": "UMLStateView",
        "_id": gen_id(),
        "_parent": {"$ref": sm_diag_id},
        "subViews": [
            {
                "_type": "UMLNameCompartmentView",
                "_id": gen_id(),
                "subViews": [
                    {"_type": "LabelView", "_id": gen_id(), "font": "Arial;13;1", "text": sname}
                ],
                "font": "Arial;13;0"
            }
        ],
        "font": "Arial;13;0",
        "left": 100 + idx * 160,
        "top": 120,
        "width": 140,
        "height": 55
    })

root_elements.append({
    "_type": "UMLStateMachine",
    "_id": sm_id,
    "_parent": {"$ref": root_model_id},
    "name": "Auth_State_Machine",
    "regions": [
        {
            "_type": "UMLRegion",
            "_id": sm_region_id,
            "_parent": {"$ref": sm_id},
            "name": "AuthRegion",
            "ownedElements": [
                {
                    "_type": "UMLStatechartDiagram",
                    "_id": sm_diag_id,
                    "_parent": {"$ref": sm_region_id},
                    "name": "05_Statechart_Authentication",
                    "ownedViews": sm_views
                }
            ]
        }
    ]
})

# ----------------- 6. DEPLOYMENT DIAGRAM -----------------
dep_diag_id = gen_id()
dep_nodes = [
    ("Client Browser Tier (Chrome / Edge)", 60, 100, 240, 160),
    ("Web & App Server (Spring Boot 3.3 / Java 17)", 380, 100, 280, 160),
    ("Database Server (MySQL 8.0 / Port 3306)", 740, 100, 240, 160)
]
dep_views = []
for nname, nx, ny, nw, nh in dep_nodes:
    node_id = gen_id()
    root_elements.append({
        "_type": "UMLNode",
        "_id": node_id,
        "_parent": {"$ref": root_model_id},
        "name": nname
    })
    dep_views.append({
        "_type": "UMLNodeView",
        "_id": gen_id(),
        "_parent": {"$ref": dep_diag_id},
        "model": {"$ref": node_id},
        "subViews": [
            {
                "_type": "UMLNameCompartmentView",
                "_id": gen_id(),
                "model": {"$ref": node_id},
                "subViews": [
                    {"_type": "LabelView", "_id": gen_id(), "visible": False, "font": "Arial;13;0"},
                    {"_type": "LabelView", "_id": gen_id(), "font": "Arial;13;1", "text": nname}
                ],
                "font": "Arial;13;0"
            }
        ],
        "font": "Arial;13;0", "left": nx, "top": ny, "width": nw, "height": nh
    })

root_elements.append({
    "_type": "UMLDeploymentDiagram",
    "_id": dep_diag_id,
    "_parent": {"$ref": root_model_id},
    "name": "06_Deployment_Infrastructure",
    "ownedViews": dep_views
})

# ----------------- 7. COMPONENT DIAGRAM -----------------
comp_diag_id = gen_id()
comps = [
    ("React_Frontend_Client", 80, 120, 200, 80),
    ("Spring_Boot_REST_APIs", 380, 120, 220, 80),
    ("MySQL_Database_Storage", 700, 120, 220, 80)
]
comp_views = []
for cname, cx, cy, cw, ch in comps:
    cid = gen_id()
    root_elements.append({
        "_type": "UMLComponent",
        "_id": cid,
        "_parent": {"$ref": root_model_id},
        "name": cname
    })
    comp_views.append({
        "_type": "UMLComponentView",
        "_id": gen_id(),
        "_parent": {"$ref": comp_diag_id},
        "model": {"$ref": cid},
        "subViews": [
            {
                "_type": "UMLNameCompartmentView",
                "_id": gen_id(),
                "model": {"$ref": cid},
                "subViews": [
                    {"_type": "LabelView", "_id": gen_id(), "visible": False, "font": "Arial;13;0"},
                    {"_type": "LabelView", "_id": gen_id(), "font": "Arial;13;1", "text": cname}
                ],
                "font": "Arial;13;0"
            }
        ],
        "font": "Arial;13;0", "left": cx, "top": cy, "width": cw, "height": ch
    })

root_elements.append({
    "_type": "UMLComponentDiagram",
    "_id": comp_diag_id,
    "_parent": {"$ref": root_model_id},
    "name": "07_Component_Architecture",
    "ownedViews": comp_views
})

# Save MDJ File
out_path = r"D:\MINOR_PROJECT\ISE_Department_Portal.mdj"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(mdj_project, f, indent=2)

print(f"StarUML project created successfully at: {out_path}")
