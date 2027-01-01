import streamlit as st
import re
import html
import json
from datetime import date, time, datetime
from io import BytesIO

# =====================================================
# BRIEFREADY | AMIGO
# Project Requirement Intelligence Platform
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
    "edited_brief": "",
    "project_status": "Draft"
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

def next_page():
    st.session_state.page = min(
        st.session_state.page + 1, 4
    )

def previous_page():
    st.session_state.page = max(
        st.session_state.page - 1, 0
    )

def safe_text(value):
    return html.escape(str(value))

# =====================================================
# OPTION DATABASE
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
    ACCENT_LIGHT = "#193d40"
    INPUT = "#243442"

else:
    BG = "#f4f7fb"
    SIDEBAR = "#ffffff"
    CARD = "#ffffff"
    TEXT = "#17253b"
    MUTED = "#66768a"
    BORDER = "#e2e8f0"
    ACCENT = "#087e8b"
    ACCENT_LIGHT = "#e5f4f4"
    INPUT = "#ffffff"


st.markdown(f"""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {{
    color-scheme: {"dark" if dark else "light"};
}}

html, body, [class*="css"] {{
    font-family: 'Inter', sans-serif !important;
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

.card {{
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
    background: {CARD};
    border: 1px solid {BORDER};
    border-radius: 16px;
    padding: 20px 12px;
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

.step-pill {{
    background: {ACCENT_LIGHT};
    border: 1px solid {BORDER};
    color: {ACCENT} !important;
    padding: 10px 14px;
    border-radius: 10px;
    font-size: 12px;
    font-weight: 700;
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
    <div class="eyebrow">
        PROJECT CLARITY WORKSPACE
    </div>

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
# SIDEBAR NAVIGATION
# =====================================================

with st.sidebar:

    st.markdown("## 📋 BriefReady")
    st.caption("PROJECT REQUIREMENT INTELLIGENCE")

    st.divider()

    # Theme selector
    st.markdown("### Appearance")

    selected_theme = st.radio(
        "Choose theme",
        ["Light", "Dark"],
        index=0 if st.session_state.theme == "Light" else 1,
        horizontal=True,
        label_visibility="collapsed"
    )

    if selected_theme != st.session_state.theme:
        st.session_state.theme = selected_theme
        st.rerun()

    st.divider()

    # Workflow navigation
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
        "An intelligent workspace for transforming "
        "unclear project requests into structured briefs."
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
    text=f"STEP {page + 1} OF 5  •  {PAGES[page]}"
)


# =====================================================
# NAVIGATION BUTTONS
# =====================================================

def navigation_buttons():

    st.divider()

    left, right = st.columns([1, 1])

    with left:

        if st.session_state.page > 0:

            if st.button(
                "← Previous",
                use_container_width=True
            ):
                st.session_state.page -= 1
                st.rerun()

    with right:

        if st.session_state.page < 4:

            if st.button(
                "Continue →",
                type="primary",
                use_container_width=True
            ):
                st.session_state.page += 1
                st.rerun()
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

    st.write("")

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
        st.session_state.page = 1
        st.rerun()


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

        # ---------------------------------------------
        # BASIC INFORMATION
        # ---------------------------------------------

        st.subheader("01. Basic information")

        project_name = st.text_input(
            "Project name *",
            key="project_name",
            placeholder="Example: Smart Business Platform"
        )

        col1, col2 = st.columns(2)

        with col1:
            department = st.selectbox(
                "Department *",
                [""] + DEPARTMENTS,
                key="department"
            )

        with col2:
            category = st.selectbox(
                "Project category *",
                [""] + CATEGORIES,
                key="category"
            )

        objective = st.text_input(
            "Main project objective",
            key="objective",
            placeholder="Example: Help customers discover products"
        )

        st.divider()

        # ---------------------------------------------
        # USERS AND PLATFORMS
        # ---------------------------------------------

        st.subheader("02. Users and platforms")

        audience = st.multiselect(
            "Who will use this project?",
            AUDIENCES,
            key="audience",
            placeholder="Select target users"
        )

        platform = st.multiselect(
            "Where should it work?",
            PLATFORMS,
            key="platform",
            placeholder="Select platforms"
        )

        st.divider()

        # ---------------------------------------------
        # FEATURES
        # ---------------------------------------------

        st.subheader("03. Required features")

        st.caption(
            "Choose multiple features that the customer expects."
        )

        features = st.multiselect(
            "Select project features",
            FEATURES,
            key="features",
            placeholder="Search and select features"
        )

        st.divider()

        # ---------------------------------------------
        # DELIVERABLES
        # ---------------------------------------------

        st.subheader("04. Expected deliverables")

        deliverables = st.multiselect(
            "What should the team deliver?",
            DELIVERABLES,
            key="deliverables",
            placeholder="Select expected outputs"
        )

        st.divider()

        # ---------------------------------------------
        # TECHNOLOGIES AND DESIGN
        # ---------------------------------------------

        st.subheader("05. Technology and design")

        technologies = st.multiselect(
            "Preferred technologies",
            TECHNOLOGIES,
            key="technologies",
            placeholder="Select technologies"
        )

        design_style = st.selectbox(
            "Preferred design style",
            [""] + DESIGN_STYLES,
            key="design_style"
        )

        st.divider()

        # ---------------------------------------------
        # PRIORITY AND BUDGET
        # ---------------------------------------------

        st.subheader("06. Priority and budget")

        col1, col2 = st.columns(2)

        with col1:
            priority = st.selectbox(
                "Project priority",
                [""] + PRIORITIES,
                key="priority"
            )

        with col2:
            budget = st.selectbox(
                "Expected budget",
                [""] + BUDGETS,
                key="budget"
            )

        st.divider()

        # ---------------------------------------------
        # PROJECT TIMELINE
        # ---------------------------------------------

        st.subheader("07. Project timeline")

        has_start = st.checkbox(
            "Project start date is decided",
            key="has_start"
        )

        if has_start:
            start_date = st.date_input(
                "Expected start date",
                key="start_date"
            )

        has_deadline = st.checkbox(
            "Project deadline is decided",
            key="has_deadline"
        )

        if has_deadline:
            deadline = st.date_input(
                "Expected completion date",
                key="deadline"
            )

        has_meeting_time = st.checkbox(
            "Preferred client meeting time is decided",
            key="has_meeting_time"
        )

        if has_meeting_time:
            meeting_time = st.time_input(
                "Preferred meeting time",
                key="meeting_time"
            )

        st.divider()

        # ---------------------------------------------
        # ORIGINAL CLIENT REQUEST
        # ---------------------------------------------

        st.subheader("08. Original project request")

        original_request = st.text_area(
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
            "This information will be examined to identify "
            "vague statements and missing requirements."
        )

        st.divider()

        submitted = st.form_submit_button(
            "Save Project Details →",
            type="primary",
            use_container_width=True
        )

        if submitted:

            if not project_name.strip():
                st.error("Please enter the project name.")

            elif not department:
                st.error("Please select a department.")

            elif not category:
                st.error("Please select a project category.")

            elif (
                has_start
                and has_deadline
                and deadline < start_date
            ):
                st.error(
                    "The deadline cannot be earlier "
                    "than the start date."
                )

            else:
                st.session_state.page = 2
                st.success("Project details saved successfully!")
                st.rerun()


# =====================================================
# COMMON PAGE NAVIGATION
# =====================================================

if page in [1, 2, 3, 4]:
    navigation_buttons()
    # =====================================================
# REQUIREMENT INTELLIGENCE ENGINE
# =====================================================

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


def analyse_project(details):

    confirmed = []
    missing = []
    unclear = []
    conflicts = []
    questions = []

    # ---------------------------------------------
    # 1. CHECK STRUCTURED REQUIREMENTS
    # ---------------------------------------------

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

    # ---------------------------------------------
    # 2. CHECK TIMELINE
    # ---------------------------------------------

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
            "field": "Meeting time",
            "value": details["meeting_time"].strftime("%I:%M %p")
        })

    # ---------------------------------------------
    # 3. DETECT VAGUE WORDING
    # ---------------------------------------------

    original = details["original_request"].strip()

    sentences = re.split(
        r'(?<=[.!?])\s+|\n+',
        original
    )

    for sentence in sentences:

        sentence = sentence.strip()

        if not sentence:
            continue

        lower = sentence.lower()

        matches = [
            word for word in VAGUE_WORDS
            if re.search(
                r'(?<!\w)' + re.escape(word) + r'(?!\w)',
                lower
            )
        ]

        if matches:

            unclear.append({
                "text": sentence,
                "reason": "Vague expressions: " + ", ".join(matches),
                "severity": "Needs clarification"
            })

    # ---------------------------------------------
    # 4. DETECT DATE CONFLICTS
    # ---------------------------------------------

    if details["has_start"] and details["has_deadline"]:

        if details["deadline"] < details["start_date"]:

            conflicts.append(
                "The deadline is earlier than the project start date."
            )

    # ---------------------------------------------
    # 5. GENERATE TARGETED QUESTIONS
    # ---------------------------------------------

    question_map = {

        "Project objective":
            "What measurable outcome should this project achieve?",

        "Target audience":
            "Who are the primary users of this solution?",

        "Platform":
            "Which platforms must the solution support?",

        "Required features":
            "Which features are essential for the first release?",

        "Deliverables":
            "What exact outputs must be handed over?",

        "Preferred technologies":
            "Are any technologies mandatory?",

        "Design preference":
            "Is there a preferred design style or brand guideline?",

        "Priority":
            "What is the urgency of this project?",

        "Budget":
            "What is the approved project budget?",

        "Start date":
            "When should development begin?",

        "Deadline":
            "What is the final delivery date?",

        "Department":
            "Which department owns this project?",

        "Project category":
            "What type of solution should be developed?"
    }

    for item in missing:

        if item in question_map:

            questions.append({
                "question": question_map[item],
                "source": item
            })

    for item in unclear:

        questions.append({
            "question": (
                "What measurable expectation is intended by: "
                + item["text"]
            ),
            "source": "Vague requirement"
        })

    if not original:

        questions.append({
            "question": (
                "Can the client provide the original "
                "project request or background?"
            ),
            "source": "Original request"
        })

    # ---------------------------------------------
    # 6. COMPLETENESS SCORE
    # ---------------------------------------------

    total_fields = len(fields) + 2

    completed_fields = total_fields - len(missing)

    score = round(
        (completed_fields / total_fields) * 100
    )

    # ---------------------------------------------
    # 7. RETURN ANALYSIS
    # ---------------------------------------------

    return {

        "confirmed": confirmed,

        "missing": missing,

        "unclear": unclear,

        "conflicts": conflicts,

        "questions": questions,

        "score": score,

        "total_fields": total_fields,

        "completed_fields": completed_fields
    }


# =====================================================
# COLLECT PROJECT DATA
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
        key: st.session_state[key]
        for key in keys
    }


# =====================================================
# PAGE 3: REQUIREMENT ANALYSIS
# =====================================================

if page == 2:

    st.markdown(
        '<div class="section-label">STEP 03 / INTELLIGENCE</div>',
        unsafe_allow_html=True
    )

    st.title("Requirement intelligence")

    st.caption(
        "Examine the project request and identify "
        "what is confirmed, unclear and missing."
    )

    if st.button(
        "Analyse Project Requirements",
        type="primary",
        use_container_width=True
    ):

        details = get_project_details()

        st.session_state.analysis = analyse_project(details)

        st.session_state.edited_brief = ""

        st.rerun()

    if st.session_state.analysis is not None:

        result = st.session_state.analysis

        st.divider()

        st.subheader("Project completeness")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Completeness",
                f"{result['score']}%"
            )

        with col2:
            st.metric(
                "Confirmed fields",
                len(result["confirmed"])
            )

        with col3:
            st.metric(
                "Missing fields",
                len(result["missing"])
            )

        st.progress(
            result["score"] / 100
        )

        st.divider()

        # CONFIRMED REQUIREMENTS

        st.subheader("🟢 Confirmed requirements")

        if result["confirmed"]:

            for item in result["confirmed"]:

                value = item["value"]

                if isinstance(value, list):
                    value = ", ".join(value)

                st.success(
                    f"{item['field']}: {value}"
                )

        else:
            st.info("No confirmed requirements found.")

        st.divider()

        # MISSING REQUIREMENTS

        st.subheader("🟠 Missing information")

        if result["missing"]:

            for item in result["missing"]:
                st.warning(item)

        else:
            st.success(
                "All structured fields have been provided."
            )

        st.divider()

        # VAGUE REQUIREMENTS

        st.subheader("🔍 Unclear requirements")

        if result["unclear"]:

            for item in result["unclear"]:

                with st.expander(item["text"]):

                    st.write(item["reason"])

                    st.caption(
                        "Client clarification required."
                    )

        else:
            st.success(
                "No recognised vague expressions detected."
            )

        st.divider()

        # CONFLICTS

        st.subheader("⚠️ Potential conflicts")

        if result["conflicts"]:

            for conflict in result["conflicts"]:
                st.error(conflict)

        else:
            st.success(
                "No date conflicts detected."
            )

        st.divider()

        st.info(
            "The completeness score measures filled "
            "structured fields. It does not guarantee "
            "that requirements are technically validated."
        )

    else:

        st.info(
            "Click 'Analyse Project Requirements' "
            "to start the analysis."
        )
        # =====================================================
# PAGE 4: CLIENT QUESTIONS
# =====================================================

if "clarification_answers" not in st.session_state:
    st.session_state.clarification_answers = {}

if page == 3:

    st.markdown(
        '<div class="section-label">STEP 04 / CLIENT CLARIFICATION</div>',
        unsafe_allow_html=True
    )

    st.title("Let's clarify the requirements")

    st.caption(
        "AMIGO has identified information that needs "
        "confirmation. Collect the client's answers below."
    )

    result = st.session_state.analysis

    if result is None:

        st.warning(
            "Project analysis has not been completed yet."
        )

        if st.button(
            "Go to Requirement Analysis →",
            type="primary"
        ):
            st.session_state.page = 2
            st.rerun()

    else:

        questions = result["questions"]

        st.divider()

        # ---------------------------------------------
        # QUESTION SUMMARY
        # ---------------------------------------------

        total_questions = len(questions)

        answered = sum(
            1 for i in range(total_questions)
            if st.session_state.clarification_answers.get(
                str(i), ""
            ).strip()
        )

        pending = total_questions - answered

        c1, c2, c3 = st.columns(3)

        with c1:
            st.metric("Total questions", total_questions)

        with c2:
            st.metric("Answered", answered)

        with c3:
            st.metric("Pending", pending)

        if total_questions:

            st.progress(
                answered / total_questions
            )

        st.divider()

        # ---------------------------------------------
        # QUESTIONS AND ANSWERS
        # ---------------------------------------------

        if questions:

            st.subheader("Client clarification questions")

            with st.form("client_clarification_form"):

                for i, item in enumerate(questions):

                    question = item["question"]
                    source = item["source"]

                    st.markdown(
                        f"**Q{i + 1}. {question}**"
                    )

                    st.caption(f"Requirement: {source}")

                    st.text_area(
                        "Client response",
                        value=st.session_state.clarification_answers.get(
                            str(i), ""
                        ),
                        key=f"clarification_input_{i}",
                        placeholder=(
                            "Enter the client's answer here..."
                        ),
                        height=75,
                        label_visibility="collapsed"
                    )

                    st.divider()

                submitted = st.form_submit_button(
                    "Save Client Responses",
                    type="primary",
                    use_container_width=True
                )

                if submitted:

                    for i in range(total_questions):

                        answer = st.session_state.get(
                            f"clarification_input_{i}", ""
                        )

                        st.session_state.clarification_answers[
                            str(i)
                        ] = answer.strip()

                    st.success(
                        "Client responses saved successfully!"
                    )

                    st.rerun()

        else:

            st.success(
                "No clarification questions were generated. "
                "The current structured requirements are complete."
            )

        # ---------------------------------------------
        # RESPONSE STATUS
        # ---------------------------------------------

        st.divider()

        st.subheader("Response status")

        for i, item in enumerate(questions):

            answer = st.session_state.clarification_answers.get(
                str(i), ""
            )

            if answer:

                st.success(
                    f"Q{i + 1}: Answer received"
                )

            else:

                st.warning(
                    f"Q{i + 1}: Awaiting client response"
                )

        st.divider()

        if total_questions and answered == total_questions:

            st.success(
                "All clarification questions have been answered."
            )

        elif pending:

            st.info(
                f"{pending} clarification response(s) still pending."
            )
            # =====================================================
# FINAL BRIEF GENERATOR
# =====================================================

def generate_brief(details, analysis, answers):

    lines = []

    def add_heading(value):
        lines.extend(["", value.upper(), "=" * 65, ""])

    def add_item(name, value):
        if isinstance(value, list):
            value = ", ".join(value) if value else "Not provided"

        if not value:
            value = "Not provided"

        lines.append(f"{name}: {value}")

    # ---------------------------------------------
    # DOCUMENT HEADER
    # ---------------------------------------------

    lines.extend([
        "BRIEFREADY | AMIGO",
        "PROJECT REQUIREMENT INTELLIGENCE",
        "",
        "PROFESSIONAL PROJECT REQUIREMENT BRIEF",
        "",
        f"Generated: {datetime.now().strftime('%d %B %Y, %I:%M %p')}",
        "Prepared by: BriefReady",
    ])

    add_heading("01. Project Overview")

    add_item("Project Name", details["project_name"])
    add_item("Department", details["department"])
    add_item("Category", details["category"])
    add_item("Objective", details["objective"])

    add_heading("02. Target Audience and Platforms")

    add_item("Target Audience", details["audience"])
    add_item("Platforms", details["platform"])

    add_heading("03. Functional Requirements")

    if details["features"]:
        for item in details["features"]:
            lines.append(f"- {item}")
    else:
        lines.append("No features specified.")

    add_heading("04. Expected Deliverables")

    if details["deliverables"]:
        for item in details["deliverables"]:
            lines.append(f"- {item}")
    else:
        lines.append("No deliverables specified.")

    add_heading("05. Technology and Design")

    add_item("Technologies", details["technologies"])
    add_item("Design Preference", details["design_style"])

    add_heading("06. Timeline and Budget")

    add_item(
        "Start Date",
        details["start_date"] if details["has_start"] else ""
    )

    add_item(
        "Deadline",
        details["deadline"] if details["has_deadline"] else ""
    )

    add_item(
        "Meeting Time",
        details["meeting_time"].strftime("%I:%M %p")
        if details["has_meeting_time"] else ""
    )

    add_item("Priority", details["priority"])
    add_item("Budget", details["budget"])

    add_heading("07. Original Client Request")

    lines.append(
        details["original_request"] or "Not provided."
    )

    add_heading("08. Confirmed Requirements")

    if analysis["confirmed"]:

        for item in analysis["confirmed"]:

            value = item["value"]

            if isinstance(value, list):
                value = ", ".join(value)

            lines.append(f"- {item['field']}: {value}")

    else:
        lines.append("No confirmed requirements.")

    add_heading("09. Unclear Requirements")

    if analysis["unclear"]:

        for item in analysis["unclear"]:

            lines.append(f"- {item['text']}")
            lines.append(f"  Reason: {item['reason']}")

    else:
        lines.append("No recognised vague expressions detected.")

    add_heading("10. Missing Information")

    if analysis["missing"]:

        for item in analysis["missing"]:
            lines.append(f"- {item}")

    else:
        lines.append("No missing structured fields.")

    add_heading("11. Client Clarification Responses")

    if analysis["questions"]:

        for i, item in enumerate(analysis["questions"]):

            answer = answers.get(str(i), "")

            lines.append(f"Q{i + 1}. {item['question']}")
            lines.append(f"Source: {item['source']}")
            lines.append(f"Client response: {answer or 'Awaiting response'}")
            lines.append("")

    else:
        lines.append("No clarification questions generated.")

    add_heading("12. Potential Conflicts")

    if analysis["conflicts"]:

        for conflict in analysis["conflicts"]:
            lines.append(f"- {conflict}")

    else:
        lines.append("No detected conflicts.")

    add_heading("13. Approval Checklist")

    lines.extend([
        "[ ] Project scope reviewed",
        "[ ] Requirements confirmed by client",
        "[ ] Features approved",
        "[ ] Timeline approved",
        "[ ] Budget approved",
        "[ ] Deliverables approved",
        "[ ] Final project brief approved",
    ])

    lines.extend([
        "",
        "-" * 65,
        "Generated using BriefReady | AMIGO",
        "Review and approve all requirements before project execution."
    ])

    return "\n".join(lines)


# =====================================================
# PDF EXPORT ENGINE
# =====================================================

def create_pdf(content):

    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.enums import TA_CENTER
    from reportlab.lib import colors
    from reportlab.lib.units import mm
    from reportlab.platypus import (
        SimpleDocTemplate,
        Paragraph,
        Spacer
    )

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm,
        title="BriefReady Project Brief",
        author="BriefReady | AMIGO"
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "BriefTitle",
        parent=styles["Title"],
        fontSize=21,
        leading=26,
        textColor=colors.HexColor("#087e8b"),
        alignment=TA_CENTER,
        spaceAfter=12
    )

    heading_style = ParagraphStyle(
        "BriefHeading",
        parent=styles["Heading2"],
        fontSize=11,
        leading=16,
        textColor=colors.HexColor("#087e8b"),
        spaceBefore=12,
        spaceAfter=5
    )

    body_style = ParagraphStyle(
        "BriefBody",
        parent=styles["BodyText"],
        fontSize=9,
        leading=13,
        spaceAfter=4,
        wordWrap="CJK"
    )

    story = []

    for index, line in enumerate(content.splitlines()):

        escaped = html.escape(line)

        if index == 0:
            story.append(
                Paragraph(escaped, title_style)
            )

        elif line and set(line) == {"="}:
            continue

        elif line and line.startswith("BRIEFREADY"):
            story.append(
                Paragraph(escaped, heading_style)
            )

        elif line and (
            line.isupper()
            and len(line) < 65
            and not line.startswith("-")
        ):
            story.append(
                Paragraph(escaped, heading_style)
            )

        elif line.startswith("- "):
            story.append(
                Paragraph("&#8226; " + escaped[2:], body_style)
            )

        elif line.startswith("[ ]"):
            story.append(
                Paragraph("&#9633; " + escaped[4:], body_style)
            )

        elif line:
            story.append(
                Paragraph(escaped, body_style)
            )

        else:
            story.append(Spacer(1, 4))

    document.build(story)

    return buffer.getvalue()


# =====================================================
# PAGE 5: FINAL PROJECT BRIEF
# =====================================================

if page == 4:

    st.markdown(
        '<div class="section-label">STEP 05 / FINAL DOCUMENTATION</div>',
        unsafe_allow_html=True
    )

    st.title("Your project brief is ready.")

    st.caption(
        "Review, edit and export your professional project documentation."
    )

    if st.session_state.analysis is None:

        st.warning(
            "Please complete requirement analysis before generating the brief."
        )

        if st.button("Go to Requirement Analysis →"):
            st.session_state.page = 2
            st.rerun()

    else:

        details = get_project_details()
        analysis = st.session_state.analysis
        answers = st.session_state.clarification_answers

        # -----------------------------------------
        # GENERATE DOCUMENT
        # -----------------------------------------

        if not st.session_state.edited_brief:

            st.session_state.edited_brief = generate_brief(
                details,
                analysis,
                answers
            )

        # -----------------------------------------
        # DOCUMENT SUMMARY
        # -----------------------------------------

        st.markdown("### Document overview")

        c1, c2, c3 = st.columns(3)

        with c1:
            st.metric(
                "Completeness",
                f"{analysis['score']}%"
            )

        with c2:
            st.metric(
                "Confirmed",
                len(analysis["confirmed"])
            )

        with c3:
            st.metric(
                "Open questions",
                sum(
                    1 for i in range(len(analysis["questions"]))
                    if not answers.get(str(i), "").strip()
                )
            )

        st.divider()

        # -----------------------------------------
        # EDITABLE DOCUMENT
        # -----------------------------------------

        st.subheader("Edit your final project brief")

        st.caption(
            "You can modify the generated document before exporting it."
        )

        edited = st.text_area(
            "Project documentation",
            key="edited_brief",
            height=550
        )

        # -----------------------------------------
        # EXPORT OPTIONS
        # -----------------------------------------

        st.divider()

        st.subheader("Export documentation")

        col1, col2 = st.columns(2)

        with col1:

            st.download_button(
                "Download Markdown",
                data=edited,
                file_name="BriefReady_Project_Brief.md",
                mime="text/markdown",
                use_container_width=True
            )

        with col2:

            try:

                pdf_data = create_pdf(edited)

                st.download_button(
                    "Download PDF",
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

        st.success(
            "Your project documentation has been generated."
        )

        st.caption(
            "BriefReady | AMIGO — Project clarity begins here."
        )
