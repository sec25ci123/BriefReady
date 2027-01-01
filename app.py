import streamlit as st
import re
import html
from datetime import date, time
from io import BytesIO

# =====================================================
# BRIEFREADY | AMIGO
# =====================================================

st.set_page_config(
    page_title="BriefReady | AMIGO",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# SESSION STATE
# =====================================================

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
    "clarification_answers": {},
    "edited_brief": ""
}

for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = value

# =====================================================
# WORKFLOW
# =====================================================

PAGES = [
    "Overview",
    "Project Details",
    "Requirement Analysis",
    "Client Questions",
    "Final Brief"
]

def go_to(number):
    st.session_state.page = number
    st.rerun()

def safe_text(value):
    return html.escape(str(value))

# =====================================================
# SUGGESTED OPTIONS
# =====================================================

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
    "Human Resources",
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
    "Enterprise Software",
    "Other"
]

AUDIENCES = [
    "Students",
    "Teachers",
    "Customers",
    "Employees",
    "Business Owners",
    "Administrators",
    "General Public",
    "Government Departments",
    "Other"
]

PLATFORMS = [
    "Website",
    "Android",
    "iOS",
    "Desktop",
    "Cloud Platform",
    "Cross-platform"
]

FEATURES = [
    "User Registration",
    "Login",
    "User Dashboard",
    "Admin Dashboard",
    "Search",
    "Filters",
    "Payment Gateway",
    "Notifications",
    "Reports",
    "Analytics",
    "File Upload",
    "Chat Support",
    "Booking System",
    "Product Catalogue",
    "Location Tracking",
    "User Profile",
    "Role-based Access",
    "Data Export",
    "AI Recommendations",
    "Multilingual Support",
    "Mobile Responsive Design",
    "Other"
]

DELIVERABLES = [
    "Complete Website",
    "Mobile Application",
    "Web Application",
    "Admin Panel",
    "Database",
    "API Integration",
    "Source Code",
    "UI/UX Design",
    "Technical Documentation",
    "User Manual",
    "Testing Report",
    "Deployment"
]

TECHNOLOGIES = [
    "Python",
    "Java",
    "JavaScript",
    "HTML",
    "CSS",
    "React",
    "Streamlit",
    "Node.js",
    "MySQL",
    "MongoDB",
    "Firebase",
    "Cloud Hosting",
    "REST API",
    "Other"
]

DESIGN_STYLES = [
    "Minimal and Clean",
    "Modern and Professional",
    "Corporate",
    "Creative",
    "Not Decided"
]

PRIORITIES = [
    "Low",
    "Medium",
    "High",
    "Urgent"
]

BUDGETS = [
    "Not decided",
    "Below ₹5,000",
    "₹5,000 – ₹10,000",
    "₹10,000 – ₹25,000",
    "₹25,000 – ₹50,000",
    "₹50,000 – ₹1,00,000",
    "Above ₹1,00,000"
]

VAGUE_WORDS = [
    "modern",
    "quickly",
    "fast",
    "soon",
    "asap",
    "user-friendly",
    "easy",
    "simple",
    "attractive",
    "beautiful",
    "advanced",
    "best",
    "good",
    "efficient",
    "high quality",
    "affordable",
    "scalable",
    "secure",
    "responsive",
    "professional"
]

# =====================================================
# PROFESSIONAL THEME ENGINE
# =====================================================

dark = st.session_state.theme == "Dark"

if dark:
    BG = "#101820"
    SIDEBAR = "#17232e"
    CARD = "#1c2a37"
    TEXT = "#edf4f8"
    MUTED = "#a7b7c5"
    BORDER = "#30414f"
    ACCENT = "#36c9bd"
    INPUT = "#243442"
else:
    BG = "#f4f7fb"
    SIDEBAR = "#ffffff"
    CARD = "#ffffff"
    TEXT = "#17253b"
    MUTED = "#66768a"
    BORDER = "#e2e8f0"
    ACCENT = "#087e8b"
    INPUT = "#ffffff"

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {{
    font-family: 'Inter', sans-serif !important;
}}

.stApp {{
    background: {BG};
    color: {TEXT};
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

h1, h2, h3, h4, p, label {{
    color: {TEXT};
}}

.hero {{
    background: linear-gradient(
        120deg,
        #10243b,
        #16465a,
        #087e8b
    );
    border-radius: 22px;
    padding: 35px;
    margin-bottom: 25px;
    box-shadow: 0 12px 35px rgba(0,0,0,0.10);
}}

.hero h1 {{
    color: #ffffff !important;
    font-size: 42px;
    font-weight: 800;
    margin: 0;
    letter-spacing: -1.5px;
}}

.hero p {{
    color: #d8e9f3 !important;
    font-size: 15px;
    margin-top: 8px;
}}

.eyebrow {{
    color: #72ded5 !important;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 10px;
}}

.card, .metric {{
    background: {CARD};
    border: 1px solid {BORDER};
    border-radius: 17px;
    padding: 22px;
    margin-bottom: 15px;
}}

.card-title {{
    font-size: 16px;
    font-weight: 750;
    color: {TEXT};
    margin-bottom: 8px;
}}

.muted {{
    color: {MUTED} !important;
    font-size: 13px;
}}

.metric {{
    text-align: center;
}}

.metric-number {{
    color: {ACCENT};
    font-size: 30px;
    font-weight: 800;
}}

.metric-label {{
    color: {MUTED};
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
}}

.section-label {{
    color: {ACCENT} !important;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.5px;
    margin-bottom: 8px;
}}

div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea,
div[data-testid="stSelectbox"] div[data-baseweb="select"],
div[data-testid="stMultiSelect"] div[data-baseweb="select"],
div[data-testid="stDateInput"] input,
div[data-testid="stTimeInput"] input {{
    background: {INPUT} !important;
    color: {TEXT} !important;
    border-color: {BORDER} !important;
    border-radius: 10px !important;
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

# =====================================================
# MAIN HEADER
# =====================================================

st.markdown("""
<div class="hero">
    <div class="eyebrow">PROJECT CLARITY WORKSPACE</div>
    <h1>BriefReady.</h1>
    <p>
        Turn project requests into clear,
        structured and actionable briefs.
    </p>
    <p>
        Capture requirements. Identify gaps.
        Move forward with confidence.
    </p>
</div>
""", unsafe_allow_html=True)
# =====================================================
# PROJECT DATA FUNCTIONS
# =====================================================

def get_project_details():
    keys = [
        "project_name",
        "department",
        "category",
        "objective",
        "audience",
        "platform",
        "features",
        "deliverables",
        "technologies",
        "design_style",
        "priority",
        "budget",
        "has_start",
        "start_date",
        "has_deadline",
        "deadline",
        "has_meeting_time",
        "meeting_time",
        "original_request"
    ]

    return {
        key: st.session_state.get(key)
        for key in keys
    }


# =====================================================
# REQUIREMENT INTELLIGENCE ENGINE
# =====================================================

def analyse_project(details):

    confirmed = []
    missing = []
    unclear = []
    conflicts = []

    fields = {
        "Project name": details["project_name"],
        "Department": details["department"],
        "Project category": details["category"],
        "Main objective": details["objective"],
        "Target audience": details["audience"],
        "Platforms": details["platform"],
        "Required features": details["features"],
        "Expected deliverables": details["deliverables"],
        "Technologies": details["technologies"],
        "Design style": details["design_style"],
        "Priority": details["priority"],
        "Budget": details["budget"]
    }

    for name, value in fields.items():
        if value:
            confirmed.append(f"{name}: {value}")
        else:
            missing.append(name)

    if details["has_start"]:
        confirmed.append(
            f"Start date: {details['start_date']}"
        )
    else:
        missing.append("Project start date")

    if details["has_deadline"]:
        confirmed.append(
            f"Deadline: {details['deadline']}"
        )
    else:
        missing.append("Project deadline")

    if details["has_meeting_time"]:
        confirmed.append(
            f"Meeting time: {details['meeting_time']}"
        )
    else:
        missing.append("Client meeting time")

    if (
        details["has_start"]
        and details["has_deadline"]
        and details["deadline"] < details["start_date"]
    ):
        conflicts.append(
            "The deadline is earlier than the start date."
        )

    request = details["original_request"].lower()

    for word in VAGUE_WORDS:
        if re.search(
            r"\b" + re.escape(word) + r"\b",
            request
        ):
            unclear.append(word)

    question_map = {
        "Project name":
            "What is the official project name?",

        "Department":
            "Which department owns this project?",

        "Project category":
            "What type of project is required?",

        "Main objective":
            "What is the primary outcome this project must achieve?",

        "Target audience":
            "Who are the main users of the project?",

        "Platforms":
            "Which platforms must the solution support?",

        "Required features":
            "Which features are essential for the first release?",

        "Expected deliverables":
            "What exactly should be delivered at completion?",

        "Technologies":
            "Are there any mandatory technology requirements?",

        "Design style":
            "What design direction should the team follow?",

        "Priority":
            "How urgent is this project?",

        "Budget":
            "What is the approved or expected budget?",

        "Project start date":
            "When should the project begin?",

        "Project deadline":
            "What is the expected completion date?",

        "Client meeting time":
            "What time is suitable for client discussions?"
    }

    questions = []

    for item in missing:
        questions.append(question_map[item])

    for word in unclear:
        questions.append(
            f"The request uses '{word}'. "
            "What measurable expectation or specific "
            "result does the client mean by this?"
        )

    total = len(fields) + 3
    completed = total - len(missing)

    score = round(
        (completed / total) * 100
    )

    return {
        "confirmed": confirmed,
        "missing": missing,
        "unclear": unclear,
        "conflicts": conflicts,
        "questions": questions,
        "score": score,
        "total_fields": total,
        "completed_fields": completed
    }


# =====================================================
# BRIEF GENERATOR
# =====================================================

def generate_brief(details, analysis, answers):

    lines = []

    def heading(text):
        lines.append("")
        lines.append(text.upper())
        lines.append("-" * min(len(text), 55))

    def item(label, value):
        if value:
            lines.append(f"{label}: {value}")

    lines.append("BRIEFREADY | AMIGO")
    lines.append("PROJECT REQUIREMENT BRIEF")
    lines.append(f"Generated on: {date.today()}")

    heading("1. Project overview")

    item("Project name", details["project_name"])
    item("Department", details["department"])
    item("Category", details["category"])
    item("Objective", details["objective"])

    heading("2. Users and platforms")

    item(
        "Target audience",
        ", ".join(details["audience"])
    )

    item(
        "Platforms",
        ", ".join(details["platform"])
    )

    heading("3. Functional requirements")

    for feature in details["features"]:
        lines.append(f"- {feature}")

    heading("4. Expected deliverables")

    for deliverable in details["deliverables"]:
        lines.append(f"- {deliverable}")

    heading("5. Technology and design")

    item(
        "Technologies",
        ", ".join(details["technologies"])
    )

    item("Design style", details["design_style"])

    heading("6. Priority, budget and timeline")

    item("Priority", details["priority"])
    item("Budget", details["budget"])

    if details["has_start"]:
        item("Start date", details["start_date"])

    if details["has_deadline"]:
        item("Deadline", details["deadline"])

    if details["has_meeting_time"]:
        item("Meeting time", details["meeting_time"])

    heading("7. Original client request")

    lines.append(
        details["original_request"] or "Not provided."
    )

    heading("8. Confirmed requirements")

    for entry in analysis["confirmed"]:
        lines.append(f"- {entry}")

    heading("9. Missing information")

    if analysis["missing"]:
        for entry in analysis["missing"]:
            lines.append(f"- {entry}")
    else:
        lines.append("No missing fields detected.")

    heading("10. Unclear requirements")

    if analysis["unclear"]:
        for entry in analysis["unclear"]:
            lines.append(f"- Vague wording: {entry}")
    else:
        lines.append("No listed vague terms detected.")

    heading("11. Client clarification responses")

    if answers:
        for question, answer in answers.items():
            lines.append(f"Question: {question}")
            lines.append(
                f"Response: {answer or 'No response provided'}"
            )
    else:
        lines.append("No clarification responses recorded.")

    heading("12. Potential conflicts")

    if analysis["conflicts"]:
        for conflict in analysis["conflicts"]:
            lines.append(f"- {conflict}")
    else:
        lines.append("No date conflicts detected.")

    heading("13. Approval checklist")

    lines.append("[ ] Client has reviewed the requirements.")
    lines.append("[ ] Scope and deliverables are approved.")
    lines.append("[ ] Budget and timeline are confirmed.")
    lines.append("[ ] Open questions are resolved.")

    lines.append("")
    lines.append("Prepared using BriefReady | AMIGO")

    return "\n".join(lines)


# =====================================================
# PDF EXPORT FUNCTION
# =====================================================

def create_pdf(content):

    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import (
        getSampleStyleSheet,
        ParagraphStyle
    )
    from reportlab.lib.enums import TA_CENTER
    from reportlab.lib import colors
    from reportlab.platypus import (
        SimpleDocTemplate,
        Paragraph,
        Spacer
    )

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=45,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "BriefTitle",
        parent=styles["Title"],
        fontSize=19,
        leading=24,
        textColor=colors.HexColor("#087e8b"),
        alignment=TA_CENTER,
        spaceAfter=18
    )

    heading_style = ParagraphStyle(
        "BriefHeading",
        parent=styles["Heading2"],
        fontSize=11,
        leading=15,
        textColor=colors.HexColor("#087e8b"),
        spaceBefore=13,
        spaceAfter=6
    )

    body_style = ParagraphStyle(
        "BriefBody",
        parent=styles["BodyText"],
        fontSize=9,
        leading=13,
        spaceAfter=5
    )

    story = []

    for index, line in enumerate(content.splitlines()):

        escaped = html.escape(line)

        if index == 0:
            story.append(
                Paragraph(escaped, title_style)
            )

        elif line and line.isupper():
            story.append(
                Paragraph(escaped, heading_style)
            )

        elif line.startswith("---"):
            continue

        elif line.startswith("- "):
            story.append(
                Paragraph("• " + escaped[2:], body_style)
            )

        elif line.startswith("[ ]"):
            story.append(
                Paragraph("☐ " + escaped[3:], body_style)
            )

        elif line:
            story.append(
                Paragraph(escaped, body_style)
            )

        else:
            story.append(Spacer(1, 5))

    doc.build(story)

    buffer.seek(0)

    return buffer.getvalue()


# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

with st.sidebar:

    st.markdown("## 📋 BriefReady")

    st.caption("PROJECT REQUIREMENT INTELLIGENCE")

    st.divider()

    st.markdown("### Appearance")

    selected_theme = st.radio(
        "Choose theme",
        ["Light", "Dark"],
        index=(
            0 if st.session_state.theme == "Light"
            else 1
        ),
        horizontal=True,
        label_visibility="collapsed"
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
            st.markdown(
                f"✓ {i + 1}. {name}"
            )

        else:
            st.markdown(
                f"○ {i + 1}. {name}"
            )

    st.divider()

    st.markdown("### About AMIGO")

    st.caption(
        "Transforming unclear project requests "
        "into structured project documentation."
    )

    st.divider()

    st.caption("Developed by Praveen A")
    st.caption("BriefReady | AMIGO")


# =====================================================
# PAGE PROGRESS
# =====================================================

page = st.session_state.page

st.progress(
    (page + 1) / len(PAGES),
    text=f"STEP {page + 1} OF 5 • {PAGES[page]}"
)


# =====================================================
# PAGE 1: OVERVIEW
# =====================================================

if page == 0:

    st.markdown(
        '<div class="section-label">WELCOME TO AMIGO</div>',
        unsafe_allow_html=True
    )

    st.title("Start with clarity.")

    st.write(
        "Transform incomplete project ideas into "
        "clear, structured and actionable requirements."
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

    st.markdown("""
    <div class="card">
        <div class="card-title">
            One workspace. Complete project clarity.
        </div>
        <p class="muted">
            BriefReady collects project requirements,
            detects missing information, identifies
            vague expectations and prepares professional
            project documentation.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.info(
        "Five guided stages. Simple selections. "
        "Professional project documentation."
    )

    if st.button(
        "Create a Project Brief →",
        type="primary",
        use_container_width=True
    ):
        go_to(1)


# =====================================================
# PAGE 2: PROJECT DETAILS
# =====================================================

elif page == 1:

    st.markdown(
        '<div class="section-label">STEP 02 / PROJECT INTAKE</div>',
        unsafe_allow_html=True
    )

    st.title("Tell us about your project")

    st.caption(
        "Select suggested options wherever possible. "
        "You don't need to write lengthy descriptions."
    )

    with st.form("project_intake_form"):

        st.subheader("01. Basic information")

        st.text_input(
            "Project name *",
            key="project_name",
            placeholder="Example: Smart Business Platform"
        )

        col1, col2 = st.columns(2)

        with col1:
            st.selectbox(
                "Department *",
                [""] + DEPARTMENTS,
                key="department"
            )

        with col2:
            st.selectbox(
                "Project category *",
                [""] + CATEGORIES,
                key="category"
            )

        st.text_input(
            "Main project objective",
            key="objective",
            placeholder="Example: Help customers discover products"
        )

        st.divider()

        st.subheader("02. Users and platforms")

        st.multiselect(
            "Who will use this project?",
            AUDIENCES,
            key="audience",
            placeholder="Select target users"
        )

        st.multiselect(
            "Where should it work?",
            PLATFORMS,
            key="platform",
            placeholder="Select platforms"
        )

        st.divider()

        st.subheader("03. Required features")

        st.multiselect(
            "Select project features",
            FEATURES,
            key="features",
            placeholder="Search and select features"
        )

        st.divider()

        st.subheader("04. Expected deliverables")

        st.multiselect(
            "What should the team deliver?",
            DELIVERABLES,
            key="deliverables",
            placeholder="Select expected outputs"
        )

        st.divider()

        st.subheader("05. Technology and design")

        st.multiselect(
            "Preferred technologies",
            TECHNOLOGIES,
            key="technologies",
            placeholder="Select technologies"
        )

        st.selectbox(
            "Preferred design style",
            [""] + DESIGN_STYLES,
            key="design_style"
        )

        st.divider()

        st.subheader("06. Priority and budget")

        col1, col2 = st.columns(2)

        with col1:
            st.selectbox(
                "Project priority",
                [""] + PRIORITIES,
                key="priority"
            )

        with col2:
            st.selectbox(
                "Expected budget",
                [""] + BUDGETS,
                key="budget"
            )

        st.divider()

        st.subheader("07. Project timeline")

        st.checkbox(
            "Project start date is decided",
            key="has_start"
        )

        if st.session_state.has_start:
            st.date_input(
                "Expected start date",
                key="start_date"
            )

        st.checkbox(
            "Project deadline is decided",
            key="has_deadline"
        )

        if st.session_state.has_deadline:
            st.date_input(
                "Expected completion date",
                key="deadline"
            )

        st.checkbox(
            "Preferred client meeting time is decided",
            key="has_meeting_time"
        )

        if st.session_state.has_meeting_time:
            st.time_input(
                "Preferred meeting time",
                key="meeting_time"
            )

        st.divider()

        st.subheader("08. Original client request")

        st.text_area(
            "What did the client originally request?",
            key="original_request",
            height=120,
            placeholder=(
                "Example: We need a modern website "
                "for our business with a customer "
                "dashboard and online payments."
            )
        )

        st.caption(
            "This request will be checked for vague "
            "statements and missing requirements."
        )

        submitted = st.form_submit_button(
            "Save Details and Analyse →",
            type="primary",
            use_container_width=True
        )

    if submitted:

        if not st.session_state.project_name.strip():
            st.error("Please enter the project name.")

        elif not st.session_state.department:
            st.error("Please select a department.")

        elif not st.session_state.category:
            st.error("Please select a project category.")

        elif (
            st.session_state.has_start
            and st.session_state.has_deadline
            and st.session_state.deadline
            < st.session_state.start_date
        ):
            st.error(
                "Deadline cannot be earlier than the start date."
            )

        else:
            st.session_state.analysis = None
            st.session_state.clarification_answers = {}
            st.session_state.edited_brief = ""
            go_to(2)
            # =====================================================
# PAGE 3: REQUIREMENT ANALYSIS
# =====================================================

elif page == 2:

    st.markdown(
        '<div class="section-label">STEP 03 / REQUIREMENT INTELLIGENCE</div>',
        unsafe_allow_html=True
    )

    st.title("Requirement analysis")

    st.write(
        "Review confirmed requirements, missing information "
        "and unclear expectations."
    )

    if st.session_state.analysis is None:

        st.info(
            "Your project details are ready for analysis."
        )

        if st.button(
            "Analyse Project Requirements →",
            type="primary",
            use_container_width=True
        ):
            st.session_state.analysis = analyse_project(
                get_project_details()
            )
            st.rerun()

    else:

        result = st.session_state.analysis

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Completeness score",
                f"{result['score']}%"
            )

        with col2:
            st.metric(
                "Confirmed fields",
                result["completed_fields"]
            )

        with col3:
            st.metric(
                "Missing fields",
                len(result["missing"])
            )

        st.progress(result["score"] / 100)

        st.divider()

        st.subheader("✅ Confirmed requirements")

        if result["confirmed"]:
            for item in result["confirmed"]:
                st.success(item)
        else:
            st.info("No confirmed requirements yet.")

        st.divider()

        st.subheader("⚠️ Missing information")

        if result["missing"]:
            for item in result["missing"]:
                st.warning(item)
        else:
            st.success("No missing fields detected.")

        st.divider()

        st.subheader("🔎 Unclear wording")

        if result["unclear"]:
            st.write(
                "These terms may need more specific "
                "definitions from the client:"
            )

            for word in result["unclear"]:
                st.warning(f"Unclear term: {word}")

        else:
            st.success("No listed vague terms detected.")

        st.divider()

        st.subheader("Potential conflicts")

        if result["conflicts"]:
            for item in result["conflicts"]:
                st.error(item)
        else:
            st.success("No date conflicts detected.")

        st.caption(
            "Completeness is calculated from the intake fields. "
            "It does not guarantee that the project scope is complete."
        )

        if st.button(
            "Continue to Client Questions →",
            type="primary",
            use_container_width=True
        ):
            go_to(3)


# =====================================================
# PAGE 4: CLIENT QUESTIONS
# =====================================================

elif page == 3:

    st.markdown(
        '<div class="section-label">STEP 04 / CLIENT CLARIFICATION</div>',
        unsafe_allow_html=True
    )

    st.title("Client clarification workspace")

    result = st.session_state.analysis

    if result is None:

        st.warning(
            "Complete requirement analysis first."
        )

        if st.button("Return to Analysis"):
            go_to(2)

    else:

        questions = result["questions"]

        if not questions:

            st.success(
                "No clarification questions were generated "
                "from the current project details."
            )

        else:

            st.write(
                "Review the questions and enter the client's "
                "responses wherever available."
            )

            with st.form("clarification_form"):

                updated_answers = {}

                for i, question in enumerate(questions):

                    existing = (
                        st.session_state
                        .clarification_answers
                        .get(question, "")
                    )

                    updated_answers[question] = st.text_area(
                        f"Question {i + 1}: {question}",
                        value=existing,
                        key=f"answer_{i}"
                    )

                save_answers = st.form_submit_button(
                    "Save Client Responses",
                    type="primary",
                    use_container_width=True
                )

            if save_answers:

                st.session_state.clarification_answers = (
                    updated_answers
                )

                st.success("Client responses saved.")
                st.rerun()

            answers = st.session_state.clarification_answers

            answered = sum(
                1 for question in questions
                if answers.get(question, "").strip()
            )

            st.divider()

            st.metric(
                "Questions answered",
                f"{answered} / {len(questions)}"
            )

            st.progress(
                answered / len(questions)
            )

        if st.button(
            "Generate Final Project Brief →",
            type="primary",
            use_container_width=True
        ):
            st.session_state.edited_brief = ""
            go_to(4)


# =====================================================
# PAGE 5: FINAL PROJECT BRIEF
# =====================================================

elif page == 4:

    st.markdown(
        '<div class="section-label">STEP 05 / PROJECT DOCUMENTATION</div>',
        unsafe_allow_html=True
    )

    st.title("Your project brief")

    result = st.session_state.analysis

    if result is None:

        st.warning(
            "Please complete requirement analysis first."
        )

        if st.button("Return to Analysis"):
            go_to(2)

    else:

        details = get_project_details()

        if not st.session_state.edited_brief:

            st.session_state.edited_brief = generate_brief(
                details,
                result,
                st.session_state.clarification_answers
            )

        st.success(
            "Your structured project brief is ready."
        )

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Requirement completeness",
                f"{result['score']}%"
            )

        with col2:
            answered_count = sum(
                1 for answer in
                st.session_state.clarification_answers.values()
                if answer.strip()
            )

            st.metric(
                "Clarification responses",
                answered_count
            )

        st.divider()

        st.subheader("Edit your project documentation")

        st.text_area(
            "Project documentation",
            key="edited_brief",
            height=550
        )

        st.divider()

        # TEXT DOWNLOAD

        st.download_button(
            "⬇ Download Project Brief (.txt)",
            data=st.session_state.edited_brief,
            file_name="BriefReady_Project_Brief.txt",
            mime="text/plain",
            use_container_width=True
        )

        # MARKDOWN DOWNLOAD

        st.download_button(
            "⬇ Download Project Brief (.md)",
            data=st.session_state.edited_brief,
            file_name="BriefReady_Project_Brief.md",
            mime="text/markdown",
            use_container_width=True
        )

        # PDF DOWNLOAD

        try:

            pdf_data = create_pdf(
                st.session_state.edited_brief
            )

            st.download_button(
                "⬇ Download Professional PDF",
                data=pdf_data,
                file_name="BriefReady_Project_Brief.pdf",
                mime="application/pdf",
                type="primary",
                use_container_width=True
            )

        except ImportError:

            st.warning(
                "PDF export requires reportlab. "
                "Add reportlab to requirements.txt."
            )

        st.divider()

        if st.button("← Back to Client Questions"):
            go_to(3)

        if st.button("Start a New Project"):

            for key, value in DEFAULTS.items():
                st.session_state[key] = value

            st.rerun()


# =====================================================
# END OF BRIEFREADY | AMIGO
# =====================================================
