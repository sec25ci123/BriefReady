 
import re
import streamlit as st

# ==========================================
# BRIEFREADY | AMIGO
# ==========================================

st.set_page_config(
    page_title="BriefReady",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- SESSION STATE ----------

defaults = {
    "theme": "Light",
    "page": 0,
    "project_name": "",
    "request": "",
    "analysis": None,
    "edited_brief": ""
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ---------- THEME ----------

theme = st.session_state.theme

if theme == "Dark":
    bg = "#0b1120"
    panel = "#151f32"
    text = "#edf3fc"
    muted = "#a5b4c9"
    border = "#29364b"
    accent = "#22c5b5"
    secondary = "#1d3048"
else:
    bg = "#f4f7fb"
    panel = "#ffffff"
    text = "#17253d"
    muted = "#64748b"
    border = "#e2e8f0"
    accent = "#087e8b"
    secondary = "#eaf3f7"

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {{
    font-family: Inter, sans-serif;
}}

.stApp {{
    background: {bg};
    color: {text};
}}

[data-testid="stSidebar"] {{
    background: {panel};
    border-right: 1px solid {border};
}}

.block-container {{
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}}

h1, h2, h3, p, label {{
    color: {text};
}}

.hero {{
    background: linear-gradient(125deg,#10233f,#14516a,#087e8b);
    border-radius: 22px;
    padding: 38px;
    color: white;
    margin-bottom: 25px;
}}

.hero h1 {{
    color: white;
    font-size: 42px;
    font-weight: 800;
}}

.hero p {{
    color: #d8e9f5;
}}

.panel {{
    background: {panel};
    border: 1px solid {border};
    border-radius: 16px;
    padding: 22px;
    margin-bottom: 15px;
}}

.metric {{
    background: {panel};
    border: 1px solid {border};
    padding: 20px;
    border-radius: 14px;
    text-align: center;
}}

.metric-number {{
    font-size: 32px;
    font-weight: 800;
    color: {accent};
}}

.metric-label {{
    color: {muted};
    font-size: 13px;
}}

.step {{
    background: {secondary};
    padding: 12px;
    border-radius: 10px;
    text-align: center;
    color: {text};
    font-weight: 600;
}}

.small-muted {{
    color: {muted};
    font-size: 13px;
}}

.stButton > button {{
    border-radius: 10px;
    min-height: 42px;
    font-weight: 600;
}}

div[data-testid="stProgress"] > div > div {{
    background-color: {accent};
}}

</style>
""", unsafe_allow_html=True)

# ---------- REQUIREMENT ENGINE ----------

VAGUE_WORDS = [
    "modern", "quickly", "fast", "soon", "asap",
    "user-friendly", "easy", "simple", "attractive",
    "beautiful", "advanced", "best", "good",
    "efficient", "high quality", "affordable",
    "scalable", "secure", "responsive", "professional"
]

CATEGORY_KEYWORDS = {
    "Project objective": [
        "purpose", "goal", "objective", "solve", "aim"
    ],
    "Features": [
        "feature", "function", "login", "register",
        "dashboard", "payment", "search"
    ],
    "Target audience": [
        "user", "customer", "student", "client",
        "business", "audience"
    ],
    "Deliverables": [
        "website", "application", "app", "system",
        "software", "platform", "dashboard", "report"
    ],
    "Timeline": [
        "deadline", "date", "week", "month", "day",
        "timeline", "duration"
    ],
    "Budget": [
        "budget", "cost", "price", "payment", "₹", "$"
    ],
    "Design": [
        "design", "colour", "color", "layout",
        "interface", "ui", "ux"
    ],
    "Technology": [
        "python", "java", "html", "css",
        "javascript", "database", "technology", "framework"
    ]
}

QUESTION_MAP = {
    "Project objective": "What is the main objective of this project?",
    "Features": "Which specific features and functions are required?",
    "Target audience": "Who will be the primary users?",
    "Deliverables": "What exact deliverables should be submitted?",
    "Timeline": "What is the expected completion date?",
    "Budget": "What is the estimated project budget?",
    "Design": "Do you have preferred design or branding requirements?",
    "Technology": "Are there any preferred technologies or platforms?"
}


def split_sentences(text):
    parts = re.split(r'(?<=[.!?])\s+|\n+', text.strip())
    return [p.strip() for p in parts if p.strip()]


def analyse_request(request):
    sentences = split_sentences(request)

    confirmed = []
    unclear = []
    vague_found = []

    for sentence in sentences:
        lower = sentence.lower()
        matches = [
            word for word in VAGUE_WORDS
            if word in lower
        ]

        if matches:
            unclear.append({
                "text": sentence,
                "reason": "Vague language: " + ", ".join(matches)
            })
            vague_found.extend(matches)
        else:
            confirmed.append({
                "text": sentence,
                "reason": "Explicitly stated in the original request."
            })

    lower_request = request.lower()

    missing = []

    for category, keywords in CATEGORY_KEYWORDS.items():
        if not any(word in lower_request for word in keywords):
            missing.append(category)

    questions = []

    for category in missing:
        questions.append(QUESTION_MAP[category])

    for item in unclear:
        questions.append(
            "Could you clarify: " + item["text"]
        )

    return {
        "confirmed": confirmed,
        "unclear": unclear,
        "missing": missing,
        "vague": sorted(set(vague_found)),
        "questions": questions
    }


def generate_brief(data):
    lines = [
        "# PROJECT BRIEF",
        "",
        "## Project name",
        st.session_state.project_name,
        "",
        "## Original client request",
        data["request"],
        "",
        "## Confirmed requirements"
    ]

    for item in data["confirmed"]:
        lines.append("- " + item["text"])

    if not data["confirmed"]:
        lines.append("- No explicit requirements identified.")

    lines += ["", "## Unclear requirements"]

    for item in data["unclear"]:
        lines.append("- " + item["text"])
        lines.append("  Reason: " + item["reason"])

    if not data["unclear"]:
        lines.append("- No recognised vague terms detected.")

    lines += ["", "## Missing information"]

    for item in data["missing"]:
        lines.append("- " + item)

    if not data["missing"]:
        lines.append("- No missing categories detected by keyword checks.")

    lines += ["", "## Questions for the client"]

    for i, question in enumerate(data["questions"], 1):
        lines.append(f"{i}. {question}")

    if not data["questions"]:
        lines.append("- No automatic questions generated.")

    lines += [
        "",
        "## Next step",
        "Confirm unclear and missing information with the client.",
        "",
        "Generated by BriefReady | AMIGO"
    ]

    return "\n".join(lines)


# ---------- NAVIGATION ----------

PAGES = [
    "Welcome",
    "Project Request",
    "Requirement Analysis",
    "Client Questions",
    "Final Brief"
]

def go_next():
    st.session_state.page = min(
        st.session_state.page + 1, len(PAGES) - 1
    )

def go_previous():
    st.session_state.page = max(
        st.session_state.page - 1, 0
    )


# ---------- SIDEBAR ----------

with st.sidebar:

    st.markdown("## 📋 BriefReady")
    st.caption("Project Requirement Intelligence")

    st.divider()

    st.markdown("### Appearance")

    selected_theme = st.radio(
        "Choose theme",
        ["Light", "Dark"],
        index=0 if theme == "Light" else 1,
        horizontal=True,
        label_visibility="collapsed"
    )

    if selected_theme != st.session_state.theme:
        st.session_state.theme = selected_theme
        st.rerun()

    st.divider()

    st.markdown("### Project workflow")

    for i, page_name in enumerate(PAGES):
        if i == st.session_state.page:
            st.markdown(
                f"**🟢 {i+1}. {page_name}**"
            )
        elif i < st.session_state.page:
            st.markdown(f"✓ {i+1}. {page_name}")
        else:
            st.markdown(f"○ {i+1}. {page_name}")

    st.divider()

    st.caption("AMIGO")
    st.caption("Developed by Praveen A")


# ---------- MAIN HEADER ----------

st.markdown("""
<div class="hero">
    <h1>BriefReady.</h1>
    <p>From vague requests to clear project briefs.</p>
    <p>Understand requirements. Identify gaps. Build clarity.</p>
</div>
""", unsafe_allow_html=True)

# ---------- PROGRESS ----------

current_page = st.session_state.page

st.progress(
    (current_page + 1) / len(PAGES),
    text=f"Step {current_page + 1} of {len(PAGES)}"
)

st.markdown(
    f"<div class='small-muted'>"
    f"WORKFLOW / {PAGES[current_page].upper()}"
    f"</div>",
    unsafe_allow_html=True
)

st.write("")


# ==========================================
# PAGE 1: WELCOME
# ==========================================

if current_page == 0:

    st.title("Welcome to BriefReady 👋")

    st.write(
        "Turn unclear project requests into structured, "
        "actionable project briefs."
    )

    st.markdown("""
    <div class="panel">
        <h3>Why BriefReady?</h3>
        <p>Incomplete requirements can cause confusion,
        repeated discussions and project delays.</p>
        <p>BriefReady helps identify what is known,
        what is unclear and what still needs to be asked.</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            '<div class="metric"><div class="metric-number">01</div>'
            '<div class="metric-label">Understand</div></div>',
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            '<div class="metric"><div class="metric-number">02</div>'
            '<div class="metric-label">Clarify</div></div>',
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            '<div class="metric"><div class="metric-number">03</div>'
            '<div class="metric-label">Generate</div></div>',
            unsafe_allow_html=True
        )

    st.write("")
    st.info("You can complete the workflow in five simple steps.")

    if st.button(
        "Get Started →",
        type="primary",
        use_container_width=True
    ):
        go_next()
        st.rerun()


# ==========================================
# PAGE 2: PROJECT REQUEST
# ==========================================

elif current_page == 1:

    st.title("Project Request")
    st.write("Enter the original request received from your client.")

    with st.form("request_form"):

        project_name = st.text_input(
            "Project name",
            value=st.session_state.project_name,
            placeholder="Example: E-commerce Website"
        )

        request = st.text_area(
            "Client's project request",
            value=st.session_state.request,
            height=220,
            placeholder=(
                "Example: Build a modern website for our business. "
                "It should include customer login and payment. "
                "We need it quickly."
            )
        )

        analyse = st.form_submit_button(
            "Analyse Request →",
            type="primary",
            use_container_width=True
        )

    if analyse:

        if len(request.strip()) < 20:
            st.error("Please enter at least 20 characters.")

        else:
            result = analyse_request(request)

            st.session_state.project_name = (
                project_name.strip() or "Untitled Project"
            )
            st.session_state.request = request.strip()
            result["request"] = request.strip()
            st.session_state.analysis = result
            st.session_state.edited_brief = generate_brief(result)

            st.success("Request analysed successfully!")

            go_next()
            st.rerun()


# ==========================================
# PAGE 3: ANALYSIS
# ==========================================

elif current_page == 2:

    st.title("Requirement Analysis")

    if not st.session_state.analysis:

        st.warning("Please submit a project request first.")

        if st.button("Go to Project Request"):
            st.session_state.page = 1
            st.rerun()

    else:

        data = st.session_state.analysis

        st.caption("Project: " + st.session_state.project_name)

        c1, c2, c3 = st.columns(3)

        with c1:
            st.markdown(
                f'<div class="metric"><div class="metric-number">'
                f'{len(data["confirmed"])}</div>'
                f'<div class="metric-label">Confirmed</div></div>',
                unsafe_allow_html=True
            )

        with c2:
            st.markdown(
                f'<div class="metric"><div class="metric-number">'
                f'{len(data["unclear"])}</div>'
                f'<div class="metric-label">Unclear</div></div>',
                unsafe_allow_html=True
            )

        with c3:
            st.markdown(
                f'<div class="metric"><div class="metric-number">'
                f'{len(data["missing"])}</div>'
                f'<div class="metric-label">Missing</div></div>',
                unsafe_allow_html=True
            )

        st.write("")

        st.subheader("Confirmed requirements")

        if data["confirmed"]:
            for item in data["confirmed"]:
                st.success("✓ " + item["text"])
        else:
            st.info("No explicit requirements identified.")

        st.subheader("Unclear requirements")

        if data["unclear"]:
            for item in data["unclear"]:
                st.warning(item["text"])
                st.caption(item["reason"])
        else:
            st.success("No recognised vague terms detected.")

        st.subheader("Missing information")

        if data["missing"]:
            for item in data["missing"]:
                st.error("Not detected: " + item)
        else:
            st.success("All checked categories have matching keywords.")

        st.caption(
            "Classification is based on initial keyword rules. "
            "Review results before approving the project scope."
        )


# ==========================================
# PAGE 4: CLIENT QUESTIONS
# ==========================================

elif current_page == 3:

    st.title("Client Clarification Questions")

    if not st.session_state.analysis:

        st.warning("Complete the project request first.")

    else:

        data = st.session_state.analysis

        st.write(
            "Use these questions to clarify missing or ambiguous "
            "information before starting development."
        )

        if data["questions"]:

            for i, question in enumerate(data["questions"], 1):

                st.markdown(
                    f"""
                    <div class="panel">
                        <b>Question {i}</b>
                        <p>{question}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        else:

            st.success("No automatic clarification questions generated.")

        st.info(
            "These questions are suggestions. "
            "Review and adapt them before sending to the client."
        )


# ==========================================
# PAGE 5: FINAL BRIEF
# ==========================================

elif current_page == 4:

    st.title("Final Project Brief")

    if not st.session_state.analysis:

        st.warning("Please analyse a project request first.")

    else:

        st.write(
            "Review and edit the generated project brief."
        )

        if not st.session_state.edited_brief:
            st.session_state.edited_brief = generate_brief(
                st.session_state.analysis
            )

        edited = st.text_area(
            "Editable project brief",
            value=st.session_state.edited_brief,
            height=400
        )

        st.session_state.edited_brief = edited

        st.download_button(
            "⬇ Download Project Brief",
            data=edited,
            file_name="BriefReady_Project_Brief.txt",
            mime="text/plain",
            type="primary",
            use_container_width=True
        )

        st.success("Your project brief is ready for review.")

        if st.button("Start a New Project", use_container_width=True):

            st.session_state.project_name = ""
            st.session_state.request = ""
            st.session_state.analysis = None
            st.session_state.edited_brief = ""
            st.session_state.page = 1
            st.rerun()


# ==========================================
# PREVIOUS / NEXT NAVIGATION
# ==========================================

st.divider()

left, middle, right = st.columns([1, 2, 1])

with left:

    if current_page > 0:

        if st.button("← Previous", use_container_width=True):

            go_previous()
            st.rerun()

with middle:

    st.markdown(
        f"<p style='text-align:center;color:{muted};'>"
        f"{current_page + 1} / {len(PAGES)}"
        f"</p>",
        unsafe_allow_html=True
    )

with right:

    if current_page < len(PAGES) - 1:

        if st.button(
            "Next →",
            type="primary",
            use_container_width=True
        ):

            if current_page == 1 and not st.session_state.analysis:
                st.warning("Please analyse your project request first.")
            else:
                go_next()
                st.rerun()


# ---------- FOOTER ----------

st.caption(
    "BriefReady | AMIGO | Predict clarity. Reduce confusion."
)
