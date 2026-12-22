import os
import html
import shutil
import streamlit as st

from pathlib import Path
from io import BytesIO
from dotenv import load_dotenv
from pypdf import PdfReader

from extract_text import extract_documents_with_pages
from chunk_text import create_page_aware_chunks
from create_embeddings import create_embeddings
from subject_index import build_subject_indexes
from subject_search import search_selected_subject
from generate_answer import generate_answer
from subject_manager import create_subject, list_subjects


# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="StudyMate AI",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent.parent
DOCUMENTS_DIR = BASE_DIR / "documents"
DOCUMENTS_DIR.mkdir(parents=True, exist_ok=True)

load_dotenv(BASE_DIR / ".env")
api_key = os.getenv("GROQ_API_KEY")

TOP_K = 3
DISTANCE_THRESHOLD = 1.5


# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>
:root {
    --bg: #0B0B12; --surface: #171522; --surface-light: #201D30;
    --purple: #8B5CF6; --purple-hover: #7545DD;
    --text: #F4F1FF; --muted: #AAA4BD; --border: #302B42;
}

/* Main background */
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
    background: var(--bg) !important;
    color: var(--text) !important;
}
.block-container { padding-top: 4rem !important; padding-bottom: 3rem !important; }
[data-testid="stMain"] p,
[data-testid="stMain"] label,
[data-testid="stMain"] [data-testid="stMarkdownContainer"] { color: var(--text); }

/* Sidebar */
[data-testid="stSidebar"] { background: #14121E !important; border-right: 1px solid var(--border); }
[data-testid="stSidebar"] > div { background: transparent !important; }
[data-testid="stSidebar"] * { color: var(--text); }
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color: var(--muted) !important; }
.brand { color: #FFFFFF; font-size: 27px; font-weight: 800; letter-spacing: -0.8px; padding-top: 12px; }
.brand-caption { color: var(--muted); font-size: 12px; margin-top: 4px; }
[data-testid="stSidebar"] [data-testid="stRadio"] label { padding: 10px 12px; border-radius: 10px; }
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover { background: #29243A; }
[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
    background: #30234C !important; border: 1px solid #6846A9; font-weight: 700;
}

/* Header and sidebar toggle */
header[data-testid="stHeader"] { background: var(--bg) !important; }
[data-testid="stSidebarCollapseButton"] { visibility: visible !important; opacity: 1 !important; }
[data-testid="stSidebarCollapseButton"] button,
[data-testid="stSidebarCollapsedControl"] button,
[data-testid="stExpandSidebarButton"] {
    background: #30234C !important; border: 1px solid var(--purple) !important;
    border-radius: 9px !important; min-width: 42px !important; min-height: 42px !important;
}
[data-testid="stSidebarCollapseButton"] button *,
[data-testid="stSidebarCollapsedControl"] button *,
[data-testid="stExpandSidebarButton"] * { color: #FFFFFF !important; }

/* Headings */
.hero-title { color: #FFFFFF; font-size: 40px; font-weight: 800; text-align: center; margin-top: 10px; }
.hero-description { color: var(--muted); font-size: 15px; text-align: center; max-width: 650px; margin: 8px auto 28px auto; }
.page-title { color: #FFFFFF; font-size: 32px; font-weight: 800; }
.page-description { color: var(--muted); font-size: 14px; margin-bottom: 25px; }
.section-heading { color: #D8C5FF; font-size: 19px; font-weight: 750; margin: 18px 0; }
.welcome-icon {
    background: linear-gradient(135deg, #8B5CF6, #38BDF8);
    width: 76px; height: 76px; border-radius: 23px; margin: 0 auto 20px auto;
    display: flex; align-items: center; justify-content: center; font-size: 36px;
}

/* Buttons */
.stButton > button, .stDownloadButton > button {
    background: var(--surface-light) !important; color: #FFFFFF !important;
    border: 1px solid var(--border) !important; border-radius: 11px !important; min-height: 42px;
}
.stButton > button:hover, .stDownloadButton > button:hover {
    background: #30234C !important; border-color: var(--purple) !important;
}
button[data-testid^="stBaseButton-primary"] { background: var(--purple) !important; border: none !important; }
button[data-testid^="stBaseButton-primary"]:hover { background: var(--purple-hover) !important; }

/* Inputs and dropdowns */
.stTextInput input, .stTextArea textarea {
    background: var(--surface) !important; color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}
.stTextInput input::placeholder, .stTextArea textarea::placeholder {
    color: #8F89A3 !important; -webkit-text-fill-color: #8F89A3 !important;
}
[data-testid="stSelectbox"] > div, [data-testid="stSelectbox"] > div *,
[data-baseweb="popover"] > div, [role="listbox"], [role="listbox"] * {
    background-color: var(--surface) !important; color: #FFFFFF !important;
}

/* Metrics, expanders, uploader, alerts */
div[data-testid="stMetric"] { background: var(--surface); border: 1px solid var(--border); border-radius: 15px; padding: 18px; }
div[data-testid="stExpander"] { background: var(--surface) !important; border: 1px solid var(--border); border-radius: 12px; }
[data-testid="stFileUploaderDropzone"] { background: var(--surface) !important; border: 1px dashed #7552B5 !important; }
[data-testid="stFileUploader"] * { color: #FFFFFF !important; }
[data-testid="stFileUploader"] section div { background-color: transparent !important; }
[data-testid="stFileUploaderDropzone"] button { background: var(--purple) !important; }
[data-testid="stAlert"] * { color: #FFFFFF !important; }
hr { border-color: var(--border) !important; }
.footer { color: #8F89A3; text-align: center; font-size: 12px; padding-top: 35px; }

/* Home boxes: equal size, whole box clickable */
div[class*="st-key-home_"] .stButton button {
    height: 230px; padding: 22px 16px; border-radius: 17px !important;
    flex-direction: column; justify-content: flex-start; gap: 10px;
}
div[class*="st-key-home_"] .stButton button p { white-space: normal !important; text-align: center; font-size: 14px; }
div[class*="st-key-home_"] .stButton button strong { display: block; font-size: 17px; margin-bottom: 8px; }
div[class*="st-key-home_assistant"] button::before { content: "💬"; font-size: 34px; }
div[class*="st-key-home_library"] button::before { content: "📚"; font-size: 34px; }
div[class*="st-key-home_upload"] button::before { content: "📤"; font-size: 34px; }
div[class*="st-key-home_subjects"] button::before { content: "📁"; font-size: 34px; }

/* Windows-style folders */
div[class*="st-key-folder_"] .stButton button {
    background: transparent !important; border: 1px solid transparent !important;
    min-height: 120px; padding: 8px 4px;
    flex-direction: column; justify-content: flex-start; gap: 6px;
}
div[class*="st-key-folder_"] .stButton button::before {
    content: ""; width: 90px; height: 72px; flex-shrink: 0;
    background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 80'%3E%3Cpath fill='%23F5B71B' d='M4 10q0-6 6-6h24l10 9h46q6 0 6 6v12H4z'/%3E%3Crect fill='%23FFD45C' x='4' y='20' width='92' height='56' rx='5'/%3E%3C/svg%3E") center / contain no-repeat;
}
div[class*="st-key-folder_"] .stButton button:hover {
    background: #29243A !important; border-color: var(--purple) !important;
}
div[class*="st-key-folder_"] .stButton button p {
    font-size: 13px; text-align: center; white-space: normal !important; overflow-wrap: anywhere;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. HELPER FUNCTIONS
# ==========================================

def get_pdf_files():
    DOCUMENTS_DIR.mkdir(parents=True, exist_ok=True)
    return sorted(DOCUMENTS_DIR.rglob("*.pdf"))


@st.cache_resource
def load_rag_pipeline():
    documents = extract_documents_with_pages(DOCUMENTS_DIR)
    if not documents:
        raise ValueError("No PDF documents found.")

    all_chunks = create_page_aware_chunks(documents)
    if not all_chunks:
        raise ValueError("No readable text found.")

    model, embeddings = create_embeddings(all_chunks)
    subject_names = list_subjects(DOCUMENTS_DIR)
    subject_indexes = build_subject_indexes(all_chunks, embeddings, subject_names)

    return model, subject_indexes, all_chunks


def navigate_to(page, tab=None):
    """Button callback: runs before the page redraws."""
    st.session_state["page"] = page
    st.session_state.pop("open_subject", None)
    if tab:
        st.session_state["library_tab"] = tab


def quick_search():
    question = st.session_state["home_question"].strip()
    if question:
        st.session_state["pending_question"] = question
        navigate_to("Study Assistant")
    else:
        st.session_state["empty_search"] = True


def open_subject(subject):
    navigate_to("My Library", "Subjects")
    st.session_state["open_subject"] = subject


def show_subject(subject):
    st.button("← Back to subjects", on_click=navigate_to, args=("My Library", "Subjects"))
    section_heading(f"📂 {html.escape(subject)}")

    files = sorted((DOCUMENTS_DIR / subject).rglob("*.pdf"))
    if not files:
        st.info("This folder has no PDFs yet. Upload one, or move one here from Manage Documents.")

    for pdf in files:
        name_col, button_col = st.columns([4, 1])
        name_col.markdown(f"📄 {pdf.name}")
        button_col.download_button(
            "Download",
            data=pdf.read_bytes(),
            file_name=pdf.name,
            mime="application/pdf",
            key=f"download_{pdf}",
            use_container_width=True
        )


def delete_subject_section():
    if not subjects:
        return

    st.divider()
    section_heading("Delete a Subject")

    subject = st.selectbox("Subject to delete", subjects, key="delete_subject_select")
    count = len(list((DOCUMENTS_DIR / subject).rglob("*.pdf")))
    confirmed = st.checkbox(
        f"Permanently delete '{subject}' and its {count} PDF(s).",
        key=f"confirm_subject_{subject}"
    )

    if st.button("Delete Subject", type="primary"):
        if not confirmed:
            st.warning("Please tick the box to confirm.")
            return
        try:
            shutil.rmtree(DOCUMENTS_DIR / subject)
        except OSError as e:
            print("Subject delete error:", e)
            st.error("Unable to delete this subject. Close any open files and try again.")
            return
        load_rag_pipeline.clear()
        st.session_state["flash"] = f"Subject '{subject}' deleted."
        st.rerun()


def check_subject_name(name, existing):
    name = name.strip()
    if not name:
        raise ValueError("Please enter a subject name.")
    if any(c in '<>:"/\\|?*' or ord(c) < 32 for c in name) or name.startswith(".") or name.endswith("."):
        raise ValueError("That name contains characters that folders cannot use.")
    if name.casefold() in [s.casefold() for s in existing + ["All Subjects"]]:
        raise ValueError("That subject name is already in use.")
    return name


def upload_pdf(uploaded_file, selected_subject):
    subject_dir = DOCUMENTS_DIR / selected_subject
    subject_dir.mkdir(parents=True, exist_ok=True)

    filename = Path(uploaded_file.name).name
    save_path = subject_dir / filename

    if save_path.exists():
        raise ValueError("This file already exists in the selected subject.")

    pdf_bytes = uploaded_file.getvalue()
    try:
        reader = PdfReader(BytesIO(pdf_bytes))
        encrypted = reader.is_encrypted
        page_count = 0 if encrypted else len(reader.pages)
        extracted_text = "" if encrypted else "".join(
            page.extract_text() or "" for page in reader.pages
        )
    except Exception as e:
        print("PDF read error:", e)
        raise ValueError("This PDF appears to be damaged and cannot be read.")

    if encrypted:
        raise ValueError("This PDF is password-protected. Upload an unlocked copy.")

    if page_count == 0:
        raise ValueError("This PDF contains no pages.")

    if not extracted_text.strip():
        raise ValueError(
            "This PDF contains no extractable text. "
            "Scanned PDF support is not available yet."
        )

    save_path.write_bytes(pdf_bytes)
    load_rag_pipeline.clear()

    return filename


def section_heading(text):
    st.markdown(f'<div class="section-heading">{text}</div>', unsafe_allow_html=True)


def page_header(title, description):
    st.markdown(f'<div class="page-title">{title}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="page-description">{description}</div>', unsafe_allow_html=True)


def feature_card(icon, title, description):
    st.markdown(
        f'<div class="feature-card">'
        f'<div class="feature-icon">{icon}</div>'
        f'<div class="feature-title">{html.escape(title)}</div>'
        f'<div class="feature-description">{description}</div>'
        f'</div>',
        unsafe_allow_html=True
    )


def subject_cards(subject_list, icon):
    """Small clickable folder icons, six per row."""
    for start in range(0, len(subject_list), 6):
        row = subject_list[start:start + 6]
        for column, subject in zip(st.columns(6), row):
            count = len(list((DOCUMENTS_DIR / subject).rglob("*.pdf")))
            column.button(
                escape_md(subject),
                key=f"folder_{subject}",
                help=f"Open {subject}: {count} PDF(s)",
                use_container_width=True,
                on_click=open_subject,
                args=(subject,)
            )


def escape_md(text):
    for char in "\\`*_[]":
        text = text.replace(char, "\\" + char)
    return text


# ==========================================
# 4. INITIAL STATE AND DATA
# ==========================================

if "page" not in st.session_state:
    st.session_state["page"] = "Home"

subjects = list_subjects(DOCUMENTS_DIR)
pdf_files = get_pdf_files()


# ==========================================
# 5. SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:
    st.markdown('<div class="brand">📚 StudyMate</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="brand-caption">Your AI-powered learning space</div>',
        unsafe_allow_html=True
    )
    st.divider()

    st.caption("WORKSPACE")
    selected_page = st.radio(
        "Navigation",
        ["Home", "Study Assistant", "My Library"],
        key="page",
        label_visibility="collapsed"
    )
    st.divider()

    st.caption("YOUR SUBJECTS")
    if subjects:
        for subject in subjects:
            st.markdown(f"📁 {html.escape(subject)}")
    else:
        st.caption("No subjects created yet.")
    st.divider()

    st.caption("LIBRARY OVERVIEW")
    st.metric("Subjects", len(subjects))
    st.metric("Documents", len(pdf_files))
    st.divider()

    st.caption("StudyMate AI")
    st.caption("Learn smarter. Study better.")


# ==========================================
# 6. LOAD KNOWLEDGE BASE
# ==========================================

model = None
subject_indexes = {}
all_chunks = []

if pdf_files:
    try:
        with st.spinner("Preparing your study library..."):
            model, subject_indexes, all_chunks = load_rag_pipeline()
    except Exception as e:
        print("Knowledge base error:", e)
        st.error("Unable to load your study materials. Please check your PDF documents.")


# ==========================================
# 7. TOP HEADER
# ==========================================

header_left, header_right = st.columns([4, 1])

with header_left:
    st.markdown("**StudyMate AI**  /  Your personal study workspace")

with header_right:
    st.markdown(
        "<div style='text-align:right;color:#496BC2;'>✦ AI Powered</div>",
        unsafe_allow_html=True
    )

st.divider()

# Success message saved before the last rerun
if "flash" in st.session_state:
    st.success(st.session_state.pop("flash"))


# ==========================================
# 8. HOME PAGE
# ==========================================

if selected_page == "Home":
    st.markdown('<div class="welcome-icon">✦</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-title">Welcome to StudyMate!</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="hero-description">Your all-in-one AI study assistant. '
        'Explore your materials, ask questions and learn.</div>',
        unsafe_allow_html=True
    )

    search_col, button_col = st.columns([4, 1])

    with search_col:
        st.text_input(
            "Quick question",
            placeholder="Ask something from your study materials...",
            label_visibility="collapsed",
            key="home_question"
        )

    with button_col:
        st.button("Search ↗", type="primary", use_container_width=True, on_click=quick_search)

    if st.session_state.pop("empty_search", False):
        st.warning("Please enter a question.")

    st.write("")
    st.markdown(
        '<div class="section-heading" style="text-align:center;">Explore StudyMate</div>',
        unsafe_allow_html=True
    )

    cards = [
        ("Study Assistant", "Ask questions and receive AI-powered answers from your materials.",
         "home_assistant", ("Study Assistant",)),
        ("Explore Library", "Browse your uploaded PDFs and organized subject libraries.",
         "home_library", ("My Library",)),
        ("Upload Materials", "Add new PDF study materials to your subject libraries.",
         "home_upload", ("My Library", "Upload Documents")),
        ("Manage Subjects", "Create, organize and delete subject libraries.",
         "home_subjects", ("My Library", "Subjects")),
    ]

    for column, (title, text, key, target) in zip(st.columns(4), cards):
        column.button(
            f"**{title}** {text}",
            key=key,
            use_container_width=True,
            on_click=navigate_to,
            args=target
        )

    st.write("")
    st.divider()
    section_heading("Your Learning Space")

    metric1, metric2, metric3 = st.columns(3)
    metric1.metric("Subject Libraries", len(subjects))
    metric2.metric("Uploaded Documents", len(pdf_files))
    metric3.metric("Processed Chunks", len(all_chunks))

    st.divider()
    section_heading("Your Subject Libraries")

    if subjects:
        subject_cards(subjects, "📂")
    else:
        st.info("Your library is empty. Create a subject and upload your first study document.")


# ==========================================
# 9. STUDY ASSISTANT PAGE
# ==========================================

elif selected_page == "Study Assistant":
    page_header("💬 Study Assistant", "Ask questions and discover answers from your own study materials.")

    if not pdf_files or not all_chunks:
        st.info("Your knowledge base is empty. Upload study materials from My Library first.")
        st.button("Go to My Library", type="primary", on_click=navigate_to, args=("My Library",))

    else:
        selected_search_subject = st.selectbox(
            "Search scope",
            ["All Subjects"] + subjects,
            key="assistant_subject"
        )

        section_heading("What would you like to learn today?")

        # Transfer the Home page question before the text area is created
        if "pending_question" in st.session_state:
            st.session_state["assistant_question"] = st.session_state.pop("pending_question")

        question = st.text_area(
            "Your question",
            placeholder="Example: Explain overfitting with a simple example...",
            height=120,
            key="assistant_question"
        )

        if st.button("✦ Ask StudyMate", type="primary", use_container_width=True):
            if not question.strip():
                st.warning("Please enter a question.")

            elif not api_key:
                st.error("Groq API key not found. Please check your .env file.")

            elif (selected_search_subject != "All Subjects"
                    and selected_search_subject not in subject_indexes):
                st.warning(f"No documents found in {selected_search_subject}.")

            else:
                try:
                    with st.spinner("Searching your study materials..."):
                        retrieved_results = search_selected_subject(
                            question=question,
                            model=model,
                            subject_indexes=subject_indexes,
                            selected_subject=selected_search_subject,
                            top_k=TOP_K
                        )

                    matched_chunks = [
                        result for result in retrieved_results
                        if result["distance"] <= DISTANCE_THRESHOLD
                    ]

                    st.divider()

                    if not matched_chunks:
                        st.warning("Information not found in your available study materials.")

                    else:
                        context = ""
                        sources = []

                        for chunk in matched_chunks:
                            context += (
                                f"\nSource: {chunk['source']}\n"
                                f"Page: {chunk['page']}\n"
                                f"Content: {chunk['text']}\n"
                            )
                            reference = f"{chunk['source']} - Page {chunk['page']}"
                            if reference not in sources:
                                sources.append(reference)

                        with st.spinner("Preparing your answer..."):
                            answer = generate_answer(question, context)

                        section_heading("✨ StudyMate Answer")
                        st.markdown(answer)
                        st.divider()
                        section_heading("📄 Sources and References")

                        for chunk in matched_chunks:
                            with st.expander(f"{chunk['source']} | Page {chunk['page']}"):
                                st.write(chunk["text"])

                        for source in sources:
                            st.write("📄", source)

                except Exception as e:
                    print("Study Assistant error:", e)
                    st.error("Unable to process your question. Please try again.")


# ==========================================
# 10. MY LIBRARY PAGE
# ==========================================

elif selected_page == "My Library":
    page_header("📚 My Library", "Organize your subjects and manage your PDF study materials.")

    library_tabs = ["Subjects", "Upload Documents", "Manage Documents"]

    # Restore the requested library section
    if "library_tab" in st.session_state:
        requested_tab = st.session_state.pop("library_tab")
        if requested_tab in library_tabs:
            st.session_state["library_navigation"] = requested_tab

    if st.session_state.get("library_navigation") not in library_tabs:
        st.session_state["library_navigation"] = "Subjects"

    for column, tab in zip(st.columns(3), library_tabs):
        column.button(
            tab,
            key=f"tab_{tab}",
            type="primary" if st.session_state["library_navigation"] == tab else "secondary",
            use_container_width=True,
            on_click=navigate_to,
            args=("My Library", tab)
        )

    active_tab = st.session_state["library_navigation"]

    st.divider()

    if active_tab == "Subjects" and st.session_state.get("open_subject") in subjects:
        show_subject(st.session_state["open_subject"])

    elif active_tab == "Subjects":
        section_heading("Create a New Subject")

        with st.form("create_subject_form"):
            new_subject = st.text_input("Subject name", placeholder="Example: Computer Networks")

            if st.form_submit_button("＋ Create Subject", type="primary"):
                try:
                    new_subject = check_subject_name(new_subject, subjects)
                    create_subject(new_subject, DOCUMENTS_DIR)
                    load_rag_pipeline.clear()
                    st.session_state["flash"] = f"Subject '{new_subject.strip()}' created successfully!"
                    st.rerun()
                except ValueError as e:
                    st.warning(str(e))

        st.divider()
        section_heading("Available Subject Libraries")

        if subjects:
            subject_cards(subjects, "📁")
        else:
            st.info("No subjects created yet. Create your first subject above.")

        delete_subject_section()

    elif active_tab == "Upload Documents":
        section_heading("Upload Study Materials")

        if subjects:
            selected_upload_subject = st.selectbox(
                "Choose a subject",
                subjects,
                key="library_upload_subject"
            )

            uploaded_file = st.file_uploader(
                "Drop your PDF here or browse files",
                type=["pdf"],
                key=f"library_pdf_upload_{st.session_state.get('upload_count', 0)}"
            )

            if uploaded_file is not None:
                st.info(f"Selected: {uploaded_file.name}")

                if st.button("Upload Document", type="primary", use_container_width=True):
                    try:
                        filename = upload_pdf(uploaded_file, selected_upload_subject)
                        st.session_state["flash"] = f"{filename} uploaded to {selected_upload_subject}!"
                        # A new key gives an empty upload box
                        st.session_state["upload_count"] = st.session_state.get("upload_count", 0) + 1
                        st.rerun()
                    except ValueError as e:
                        st.warning(str(e))
                    except Exception as e:
                        print("PDF upload error:", e)
                        st.error("Unable to upload this document. Please check the PDF file.")

        else:
            st.warning("Create a subject before uploading documents.")

    elif active_tab == "Manage Documents":
        section_heading("Your Uploaded Documents")

        if pdf_files:
            pdf_options = {
                pdf.relative_to(DOCUMENTS_DIR).as_posix(): pdf
                for pdf in pdf_files
            }

            for relative_path in pdf_options:
                st.write("📄", relative_path)

            st.divider()

            selected_pdf = st.selectbox(
                "Select a document",
                list(pdf_options.keys()),
                key="delete_document_select"
            )

            if subjects:
                target_subject = st.selectbox("Move to subject", subjects, key="move_target")

                if st.button("Move Document"):
                    source = pdf_options[selected_pdf]
                    destination = DOCUMENTS_DIR / target_subject / source.name

                    if destination == source:
                        st.info(f"{source.name} is already in {target_subject}.")
                    elif destination.exists():
                        st.warning(f"{target_subject} already has a file with this name.")
                    else:
                        try:
                            source.rename(destination)
                        except OSError as e:
                            print("Move error:", e)
                            st.error("Unable to move this file. Close it if it is open and try again.")
                        else:
                            load_rag_pipeline.clear()
                            st.session_state["flash"] = f"{source.name} moved to {target_subject}!"
                            st.rerun()

                st.divider()

            confirm_delete = st.checkbox(
                "I confirm that I want to delete this document.",
                key=f"confirm_{selected_pdf}"
            )

            if st.button("Delete Selected Document", type="primary"):
                if not confirm_delete:
                    st.warning("Please confirm before deleting.")
                else:
                    try:
                        pdf_options[selected_pdf].unlink(missing_ok=True)
                        load_rag_pipeline.clear()
                        st.session_state["flash"] = f"{selected_pdf} deleted successfully!"
                        st.rerun()
                    except OSError as e:
                        print("Delete error:", e)
                        st.error("Unable to delete this document.")

        else:
            st.info("No documents have been uploaded yet.")


# ==========================================
# 11. FOOTER
# ==========================================

st.markdown(
    '<div class="footer">StudyMate AI · Your personal learning workspace</div>',
    unsafe_allow_html=True
)
