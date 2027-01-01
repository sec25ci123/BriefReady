
import re
from datetime import date, time
import html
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
    "Information Technology",
    "Computer Science",
    "Artificial Intelligence",
    "Data Science",
    "Business",
    "Marketing",
    "Education",
    "Healthcare",
    "Finance",
    "Engineering",
    "Other"
]

CATEGORIES = [
    "Website Development",
    "Mobile Application",
    "Web Application",
    "E-commerce",
    "AI / Automation",
    "Data Analytics",
    "Business Solution",
    "Portfolio / Personal Brand",
    "Other"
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
    "Complete Website", "Mobile Application",
    "Web Application", "Admin Panel",
    "Database", "API Integration",
    "Source Code", "UI/UX Design",
    "Technical Documentation", "User Manual",
    "Testing Report", "Deployment"
]

TECHNOLOGIES = [
    "Python", "Java", "JavaScript", "HTML",
    "CSS", "React", "Streamlit", "Node.js",
    "MySQL", "MongoDB", "Firebase",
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

st.markdown(f"""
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

.step-pill {{
    background: {ACCENT_DARK};
    border: 1px solid {BORDER};
    color: {ACCENT} !important;
    padding: 10px 13px;
    border-radius: 10px;
    font-size: 12px;
    font-weight: 700;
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
""", unsafe_allow_html=True)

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

def safe_text(value):
    return html.escape(str(value))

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

    # Explicit structured fields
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
            confirmed.append({
                "field": name,
                "value": value
            })
        else:
            missing.append(name)

    if details["has_start"]:
        confirmed.append({
            "field": "Start date",
            "value": str(details["start_date"])
        })
    else:
        missing.append("Start date")

    if details["has_deadline"]:
        confirmed.append({
            "field": "Deadline",
            "value": str(details["deadline"])
        })
    else:
        missing.append("Deadline")

    if details["has_meeting_time"]:
        confirmed.append({
            "field": "Preferred meeting time",
            "value": details["meeting_time"].strftime("%I:%M %p")
        })

    # Original client text: retain evidence and detect vague wording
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

    # Generate targeted clarification questions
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

    questions = [
        question_map[item]
        for item in missing
        if item in question_map
    ]

    for item in unclear:
        questions.append(
            "What exact meaning or measurable expectation is intended by: "
            + item["text"]
        )

    if not original:
        questions.append(
            "Can the client provide the original project request or background?"
        )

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
        "Target audience: " + (
            ", ".join(details["audience"]) or "Not provided"
        ),
        "Platforms: " + (
            ", ".join(details["platform"]) or "Not provided"
        ),
        "",
        "## 3. Functional Requirements",
        *[
            "- " + x for x in details["features"]
        ],
        "",
        "## 4. Deliverables",
        *[
            "- " + x for x in details["deliverables"]
        ],
        "",
        "## 5. Technology and Design",
        "Technologies: " + (
            ", ".join(details["technologies"]) or "Not provided"
        ),
        "Design preference: " + (
            details["design_style"] or "Not provided"
        ),
        "",
        "## 6. Timeline and Budget",
        "Start date: " + (
            str(details["start_date"])
            if details["has_start"] else "Not provided"
        ),
        "Deadline: " + (
            str(details["deadline"])
            if details["has_deadline"] else "Not provided"
        ),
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

    lines += ["", "## 11. Questions for Client"]

    for i, question in enumerate(analysis["questions"], 1):
        lines.append(f"{i}. {question}")

    lines += [
        "",
        "## 12. Approval Checklist",
        "- [ ] Project scope reviewed",
        "- [ ] Requirements confirmed by client",
        "- [ ] Timeline approved",
        "- [ ] Budget approved",
        "- [ ] Deliverables approved",
        "",
        "---",
        "Generated using BriefReady | AMIGO",
        "Review all details with the client before project approval."
    ]

    return "\n".join(lines)

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.markdown("## 📋 BriefReady")
    st.caption("PROJECT REQUIREMENT INTELLIGENCE")
    st.divider()

    st.markdown("### Appearance")

    selected_theme = st.radio(
        "Theme",
        ["Light", "Dark"],
        index=0 if st.session_state.theme == "Light" else 1,
        horizontal=True,
        label_visibility="collapsed",
        key="theme_selector"
    )

    if selected_theme != st.session_state.theme:
        st.session_state.theme = selected_theme
        st.rerun()

    st.divider()
    st.markdown("### Project workflow")

    for i, name in enumerate(PAGES):
        if i == st.session_state.page:
            st.markdown(
                f"**🟢 {i + 1}. {name}**"
            )
        elif i < st.session_state.page:
            st.markdown(f"✓ {i + 1}. {name}")
        else:
            st.markdown(f"○ {i + 1}. {name}")

    st.divider()
    st.caption("AMIGO")
    st.caption("Developed by Praveen A")

# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <div class="eyebrow">PROJECT CLARITY WORKSPACE</div>
    <h1>BriefReady.</h1>
    <p>Turn project requests into clear, structured and actionable briefs.</p>
    <p>Capture requirements. Identify gaps. Move forward with confidence.</p>
</div>
""", unsafe_allow_html=True)

page = st.session_state.page

st.progress(
    (page + 1) / len(PAGES),
    text=f"STEP {page + 1} OF {len(PAGES)}  •  {PAGES[page]}"
)

# =========================================================
# PAGE 1: OVERVIEW
# =========================================================

if page == 0:
    st.markdown('<div class="section-label">WELCOME</div>', unsafe_allow_html=True)
    st.title("Start with clarity.")

    st.write(
        "BriefReady helps clients and project teams turn incomplete "
        "ideas into structured project requirements."
    )

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="metric">
            <div class="metric-number">01</div>
            <div class="metric-label">CAPTURE DETAILS</div>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="metric">
            <div class="metric-number">02</div>
            <div class="metric-label">IDENTIFY GAPS</div>
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="metric">
            <div class="metric-number">03</div>
            <div class="metric-label">GENERATE BRIEF</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    st.markdown("""
    <div class="card">
        <div class="card-title">A simpler way to define a project</div>
        <p class="muted">
        Customers can select suggested options and keywords instead
        of writing lengthy project descriptions. BriefReady organises
        the information and highlights what still needs clarification.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.info("Five guided steps. No lengthy forms or complicated workflow.")

    if st.button("Create a Project Brief →", type="primary", use_container_width=True):
        next_page()
        st.rerun()

# =========================================================
# PAGE 2: PROJECT DETAILS
# =========================================================

elif page == 1:
    st.markdown('<div class="section-label">STEP 02 / PROJECT INTAKE</div>', unsafe_allow_html=True)
    st.title("Tell us about your project")
    st.caption("Select the options that best describe your project. Most fields require only a few clicks.")

    with st.form("project_details_form"):

        st.subheader("01. Basic information")

        project_name = st.text_input(
            "Project name *",
            value=st.session_state.project_name,
            placeholder="Example: Smart Business Website"
        )

        col1, col2 = st.columns(2)

        with col1:
            department = st.selectbox(
                "Department *",
                [""] + DEPARTMENTS,
                index=([""] + DEPARTMENTS).index(st.session_state.department)
                if st.session_state.department in DEPARTMENTS else 0
            )

        with col2:
            category = st.selectbox(
                "Project category *",
                [""] + CATEGORIES,
                index=([""] + CATEGORIES).index(st.session_state.category)
                if st.session_state.category in CATEGORIES else 0
            )

        objective = st.text_input(
            "Main project objective",
            value=st.session_state.objective,
            placeholder="Example: Help customers find and purchase products"
        )

        st.divider()
        st.subheader("02. Users and platforms")

        audience = st.multiselect(
            "Who will use this project?",
            AUDIENCES,
            default=st.session_state.audience,
            placeholder="Select target users"
        )

        platform = st.multiselect(
            "Where should it work?",
            PLATFORMS,
            default=st.session_state.platform,
            placeholder="Select platforms"
        )

        st.divider()
        st.subheader("03. Select required features")

        st.caption("Choose keywords. You can select mult
