import re
from datetime import date, time
import streamlit as st

# =========================================================
# BRIEFREADY | AMIGO
# =========================================================

st.set_page_config(
    page_title="BriefReady | Project Clarity",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- SESSION STATE ----------------

DEFAULTS = {
    "theme": "Light",
    "page": 0,
    "project_name": "",
    "department": "",
    "category": "",
    "objective": "",
    "audience": [],
    "platform": [],
    "features": [],
    "deliverables": [],
    "technologies": [],
    "design_style": "",
    "priority": "",
    "budget": "",
    "has_start": False,
    "start_date": date.today(),
    "has_deadline": False,
    "deadline": date.today(),
    "has_meeting_time": False,
    "meeting_time": time(10, 0),
    "original_request": "",
    "analysis": None,
    "edited_brief": ""
}

for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ---------------- OPTIONS ----------------

DEPARTMENTS = [
    "Information Technology", "Computer Science", "Artificial Intelligence",
    "Data Science", "Business", "Marketing", "Education", "Healthcare",
    "Finance", "Engineering", "Other"
]

CATEGORIES = [
    "Website Development", "Mobile Application", "Web Application",
    "E-commerce", "AI / Automation", "Data Analytics", "Business Solution",
    "Portfolio / Personal Brand", "Other"
]

AUDIENCES = [
    "Students", "Teachers", "Customers", "Employees",
    "Business Owners", "Administrators", "General Public",
    "Government Departments", "Other"
]

PLATFORMS = [
    "Website", "Android", "iOS", "Desktop",
    "Cloud Platform", "Cross-platform"
]

FEATURES = [
    "User Registration", "Login", "User Dashboard",
    "Admin Dashboard", "Search", "Filters",
    "Payment Gateway", "Notifications", "Reports",
    "Analytics", "File Upload", "Chat Support",
    "Booking System", "Product Catalogue",
    "Location Tracking", "User Profile",
    "Role-based Access", "Data Export",
    "AI Recommendations", "Multilingual Support",
    "Mobile Responsive Design", "Other"
]

DELIVERABLES = [
    "Complete Website", "Mobile Application", "Web Application",
    "Admin Panel", "Database", "API Integration",
    "Source Code", "UI/UX Design", "Technical Documentation",
    "User Manual", "Testing Report", "Deployment"
]

TECHNOLOGIES = [
    "Python", "Java", "JavaScript", "HTML", "CSS", "React",
    "Streamlit", "Node.js", "MySQL", "MongoDB", "Firebase",
    "Cloud Hosting", "REST API", "Other"
]

DESIGN_STYLES = [
    "Minimal and Clean", "Modern and Professional",
    "Corporate", "Creative", "Not Decided"
]

PRIORITIES = ["Low", "Medium", "High", "Urgent"]

BUDGETS = [
    "Not decided", "Below ₹5,000", "₹5,000 – ₹10,000",
    "₹10,000 – ₹25,000", "₹25,000 – ₹50,000",
    "₹50,000 – ₹1,00,000", "Above ₹1,00,000"
]

# ---------------- THEME ----------------

dark = st.session_state.theme == "Dark"

if dark:
    BG = "#101722"
    SIDEBAR = "#151f2d"
    CARD = "#1a2635"
    TEXT = "#edf3fa"
    MUTED = "#a5b3c4"
    BORDER = "#2b394b"
    ACCENT = "#38c6bd"
    ACCENT_DARK = "#123d42"
    INPUT = "#202d3d"
else:
    BG = "#f5f7fb"
    SIDEBAR = "#ffffff"
    CARD = "#ffffff"
    TEXT = "#17253b"
    MUTED = "#64748b"
    BORDER = "#e4e9f0"
    ACCENT = "#087e8b"
    ACCENT_DARK = "#e5f4f4"
    INPUT = "#ffffff"

css = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {{
    color-scheme: {"dark" if dark else "light"};
}}

html, body, [class*="css"] {{
    font-family: Inter, sans-serif !important;
}}

.stApp {{
    background: {BG};
    color: {TEXT};
}}

[data-testid="stHeader"] {{
    background: transparent;
}}

[data-testid="stSidebar"] {{
    background: {SIDEBAR};
    border-right: 1px solid {BORDER};
}}

[data-testid="stSidebar"] * {{
    color: {TEXT};
}}

.block-container {{
    max-width: 1180px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}}

h1, h2, h3, h4, p, label, li {{
    color: {TEXT};
}}

.hero {{
    background: linear-gradient(120deg, #10243b 0%, #16465a 55%, #087e8b 100%);
    border-radius: 22px;
    padding: 32px 34px;
    margin-bottom: 25px;
    box-shadow: 0 12px 35px rgba(0,0,0,0.10);
}}

.hero h1 {{
    color: #ffffff !important;
    font-size: 39px;
    font-weight: 800;
    margin: 0;
    letter-spacing: -1.5px;
}}

.hero p {{
    color: #d8e9f3 !important;
    margin: 7px 0 0 0;
    font-size: 15px;
}}

.eyebrow {{
    color: #72ded5 !important;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 9px;
}}

.card {{
    background: {CARD};
    border: 1px solid {BORDER};
    border-radius: 17px;
    padding: 21px;
    margin-bottom: 14px;
}}

.card-title {{
    font-size: 16px;
    font-weight: 700;
    color: {TEXT};
    margin-bottom: 7px;
}}

.muted {{
    color: {MUTED} !important;
    font-size: 13px;
}}

.metric {{
    background: {CARD};
    border: 1px solid {BORDER};
    border-radius: 15px;
    padding: 19px 12px;
    text-align: center;
}}

.metric-number {{
    color: {ACCENT};
    font-size: 30px;
    font-weight: 800;
}}

.metric-label {{
    color: {MUTED};
    font-size: 12px;
    font-weight: 600;
}}

.section-label {{
    color: {ACCENT} !important;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.5px;
}}

div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea,
div[data-testid="stSelectbox"] div[data-baseweb="select"],
div[data-testid="stMultiSelect"] div[data-baseweb="select"] {{
    background-color: {INPUT} !important;
    color: {TEXT} !important;
    border-color: {BORDER} !important;
    border-radius: 10px !important;
}}

div[data-testid="stDateInput"] input,
div[data-testid="stTimeInput"] input {{
    background: {INPUT} !important;
    color: {TEXT} !important;
    border-color: {BORDER} !important;
}}

.stButton > button,
.stDownloadButton > button {{
    border-radius: 10px;
    min-height: 43px;
    font-weight: 650;
    border: 1px solid {BORDER};
}}

.stButton > button[kind="primary"] {{
    background: {ACCENT};
    color: #ffffff;
    border: none;
}}

.stButton > button:hover {{
    border-color: {ACCENT};
}}

div[data-testid="stProgress"] > div > div {{
    background: {ACCENT};
}}

[data-testid="stAlert"] {{
    border-radius: 12px;
}}

hr {{
    border-color: {BORDER};
}}

footer {{
    visibility: hidden;
}}
</style>
"""

st.markdown(css, unsafe_allow_html=True)

# ---------------- WORKFLOW ----------------

PAGES = [
    "Overview",
    "Project Details",
    "Requirement Analysis",
    "Client Questions",
    "Final Brief"
]

def next_page():
    st.session_state.page = min(st.session_state.page + 1, 4)

def previous_page():
    st.session_state.page = max(st.session_state.page - 1, 0)

# ---------------- ANALYSIS ENGINE ----------------

VAGUE_WORDS = [
    "modern", "quickly", "fast", "soon", "asap",
    "user-friendly", "easy", "simple", "attractive",
    "beautiful", "advanced", "best", "good",
    "efficient", "high quality", "affordable",
    "scalable", "secure", "responsive", "professional"
]

def analyse_project(details):
    unclear = []
    confirmed = []
    missing = []

    fields = {
        "Project name": details["project_name"],
        "Department": details["department"],
        "Project category": details["category"],
        "Project objective": details["objective"],
        "Target audience": details["audience"],
        "Platform": details["platform"],
        "Required features": details["features"],
        "Deliverables": details["deliverables"],
        "Preferred technologies": details["technologies"],
        "Design preference": details["design_style"],
        "Priority": details["priority"],
        "Budget": details["budget"]
    }

    for name, value in fields.items():
        if value:
            confirmed.append({"field": name, "value": value})
        else:
            missing.append(name)

    if details["has_start"]:
        confirmed.append({"field": "Start date", "value": str(details["start_date"])})
    else:
        missing.append("Start date")

    if details["has_deadline"]:
        confirmed.append({"field": "Deadline", "value": str(details["deadline"])})
    else:
        missing.append("Deadline")

    if details["has_meeting_time"]:
        confirmed.append({
            "field": "Preferred meeting time",
            "value": details["meeting_time"].strftime("%I:%M %p")
        })

    original = details["original_request"].strip()
    sentences = re.split(r'(?<=[.!?])\s+|\n+', original)

    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue
        lower = sentence.lower()
        matches = [w for w in VAGUE_WORDS if w in lower]
        if matches:
            unclear.append({
                "text": sentence,
                "reason": "Vague wording detected: " + ", ".join(matches)
            })

    question_map = {
        "Department": "Which department or business unit owns this project?",
        "Project category": "What type of project should be delivered?",
        "Project objective": "What specific problem should the project solve?",
        "Target audience": "Who are the main users of this project?",
        "Platform": "Which platforms must the solution support?",
        "Required features": "Which features are essential for the first release?",
        "Deliverables": "What exact deliverables must be handed over?",
        "Preferred technologies": "Are there any mandatory technologies or tools?",
        "Design preference": "Do you have a preferred design style or brand guide?",
        "Priority": "How urgent is this project?",
        "Budget": "What is the approved or expected project budget?",
        "Start date": "When should the project work begin?",
        "Deadline": "What is the final expected delivery date?"
    }

    questions = [question_map[item] for item in missing if item in question_map]

    for item in unclear:
        questions.append(
            "What exact meaning or measurable expectation is intended by: " + item["text"]
        )

    if not original:
        questions.append("Can the client provide the original project request or background?")

    return {
        "confirmed": confirmed,
        "unclear": unclear,
        "missing": missing,
        "questions": questions
    }

# ---------------- BRIEF GENERATOR ----------------

def generate_brief(details, analysis):
    lines = [
        "# BRIEFREADY | PROJECT BRIEF",
        "",
        "Prepared by BriefReady | AMIGO",
        "",
        "## 1. Project Overview",
        f"Project name: {details['project_name'] or 'Not provided'}",
        f"Department: {details['department'] or 'Not provided'}",
        f"Category: {details['category'] or 'Not provided'}",
        f"Objective: {details['objective'] or 'Not provided'}",
        "",
        "## 2. Project Audience and Platform",
        "Target audience: " + (", ".join(details["audience"]) or "Not provided"),
        "Platforms: " + (", ".join(details["platform"]) or "Not provided"),
        "",
        "## 3. Functional Requirements",
    ]

    if details["features"]:
        lines.extend(["- " + x for x in details["features"]])
    else:
        lines.append("- Not provided")

    lines += [
        "",
        "## 4. Deliverables",
    ]
    if details["deliverables"]:
        lines.extend(["- " + x for x in details["deliverables"]])
    else:
        lines.append("- Not provided")

    lines += [
        "",
        "## 5. Technology and Design",
        "Technologies: " + (", ".join(details["technologies"]) or "Not provided"),
        "Design preference: " + (details["design_style"] or "Not provided"),
        "",
        "## 6. Timeline and Budget",
        "Start date: " + (str(details["start_date"]) if details["has_start"] else "Not provided"),
        "Deadline: " + (str(details["deadline"]) if details["has_deadline"] else "Not provided"),
        "Preferred meeting time: " + (
            details["meeting_time"].strftime("%I:%M %p")
            if details["has_meeting_time"] else "Not provided"
        ),
        "Priority: " + (details["priority"] or "Not provided"),
        "Budget: " + (details["budget"] or "Not provided"),
        "",
        "## 7. Original Client Request",
        details["original_request"] or "Not provided",
        "",
        "## 8. Confirmed Information"
    ]

    for item in analysis["confirmed"]:
        value = item["value"]
        if isinstance(value, list):
            value = ", ".join(value)
        lines.append(f"- {item['field']}: {value}")

    if not analysis["confirmed"]:
        lines.append("- No structured information confirmed.")

    lines += ["", "## 9. Unclear Requirements"]
    for item in analysis["unclear"]:
        lines.append("- " + item["text"])
        lines.append("  - " + item["reason"])
    if not analysis["unclear"]:
        lines.append("- No recognised vague wording detected.")

    lines += ["", "## 10. Missing Information"]
    for item in analysis["missing"]:
        lines.append("- " + item)
    if not analysis["missing"]:
        lines.append("- No missing structured fields detected.")

    lines
