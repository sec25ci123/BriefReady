
import re
import streamlit as st
from datetime import datetime

# ==========================================
# BRIEFREADY | REQUIREMENT CLARIFICATION
# ==========================================

st.set_page_config(
    page_title="BriefReady | Smart Project Briefs",
    page_icon="📋",
    layout="wide"
)

# ---------------- CSS DESIGN ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #f5f7fb;
}

.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}

.hero {
    background: linear-gradient(120deg,#101d38,#173d65,#087e8b);
    padding: 38px;
    border-radius: 20px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 42px;
    font-weight: 800;
    margin-bottom: 8px;
}

.hero p {
    color: #d8e9f5;
    font-size: 16px;
}

.section-card {
    background: white;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #e6eaf0;
    margin-bottom: 15px;
}

.metric-card {
    background: white;
    border: 1px solid #e5eaf1;
    padding: 20px;
    border-radius: 14px;
    text-align: center;
}

.metric-number {
    font-size: 30px;
    font-weight: 800;
    color: #163d65;
}

.metric-label {
    color: #64748b;
    font-size: 13px;
}

.small-muted {
    color: #64748b;
    font-size: 13px;
}

div.stButton > button[kind="primary"] {
    background: #087e8b;
    border: none;
    border-radius: 9px;
    font-weight: 700;
    padding: 10px 20px;
}

div.stButton > button[kind="primary"]:hover {
    background: #075e69;
}

</style>
""", unsafe_allow_html=True)

# ---------------- REQUIREMENT ENGINE ----------------

VAGUE_WORDS = [
    "modern", "quickly", "fast", "soon", "asap",
    "user-friendly", "easy", "simple", "attractive",
    "beautiful", "advanced", "best", "good",
    "efficient", "high quality", "affordable",
    "scalable", "secure", "responsive", "professional"
]

CATEGORY_KEYWORDS = {
    "Project objective": ["purpose", "goal", "objective", "solve", "aim"],
    "Features": ["feature", "function", "functionality", "login",
                 "register", "dashboard", "payment", "search"],
    "Target audience": ["user", "customer", "student", "client",
                        "business", "audience"],
    "Deliverables": ["website", "application", "app", "system",
                     "software", "platform", "dashboard", "report"],
    "Timeline": ["deadline", "date", "week", "month", "day",
                 "timeline", "duration"],
    "Budget": ["budget", "cost", "price", "payment", "₹", "$"],
    "Design": ["design", "colour", "color", "layout", "interface",
               "ui", "ux"],
    "Technology": ["python", "java", "html", "css", "javascript",
                   "database", "technology", "framework"]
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
        matches = [word for word in VAGUE_WORDS if word in lower]

        if matches:
            unclear.append({
                "text": sentence,
                "reason": "Contains vague language: " + ", ".join(matches)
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

    return confirmed, unclear, missing, sorted(set(vague_found))


def generate_questions(missing, unclear):
    questions = []

    question_map = {
        "Project objective": "What is the main objective of this project?",
        "Features": "Which specific features and functions are required?",
        "Target audience": "Who will be the primary users of this project?",
        "Deliverables": "What exact deliverables should be submitted?",
        "Timeline": "What is the expected completion date?",
        "Budget": "What is the estimated project budget?",
        "Design": "Do you have any preferred design, branding or layout requirements?",
        "Technology": "Are there any preferred technologies or platforms?"
    }

    for item in missing:
        questions.append(question_map[item])

    for item in unclear:
        questions.append(
            f"Could you clarify what you mean by: '{item['text']}'?"
        )

    return questions


def build_brief(request, confirmed, unclear, missing, questions):
    lines = [
        "# PROJECT BRIEF",
        "",
        "## Original project request",
        request,
        "",
        "## Confirmed requirements"
    ]

    if confirmed:
        for item in confirmed:
            lines.append("- " + item["text"])
    else:
        lines.append("- No requirements confidently classified as confirmed.")

    lines += ["", "## Unclear requirements"]

    if unclear:
        for item in unclear:
            lines.append("- " + item["text"])
            lines.append("  - Clarification needed: " + item["reason"])
    else:
        lines.append("- No obvious vague phrases detected.")

    lines += ["", "## Missing information"]

    if missing:
        for item in missing:
            lines.append("- " + item)
    else:
        lines.append("- No missing categories detected by the initial checks.")

    lines += ["", "## Questions for the client"]

    if questions:
        for index, question in enumerate(questions, 1):
            lines.append(f"{index}. {question}")
    else:
        lines.append("- No automatic clarification questions generated.")

    lines += [
        "",
        "## Next step",
        "Review all unclear and missing information with the client "
        "before finalising the project scope.",
        "",
        "Generated by BriefReady"
    ]

    return "\n".join(lines)


# ---------------- SESSION STATE ----------------

if "analysis" not in st.session_state:
    st.session_state.analysis = None

# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>BriefReady.</h1>
    <p>Turn vague project requests into clear, actionable project briefs.</p>
    <p>Understand requirements. Identify gaps. Ask better questions.</p>
</div>
""", unsafe_allow_html=True)

# ---------------- NAVIGATION ----------------

st.sidebar.markdown("## 📋 BriefReady")
st.sidebar.caption("Project Requirement Intelligence")
page = st.sidebar.radio(
    "Navigation",
    ["Create Project Brief", "How It Works", "About"]
)

st.sidebar.divider()
st.sidebar.caption("AMIGO | Developed by Praveen A")

# ---------------- MAIN PAGE ----------------

if page == "Create Project Brief":

    st.title("Create a Project Brief")
    st.write(
        "Paste the client's original request below. "
        "BriefReady will analyse it and highlight areas that need clarification."
    )

    with st.form("project_form"):
        project_name = st.text_input(
            "Project name",
            placeholder="Example: E-commerce Website"
        )

        request = st.text_area(
            "Client's project request",
            height=200,
            placeholder=(
                "Example: Build a modern website for our business. "
                "It should be user-friendly and include customer login. "
                "We need it quickly."
            )
        )

        submitted = st.form_submit_button(
            "Analyse Project Request",
            type="primary",
            use_container_width=True
        )

    if submitted:
        if len(request.strip()) < 20:
            st.error("Please enter a more detailed project request (at least 20 characters).")
        else:
            with st.spinner("Analysing project requirements..."):
                confirmed, unclear, missing, vague = analyse_request(request)
                questions = generate_questions(missing, unclear)

                st.session_state.analysis = {
                    "project_name": project_name.strip() or "Untitled Project",
                    "request": request.strip(),
                    "confirmed": confirmed,
                    "unclear": unclear,
                    "missing": missing,
                    "vague": vague,
                    "questions": questions
                }

            st.success("Project request analysed successfully!")

    # ---------------- RESULTS ----------------

    if st.session_state.analysis:

        data = st.session_state.analysis

        st.divider()
        st.title("Analysis Dashboard")
        st.caption("Project: " + data["project_name"])

        c1, c2, c3 = st.columns(3)

        with c1:
            st.markdown(
                f'<div class="metric-card"><div class="metric-number">'
                f'{len(data["confirmed"])}</div><div class="metric-label">'
                f'Confirmed requirements</div></div>',
                unsafe_allow_html=True
            )

        with c2:
            st.markdown(
                f'<div class="metric-card"><div class="metric-number">'
                f'{len(data["unclear"])}</div><div class="metric-label">'
                f'Unclear requirements</div></div>',
                unsafe_allow_html=True
            )

        with c3:
            st.markdown(
                f'<div class="metric-card"><div class="metric-number">'
                f'{len(data["missing"])}</div><div class="metric-label">'
                f'Missing categories</div></div>',
                unsafe_allow_html=True
            )

        tab1, tab2, tab3, tab4 = st.tabs([
            "Confirmed",
            "Unclear",
            "Missing",
            "Client Questions"
        ])

        with tab1:
            st.subheader("Confirmed requirements")
            st.caption("Statements explicitly provided by the client.")
            if data["confirmed"]:
                for item in data["confirmed"]:
                    st.success("✓ " + item["text"])
                    st.caption(item["reason"])
            else:
                st.info("No explicit requirements identified.")

        with tab2:
            st.subheader("Unclear requirements")
            st.caption("Vague language requiring client clarification.")
            if data["unclear"]:
                for item in data["unclear"]:
                    st.warning(item["text"])
                    st.caption(item["reason"])
            else:
                st.success("No recognised vague terms detected.")

        with tab3:
            st.subheader("Missing information")
            st.caption(
                "These categories were not detected by keyword checks. "
                "They may still be present using different wording."
            )
            if data["missing"]:
                for item in data["missing"]:
                    st.error("Missing or not detected: " + item)
            else:
                st.success("All checked categories have matching keywords.")

        with tab4:
            st.subheader("Questions to ask the client")
            if data["questions"]:
                for i, question in enumerate(data["questions"], 1):
                    st.write(f"**{i}.** {question}")
            else:
                st.success("No automatic questions generated.")

        # ---------------- GENERATED BRIEF ----------------

        st.divider()
        st.title("Generated Project Brief")

        generated = build_brief(
            data["request"],
            data["confirmed"],
            data["unclear"],
            data["missing"],
            data["questions"]
        )

        edited_brief = st.text_area(
            "Review and edit your project brief",
            value=generated,
            height=400,
            key="editable_brief"
        )

        col1, col2 = st.columns(2)

        with col1:
            st.download_button(
                "⬇ Download Project Brief",
                data=edited_brief,
                file_name="BriefReady_Project_Brief.txt",
                mime="text/plain",
                use_container_width=True
            )

        with col2:
            if st.button("🔄 Start New Project", use_container_width=True):
                st.session_state.analysis = None
                st.rerun()

# ---------------- HOW IT WORKS ----------------

elif page == "How It Works":

    st.title("How BriefReady Works")
    st.write("A simple process for turning unclear requests into structured briefs.")

    steps = [
        ("01", "Submit", "Enter the original project request."),
        ("02", "Analyse", "Extract and inspect requirement statements."),
        ("03", "Classify", "Identify confirmed, unclear and missing information."),
        ("04", "Clarify", "Generate questions for the client."),
        ("05", "Generate", "Create an editable structured project brief.")
    ]

    for number, title, description in steps:
        st.markdown(f"""
        <div class="section-card">
            <h3>{number} · {title}</h3>
            <p>{description}</p>
        </div>
        """, unsafe_allow_html=True)

# ---------------- ABOUT ----------------

elif page == "About":

    st.title("About BriefReady")

    st.write("""
    BriefReady is a project requirement clarification system designed
    to reduce misunderstandings between clients and developers.

    It converts vague project requests into structured briefs by
    identifying explicitly stated information, vague statements,
    and information categories that may need further clarification.
    """)

    st.markdown("""
    **Project:** BriefReady

    **Team:** AMIGO

    **Developer:** Praveen A

    **Technology:** Python, Streamlit, HTML and CSS
    """)

    st.info(
        "BriefReady is an assistance tool. Its automated classification "
        "should be reviewed by the user before a project scope is approved."
    )

# ---------------- FOOTER ----------------

st.divider()
st.caption(
    "© 2027 BriefReady | AMIGO | "
    "Predict clarity. Reduce confusion. Build better projects."
)
