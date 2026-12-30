import os
import html
import shutil
import json
import uuid
import re
import base64
from pathlib import Path
from io import BytesIO

import streamlit as st
import streamlit.components.v1 as components
from dotenv import load_dotenv
from pypdf import PdfReader
from fpdf import FPDF

from extract_text import extract_documents_with_pages
from ocr_utils import extract_text_from_image
from chunk_text import create_page_aware_chunks
from create_embeddings import create_embeddings
from subject_index import build_subject_indexes
from subject_search import search_selected_subject
from generate_answer import generate_answer
from subject_manager import create_subject, list_subjects
import importlib
import ui_theme

importlib.reload(ui_theme)
from ui_theme import (
    SVG_ICONS,
    WELCOME_HERO_ILLUSTRATION,
    inject_styles,
    render_banner,
    render_brand_card,
    render_empty_dashed,
    render_footer,
    render_kpi_grid,
    render_section_heading,
    render_side_stats,
    render_sidebar_controller,
    render_topbar,
)


# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================
BASE_DIR = Path(__file__).resolve().parent.parent
DOCUMENTS_DIR = BASE_DIR / "documents"
DOCUMENTS_DIR.mkdir(parents=True, exist_ok=True)

LOGO_PATH = BASE_DIR / "logo.png"
st.set_page_config(
    page_title="StudyMate AI",
    page_icon=str(LOGO_PATH) if LOGO_PATH.is_file() else "🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

load_dotenv(BASE_DIR / ".env")
api_key = os.getenv("GROQ_API_KEY")

HISTORY_FILE = BASE_DIR / "chat_history.json"
TOP_K = 3
DISTANCE_THRESHOLD = 1.5

MARK_STYLES = {
    2: "a definition or direct answer in 2 to 4 sentences, about 40 words",
    3: "a short explanation with 3 key points, about 75 words",
    5: "a brief introduction and about 5 explained points, about 200 words",
    10: "a detailed answer with headings, points and an example, about 400 words",
    13: "a full answer with introduction, headed sections, an example and conclusion, about 550 words",
    16: "a full answer with introduction, headed sections, examples and conclusion, about 700 words",
}


# ==========================================
# 2. DATA & PIPELINE HELPERS
# ==========================================
@st.cache_data
def load_logo_b64():
    if LOGO_PATH.is_file():
        return base64.b64encode(LOGO_PATH.read_bytes()).decode()
    return ""


def get_pdf_files():
    DOCUMENTS_DIR.mkdir(parents=True, exist_ok=True)
    return sorted(DOCUMENTS_DIR.rglob("*.pdf"))


def format_file_size(num_bytes):
    if num_bytes < 1024:
        return f"{num_bytes} B"
    if num_bytes < 1024 * 1024:
        return f"{num_bytes / 1024:.1f} KB"
    return f"{num_bytes / (1024 * 1024):.2f} MB"


def count_subject_pdfs(subject):
    return len(list((DOCUMENTS_DIR / subject).rglob("*.pdf")))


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


def navigate_to(page, tab=None, upload_subject=None):
    """Button callback: runs before the page redraws."""
    st.session_state["page"] = page
    st.session_state.pop("open_subject", None)

    if tab:
        st.session_state["library_tab"] = tab

    if upload_subject:
        st.session_state["library_upload_subject"] = upload_subject


def quick_search():
    question = st.session_state.get("home_question", "").strip()

    if question:
        st.session_state["pending_question"] = question
        st.session_state["assistant_subject"] = st.session_state.get("home_subject", "All Subjects")
        st.session_state["assistant_marks"] = st.session_state.get("home_marks", None)
        st.session_state["chat_id"] = None
        navigate_to("Study Assistant")
    else:
        st.session_state["empty_search"] = True


def ask_prompt_chip(prompt_text):
    st.session_state["pending_question"] = prompt_text


def open_subject(subject):
    navigate_to("My Library", "Subjects")
    st.session_state["open_subject"] = subject


def escape_md(text):
    for char in "\\`*_[]":
        text = text.replace(char, "\\" + char)
    return text


def check_subject_name(name, existing):
    name = name.strip()

    if not name:
        raise ValueError("Please enter a subject name.")

    if (
        any(c in '<>:"/\\|?*' or ord(c) < 32 for c in name)
        or name.startswith(".")
        or name.endswith(".")
    ):
        raise ValueError("That name contains characters that folders cannot use.")

    if name.casefold() in [s.casefold() for s in existing + ["All Subjects"]]:
        raise ValueError("That subject name is already in use.")

    return name


def upload_pdf(uploaded_file, selected_subject):
    """Save a PDF and identify pages that will need RapidOCR."""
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
        textless_pages = (
            []
            if encrypted
            else [
                number
                for number, page in enumerate(reader.pages, start=1)
                if not (page.extract_text() or "").strip()
            ]
        )
    except Exception as e:
        print("PDF read error:", e)
        raise ValueError("This PDF appears to be damaged and cannot be read.")

    if encrypted:
        raise ValueError("This PDF is password-protected. Upload an unlocked copy.")

    if page_count == 0:
        raise ValueError("This PDF contains no pages.")

    note = ""
    if textless_pages:
        note = f" {len(textless_pages)} of {page_count} page(s) will be processed using RapidOCR."

    save_path.write_bytes(pdf_bytes)
    load_rag_pipeline.clear()

    return filename, note


def load_chats():
    try:
        return json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}
    except ValueError:
        HISTORY_FILE.replace(HISTORY_FILE.with_suffix(".bak"))
        return {}


def save_chats(chats):
    temp = HISTORY_FILE.with_suffix(".tmp")
    temp.write_text(
        json.dumps(chats, ensure_ascii=False, default=str),
        encoding="utf-8",
    )
    temp.replace(HISTORY_FILE)


def open_chat(chat_id):
    """Pass None to start a new chat."""
    st.session_state["chat_id"] = chat_id
    navigate_to("Study Assistant")


def delete_chat(chat_id):
    chats = load_chats()
    chats.pop(chat_id, None)
    save_chats(chats)

    if st.session_state.get("chat_id") == chat_id:
        st.session_state["chat_id"] = None


def read_question_image(image_file):
    """Read an uploaded question image using RapidOCR."""
    try:
        text = extract_text_from_image(image_file)
    except Exception as e:
        print("Image OCR error:", e)
        raise ValueError("Unable to read this image. Try a clear PNG or JPG.")

    if not text:
        raise ValueError("No text found in this image. Try a sharper, well-lit photo.")

    return text


def answer_subject(reply):
    """Subject chosen for the question, else the folder of the best-matching PDF."""
    subject = reply.get("subject")

    if subject and subject != "All Subjects":
        return subject

    name = Path(reply["chunks"][0]["source"]).name

    for pdf in get_pdf_files():
        if pdf.name == name:
            return pdf.relative_to(DOCUMENTS_DIR).parts[0]

    return "Other"


def group_by_subject(chats):
    grouped = {}

    for chat in chats.values():
        question = ""
        for message in chat["messages"]:
            if message["role"] == "user":
                question = message["content"]
            elif message.get("chunks"):
                label = f" ({message['marks']} marks)" if message.get("marks") else ""
                grouped.setdefault(answer_subject(message), []).append(
                    (question + label, message["content"])
                )

    return grouped


def make_answers_pdf(grouped):
    """Build a PDF of questions and answers, one section per subject."""
    pdf = FPDF()
    pdf.add_page()

    arial = Path("C:/Windows/Fonts/arial.ttf")
    if arial.exists():
        pdf.add_font("body", "", str(arial))
        font = "body"
    else:
        font = "Helvetica"

    def write(text, size=11):
        if font == "Helvetica":
            text = text.encode("latin-1", "replace").decode("latin-1")
        pdf.set_font(font, size=size)
        pdf.multi_cell(0, size * 0.55, text, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(2)

    def clean(text):
        return re.sub(r"\*\*|`|^#+\s*", "", text, flags=re.MULTILINE)

    write("StudyMate AI - Questions and Answers", 18)

    for subject in sorted(grouped):
        pdf.ln(4)
        write(subject, 15)
        for number, (question, answer) in enumerate(grouped[subject], start=1):
            write(f"Q{number}. {clean(question)}", 12)
            write(clean(answer))
            pdf.ln(3)

    return bytes(pdf.output())


def answer_question(question, scope, marks=None):
    # Marks typed in the question override the dropdown
    typed_marks = re.search(
        r"\b(\d{1,2})(?:m\b|\s*-?\s*marks?\b)",
        question,
        re.IGNORECASE,
    )
    if typed_marks:
        marks = int(typed_marks.group(1))

    reply = {
        "role": "assistant",
        "content": "",
        "chunks": [],
        "subject": scope,
    }

    if not api_key:
        reply["content"] = "Groq API key not found. Please check your .env file."
    elif scope != "All Subjects" and scope not in subject_indexes:
        reply["content"] = f"No documents found in {scope}."
    else:
        try:
            results = search_selected_subject(
                question=question,
                model=model,
                subject_indexes=subject_indexes,
                selected_subject=scope,
                top_k=TOP_K * 2 if marks and marks >= 5 else TOP_K,
            )

            chunks = [r for r in results if r["distance"] <= DISTANCE_THRESHOLD]

            if not chunks:
                reply["content"] = "Information not found in your available study materials."
            else:
                context = "".join(
                    f"\nSource: {c['source']}\nPage: {c['page']}\nContent: {c['text']}\n"
                    for c in chunks
                )

                prompt = question
                if marks:
                    style = MARK_STYLES.get(
                        marks,
                        f"an answer with length and detail suited to {marks} marks",
                    )
                    prompt += (
                        f"\n\nThis is a {marks}-mark exam question. "
                        f"Write {style}. "
                        "Use only the study material provided. "
                        "The length is a target, not a minimum: "
                        "never pad or invent content. "
                        "If the material cannot support a full answer, "
                        "give what it does support, then end with a line "
                        "starting 'Note:' saying it is not enough for "
                        f"{marks} marks and naming what is missing."
                    )
                    reply["marks"] = marks

                answer = generate_answer(prompt, context)

                if answer.strip().lower().startswith("information not found"):
                    reply["content"] = "Information not found in your available study materials."
                else:
                    reply["content"] = answer
                    reply["chunks"] = [
                        {
                            "source": c["source"],
                            "page": c["page"],
                            "text": c["text"],
                        }
                        for c in chunks
                    ]
        except Exception as e:
            print("Study Assistant error:", e)
            reply["content"] = "Unable to process your question. Please try again."

    return reply


# ==========================================
# 3. REUSABLE UI HELPERS
# ==========================================
def show_reply(reply):
    badges = []
    if reply.get("subject") and reply.get("subject") != "All Subjects":
        badges.append(f'<span class="sm-msg-badge">{html.escape(reply["subject"])}</span>')
    if reply.get("marks"):
        badges.append(f'<span class="sm-msg-badge marks">{reply["marks"]} marks</span>')

    st.markdown(
        f'<div class="sm-turn-ai-head">'
        f'<span class="sm-ai-dot"></span>'
        f'<span class="sm-turn-label">AI</span>'
        f'{"".join(badges)}'
        f'</div>',
        unsafe_allow_html=True,
    )

    st.markdown(reply["content"])

    if reply.get("chunks"):
        st.markdown('<div class="sm-sources-label">Sources cited</div>', unsafe_allow_html=True)
        for chunk in reply["chunks"]:
            with st.expander(f"- {chunk['source']}, Page {chunk['page']}"):
                st.write(chunk["text"])


def show_message(message):
    if message["role"] == "user":
        safe_text = html.escape(message["content"]).replace("\n", "<br>")
        st.markdown(
            f'<div class="sm-turn-user sm-anim-fade">'
            f'<div class="sm-turn-label">USER</div>'
            f'<div class="sm-user-bubble">{safe_text}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )
    else:
        with st.container(key=f"ai_msg_{uuid.uuid4().hex[:8]}"):
            show_reply(message)


def render_subject_cards(subject_list, columns_per_row=4, key_prefix="folder"):
    """Responsive clickable subject folder cards."""
    for start in range(0, len(subject_list), columns_per_row):
        row = subject_list[start : start + columns_per_row]
        cols = st.columns(columns_per_row, gap="small")
        for offset, (column, subject) in enumerate(zip(cols, row)):
            idx = start + offset
            count = count_subject_pdfs(subject)
            pdf_label = f"{count} PDF" if count == 1 else f"{count} PDFs"
            column.button(
                f"{escape_md(subject)}\n\n{pdf_label}",
                key=f"{key_prefix}_{idx}",
                help=f"Open {subject} ({pdf_label})",
                use_container_width=True,
                on_click=open_subject,
                args=(subject,),
            )


def render_document_row(pdf_path, subject_name=None, key_suffix=""):
    """Clean card row for a single PDF document with metadata & download."""
    size_str = format_file_size(pdf_path.stat().st_size) if pdf_path.exists() else ""
    subject_badge = f'<span class="sm-badge">{html.escape(subject_name)}</span>' if subject_name else ""

    with st.container(border=True):
        info_col, btn_col = st.columns([4, 1], vertical_alignment="center")
        with info_col:
            st.markdown(
                f'<div class="sm-doc-meta">'
                f'<div class="sm-doc-icon">PDF</div>'
                f'<div class="sm-doc-info">'
                f'<div class="sm-doc-name">{html.escape(pdf_path.name)}</div>'
                f'<div class="sm-doc-sub">{subject_badge}<span>{html.escape(size_str)}</span></div>'
                f'</div>'
                f'</div>',
                unsafe_allow_html=True,
            )
        with btn_col:
            st.download_button(
                "Download",
                icon=":material/download:",
                data=pdf_path.read_bytes(),
                file_name=pdf_path.name,
                mime="application/pdf",
                key=f"dl_{key_suffix}_{pdf_path.as_posix()}",
                use_container_width=True,
            )


def show_subject(subject):
    nav_left, nav_right = st.columns([2, 2], vertical_alignment="center")
    with nav_left:
        st.button(
            "Back to Subjects",
            icon=":material/arrow_back:",
            key="back_to_subjects_btn",
            on_click=navigate_to,
            args=("My Library", "Subjects"),
        )
    with nav_right:
        _, right_inner = st.columns([1, 2])
        right_inner.button(
            "Upload PDF here",
            icon=":material/upload_file:",
            type="primary",
            key="upload_to_current_subject",
            use_container_width=True,
            on_click=navigate_to,
            args=("My Library", "Upload Documents", subject),
        )

    files = sorted((DOCUMENTS_DIR / subject).rglob("*.pdf"))
    pdf_count = len(files)
    render_section_heading(
        subject,
        f"{pdf_count} document{'s' if pdf_count != 1 else ''}",
    )

    if not files:
        st.info("This subject folder has no PDFs yet. Upload one or move an existing document here from Manage Documents.")
        return

    for idx, pdf in enumerate(files):
        render_document_row(pdf, key_suffix=f"sub_{idx}")


def delete_subject_section(subject_list):
    if not subject_list:
        return

    st.write("")
    with st.expander("Danger Zone · Delete a subject folder"):
        st.markdown(
            '<div class="sm-danger-banner">'
            'Deleting a subject permanently removes the folder and all PDF files inside it. This action cannot be undone.'
            '</div>',
            unsafe_allow_html=True,
        )

        subject = st.selectbox(
            "Subject to delete",
            subject_list,
            key="delete_subject_select",
        )
        count = count_subject_pdfs(subject)
        confirmed = st.checkbox(
            f"I confirm that I want to permanently delete '{subject}' and its {count} PDF(s).",
            key=f"confirm_subject_{subject}",
        )

        with st.container(key="danger_delete_subject"):
            if st.button(
                "Delete Subject",
                icon=":material/delete:",
                type="primary",
                key="btn_delete_subject",
            ):
                if not confirmed:
                    st.warning("Please tick the confirmation checkbox before deleting.")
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


# ==========================================
# 4. INITIAL STATE & LIGHTWEIGHT DATA
# ==========================================
VALID_PAGES = ("Welcome", "Dashboard", "Study Assistant", "My Library")
if "page" not in st.session_state or st.session_state["page"] not in VALID_PAGES:
    st.session_state["page"] = "Welcome"

selected_page = st.session_state["page"]
subjects = list_subjects(DOCUMENTS_DIR)
pdf_files = get_pdf_files()
saved_chats = load_chats()
logo_b64 = load_logo_b64()

inject_styles(hide_sidebar=(selected_page == "Welcome"))


# ==========================================
# 5. WELCOME / LANDING PAGE (Pixel-Perfect Reference)
# ==========================================
if selected_page == "Welcome":
    book_logo = f'<span class="sm-w-logo-box">{SVG_ICONS["book"]}</span>'
    header_logo = (
        f'<img src="data:image/png;base64,{logo_b64}" class="sm-w-logo-img" alt="StudyMate AI logo">'
        if logo_b64
        else book_logo
    )

    # White Header / Navigation Bar
    with st.container(key="welcome_header_bar"):
        nav_left, nav_right = st.columns([2, 2], vertical_alignment="center")
        with nav_left:
            st.markdown(
                f'<div id="top" style="display:flex;align-items:center;gap:10px;">'
                f'{header_logo}'
                f'<div class="sm-w-brand-text">StudyMate <span>AI</span></div>'
                f'</div>',
                unsafe_allow_html=True,
            )
        with nav_right:
            st.markdown(
                '<nav class="sm-w-nav-links" aria-label="Primary" style="justify-content:flex-end;">'
                '<a href="#why-studymate">Features</a>'
                '<a href="#how-it-works">How it works</a>'
                '<button type="button" id="sm-welcome-theme-toggle" class="sm-theme-toggle" '
                'aria-label="Switch to dark mode" aria-pressed="false" title="Switch to dark mode"></button>'
                '</nav>',
                unsafe_allow_html=True,
            )

    # Split 2-column Hero Card
    with st.container(border=True, key="welcome_hero_card"):
        hero_left, hero_right = st.columns([1.02, 0.98], vertical_alignment="center", gap="large")
        with hero_left:
            st.markdown(
                f'<div class="sm-w-left">'
                f'<div class="sm-w-badge">{SVG_ICONS["spark"]} AI-Powered Personal Study Companion</div>'
                f'<h1 class="sm-w-title">'
                f'<span class="sm-sr-only">Study smarter. Not harder.</span>'
                f'<span class="sm-type-row" aria-hidden="true">'
                f'<span class="sm-type-slot">'
                f'<span class="sm-type-ghost">Study smarter.</span>'
                f'<span class="sm-type-live sm-type-1">Study smarter.</span>'
                f'</span>'
                f'</span>'
                f'<span class="sm-type-row" aria-hidden="true">'
                f'<span class="sm-type-slot">'
                f'<span class="sm-type-ghost accent">Not harder.</span>'
                f'<span class="sm-type-live sm-type-2 accent">Not harder.</span>'
                f'</span>'
                f'</span>'
                f'</h1>'
                f'<p class="sm-w-desc">'
                f'Turn your PDFs into a study companion. Ask questions, get page-cited answers, '
                f'and make revision feel a little less like work.'
                f'</p>'
                f'</div>',
                unsafe_allow_html=True,
            )
            st.button(
                "Welcome to Dashboard",
                icon=":material/arrow_forward:",
                icon_position="right",
                type="primary",
                key="welcome_to_dashboard",
                on_click=navigate_to,
                args=("Dashboard",),
            )
        with hero_right:
            st.markdown(
                f'<div class="sm-w-illus">{WELCOME_HERO_ILLUSTRATION}</div>',
                unsafe_allow_html=True,
            )

    # Feature Highlights Strip
    st.markdown(
        f'<div class="sm-cap-strip">'
        f'<div class="sm-cap-item">{SVG_ICONS["book"]}<span>Grounded in your own PDFs</span></div>'
        f'<div class="sm-cap-item">{SVG_ICONS["scan"]}<span>Built-in OCR for scanned pages</span></div>'
        f'<div class="sm-cap-item">{SVG_ICONS["file_search"]}<span>Subject-wise search</span></div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    # Features Section
    st.markdown(
        '<div id="why-studymate">'
        '<div class="sm-w-sec-kicker">WHY STUDYMATE AI</div>'
        '<h2 class="sm-w-sec-title">Built for better study sessions</h2>'
        '<p class="sm-w-sec-sub">Less time searching. More time understanding.</p>'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        f'<div class="sm-feat-grid">'
        f'<div class="sm-feat-card">'
        f'<div class="sm-icon-box">{SVG_ICONS["shield"]}</div>'
        f'<div class="sm-feat-title">Answers you can verify</div>'
        f'<p class="sm-feat-desc">Go straight to the cited file and page. Every excerpt is grounded in the materials you upload.</p>'
        f'</div>'
        f'<div class="sm-feat-card">'
        f'<div class="sm-icon-box teal">{SVG_ICONS["scan"]}</div>'
        f'<div class="sm-feat-title">Make scanned PDFs searchable</div>'
        f'<p class="sm-feat-desc">Built-in OCR reads supported scanned pages so your printed notes can join the rest of your library.</p>'
        f'</div>'
        f'<div class="sm-feat-card">'
        f'<div class="sm-icon-box purple">{SVG_ICONS["cap"]}</div>'
        f'<div class="sm-feat-title">Revise for your exam</div>'
        f'<p class="sm-feat-desc">Choose a short or detailed marks format, then export your cited answers to a revision PDF.</p>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    # How It Works Section
    st.markdown(
        f'<div id="how-it-works" class="sm-how-wrap">'
        f'<div class="sm-how-head">'
        f'<div>'
        f'<div class="sm-w-sec-kicker" style="text-align:left;margin-bottom:4px;">FROM NOTES TO ANSWERS</div>'
        f'<h3 class="sm-w-how-title">How it works</h3>'
        f'</div>'
        f'<a class="sm-how-back" href="#top">Back to the top ↑</a>'
        f'</div>'
        f'<div class="sm-steps-grid">'
        f'<div class="sm-step-card">'
        f'<div class="sm-step-top"><span class="sm-step-icon">{SVG_ICONS["folder_plus"]}</span><span class="sm-step-num">01</span></div>'
        f'<div class="sm-step-title">Create subjects</div>'
        f'<div class="sm-step-desc">Give each course its own space.</div>'
        f'</div>'
        f'<div class="sm-step-card">'
        f'<div class="sm-step-top"><span class="sm-step-icon">{SVG_ICONS["upload"]}</span><span class="sm-step-num">02</span></div>'
        f'<div class="sm-step-title">Upload PDFs</div>'
        f'<div class="sm-step-desc">Add lecture notes, slides, or readings.</div>'
        f'</div>'
        f'<div class="sm-step-card">'
        f'<div class="sm-step-top"><span class="sm-step-icon">{SVG_ICONS["chat"]}</span><span class="sm-step-num">03</span></div>'
        f'<div class="sm-step-title">Ask anything</div>'
        f'<div class="sm-step-desc">Find relevant passages and page references.</div>'
        f'</div>'
        f'<div class="sm-step-card">'
        f'<div class="sm-step-top"><span class="sm-step-icon">{SVG_ICONS["download"]}</span><span class="sm-step-num">04</span></div>'
        f'<div class="sm-step-title">Revise &amp; export</div>'
        f'<div class="sm-step-desc">Keep cited answers in one study PDF.</div>'
        f'</div>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    # Minimal Footer
    with st.container(key="welcome_footer_bar"):
        f_left, f_mid, f_right = st.columns([1.4, 2.4, 1.2], vertical_alignment="center")
        with f_left:
            st.markdown(
                f'<div style="display:flex;align-items:center;gap:9px;">'
                f'{header_logo}'
                f'<div class="sm-w-brand-text" style="font-size:15px;">StudyMate <span>AI</span></div>'
                f'</div>',
                unsafe_allow_html=True,
            )
        with f_mid:
            st.markdown(
                f'<div class="sm-w-footer-note">'
                f'<span class="sm-w-footer-check">{SVG_ICONS["check"]}</span>'
                f'A smarter way to study your own materials.'
                f'</div>',
                unsafe_allow_html=True,
            )
        with f_right:
            st.button(
                "Open workspace",
                icon=":material/chevron_right:",
                icon_position="right",
                key="welcome_footer_open",
                on_click=navigate_to,
                args=("Dashboard",),
            )

    components.html(
        r"""
        <script>
        (function() {
            const win = window.parent;
            const doc = win.document;

            try {
                if ('scrollRestoration' in win.history) {
                    win.history.scrollRestoration = 'manual';
                }
            } catch (e) {}

            const resetToTop = () => {
                if (win.__smWelcomeAnchorClicked) return;
                if (win.location.hash) {
                    try {
                        win.history.replaceState(null, '', win.location.pathname + win.location.search);
                    } catch (e) {}
                }
                const main = doc.querySelector('[data-testid="stMain"]');
                if (main) main.scrollTop = 0;
                doc.documentElement.scrollTop = 0;
                doc.body.scrollTop = 0;
                win.scrollTo(0, 0);
            };

            if (!win.__smWelcomeAnchorInit) {
                win.__smWelcomeAnchorInit = true;
                doc.addEventListener('click', new win.Function(
                    'e',
                    "var a = e.target && e.target.closest && e.target.closest('a[href^=\"#\"]');" +
                    "if (a) { window.__smWelcomeAnchorClicked = true; }"
                ), true);
            }

            if (win.__smLastPage !== 'Welcome') {
                win.__smLastPage = 'Welcome';
                win.__smWelcomeAnchorClicked = false;
                resetToTop();
                setTimeout(resetToTop, 100);
                setTimeout(resetToTop, 300);
                setTimeout(resetToTop, 600);
            }
        })();
        </script>
        """,
        height=0,
    )
    st.stop()


# ==========================================
# 6. SIDEBAR NAVIGATION (APP SCREENS)
# ==========================================
def toggle_sidebar_list(state_key):
    st.session_state[state_key] = not st.session_state.get(state_key, False)


with st.sidebar:
    render_brand_card(logo_b64)

    show_all_chats = st.session_state.get("sidebar_show_all_chats", False)
    show_all_subjects = st.session_state.get("sidebar_show_all_subjects", False)
    ordered_chats = list(reversed(list(saved_chats.items())))
    visible_chats = ordered_chats if show_all_chats else ordered_chats[:5]
    visible_subjects = subjects if show_all_subjects else subjects[:5]

    with st.container(key="side_scroll_area"):
        st.markdown('<div class="sm-side-label">Workspace</div>', unsafe_allow_html=True)

        nav_items = [
            ("Dashboard", ":material/grid_view:", "nav_dashboard"),
            ("Study Assistant", ":material/auto_awesome:", "nav_assistant"),
            ("My Library", ":material/folder:", "nav_library"),
            ("Welcome", ":material/home:", "nav_welcome"),
        ]

        for label, icon, key in nav_items:
            display_label = "Welcome Page" if label == "Welcome" else label
            st.button(
                display_label,
                icon=icon,
                key=key,
                type="primary" if selected_page == label else "secondary",
                use_container_width=True,
                on_click=navigate_to,
                args=(label,),
            )

        st.divider()

        st.markdown('<div class="sm-side-label">Chat History</div>', unsafe_allow_html=True)

        st.button(
            "New Chat",
            icon=":material/add:",
            key="new_chat",
            on_click=open_chat,
            args=(None,),
            use_container_width=True,
        )

        st.markdown(
            '<button type="button" class="sm-rail-trigger" data-sm-flyout="chats" '
            'aria-label="Chat History" aria-haspopup="menu" aria-expanded="false">'
            '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round"><path d="M3 12a9 9 0 1 0 3-6.7L3 8"/>'
            '<path d="M3 3v5h5"/><path d="M12 7v5l4 2"/></svg></button>',
            unsafe_allow_html=True,
        )

        if not ordered_chats:
            st.caption("No saved conversations yet.")
        else:
            for chat_id, chat in visible_chats:
                title_col, delete_col = st.columns([5, 1], vertical_alignment="center")
                title_col.button(
                    escape_md(chat.get("title") or "Untitled chat"),
                    key=f"chat_{chat_id}",
                    type="primary" if chat_id == st.session_state.get("chat_id") else "secondary",
                    on_click=open_chat,
                    args=(chat_id,),
                    use_container_width=True,
                )
                delete_col.button(
                    "",
                    icon=":material/close:",
                    key=f"del_{chat_id}",
                    help="Delete conversation",
                    on_click=delete_chat,
                    args=(chat_id,),
                )
            if len(ordered_chats) > 5:
                st.button(
                    "See less" if show_all_chats else "See more...",
                    key="side_toggle_chats",
                    on_click=toggle_sidebar_list,
                    args=("sidebar_show_all_chats",),
                    use_container_width=True,
                )

        st.divider()

        st.markdown('<div class="sm-side-label">Your Subjects</div>', unsafe_allow_html=True)

        st.markdown(
            '<button type="button" class="sm-rail-trigger" data-sm-flyout="subjects" '
            'aria-label="Your Subjects" aria-haspopup="menu" aria-expanded="false">'
            '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round"><path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"/></svg></button>',
            unsafe_allow_html=True,
        )

        if subjects:
            for idx, subject in enumerate(visible_subjects):
                st.button(
                    escape_md(subject),
                    icon=":material/folder:",
                    key=f"side_sub_{idx}",
                    use_container_width=True,
                    on_click=open_subject,
                    args=(subject,),
                )
            if len(subjects) > 5:
                st.button(
                    "See less" if show_all_subjects else "See more...",
                    key="side_toggle_subjects",
                    on_click=toggle_sidebar_list,
                    args=("sidebar_show_all_subjects",),
                    use_container_width=True,
                )
        else:
            st.button(
                "Add a subject",
                icon=":material/create_new_folder:",
                key="side_add_subject",
                use_container_width=True,
                on_click=navigate_to,
                args=("My Library", "Subjects"),
            )

    with st.container(key="side_overview_sticky"):
        st.markdown('<div class="sm-side-label">Library Overview</div>', unsafe_allow_html=True)
        render_side_stats(len(subjects), len(pdf_files))

    chats_meta = [
        {
            "label": (chat.get("title") or "Untitled chat"),
            "active": cid == st.session_state.get("chat_id"),
            "selector": f'[class*="st-key-chat_{cid}"] button',
        }
        for cid, chat in visible_chats
    ]
    subjects_meta = (
        [
            {
                "label": subject,
                "active": st.session_state.get("open_subject") == subject,
                "selector": f'[class*="st-key-side_sub_{idx}"] button',
            }
            for idx, subject in enumerate(visible_subjects)
        ]
        if subjects
        else [
            {
                "label": "+ Add a subject",
                "active": False,
                "selector": '.st-key-side_add_subject button',
            }
        ]
    )
    render_sidebar_controller(chats_meta, subjects_meta)


# ==========================================
# 7. LOAD KNOWLEDGE BASE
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
# 8. STICKY HEADER BREADCRUMBS & FLASH
# ==========================================
breadcrumb_sub = None
if selected_page == "My Library":
    if st.session_state.get("open_subject") in subjects:
        breadcrumb_sub = st.session_state["open_subject"]
    else:
        breadcrumb_sub = st.session_state.get("library_tab") or st.session_state.get("library_navigation") or "Subjects"

render_topbar(current_page=selected_page, sub_page=breadcrumb_sub)

if "flash" in st.session_state:
    st.success(st.session_state.pop("flash"))


# ==========================================
# 9. DASHBOARD PAGE (Mockup 3)
# ==========================================
if selected_page == "Dashboard":
    render_banner(
        title="Welcome to StudyMate.",
        description="Pick up where you left off, explore your PDFs, or ask your next study question.",
        kicker="Your study workspace",
        pill=True,
        show_art=True,
    )

    all_grouped_answers = group_by_subject(saved_chats) if saved_chats else {}

    with st.container(border=True, key="dashboard_search_card"):
        st.markdown(
            '<div class="sm-card-title">Ask your study materials</div>'
            '<div class="sm-card-sub">Find relevant passages and trace every cited excerpt back to its page.</div>',
            unsafe_allow_html=True,
        )

        # Row 1: Question input + Ask AI (supports pressing Enter)
        search_col, btn_col = st.columns([4.2, 1.1], vertical_alignment="center", gap="small")
        with search_col:
            st.text_input(
                "Ask your study materials",
                placeholder="Ask anything from your study PDFs (e.g. 'Explain Git branching')...",
                label_visibility="collapsed",
                key="home_question",
                on_change=quick_search,
            )
        with btn_col:
            st.button(
                "Ask AI",
                icon=":material/auto_awesome:",
                type="primary",
                key="dash_ask_ai_btn",
                use_container_width=True,
                on_click=quick_search,
            )

        # Row 2: Subject + Marks format + Export PDF cleanly aligned on ONE row
        opt_sub_col, opt_marks_col, opt_pdf_col = st.columns(
            [2.1, 1.7, 1.1],
            vertical_alignment="bottom",
            gap="small",
        )
        with opt_sub_col:
            st.selectbox(
                "Subject",
                ["All Subjects"] + subjects,
                key="home_subject",
            )
        with opt_marks_col:
            st.selectbox(
                "Marks format",
                [None] + list(MARK_STYLES),
                format_func=lambda m: f"{m} marks" if m else "Standard answer",
                key="home_marks",
            )
        with opt_pdf_col:
            if all_grouped_answers:
                st.download_button(
                    "Export PDF",
                    icon=":material/download:",
                    data=make_answers_pdf(all_grouped_answers),
                    file_name="studymate_all_notes.pdf",
                    mime="application/pdf",
                    key="dash_export_pdf",
                    use_container_width=True,
                )
            else:
                st.button(
                    "Export PDF",
                    icon=":material/download:",
                    key="dash_export_pdf_disabled",
                    help="No generated answers to export yet.",
                    use_container_width=True,
                    disabled=True,
                )

    if st.session_state.pop("empty_search", False):
        st.warning("Please enter a question to search your study materials.")

    render_section_heading("Workspace overview")
    render_kpi_grid(
        [
            {"label": "Subject Libraries", "value": len(subjects), "icon": SVG_ICONS["folder"], "tone": ""},
            {"label": "Uploaded PDFs", "value": len(pdf_files), "icon": SVG_ICONS["file"], "tone": "teal"},
            {"label": "Indexed Chunks", "value": len(all_chunks), "icon": SVG_ICONS["layers"], "tone": "purple"},
            {"label": "Saved Chats", "value": len(saved_chats), "icon": SVG_ICONS["chat"], "tone": "amber"},
        ]
    )

    render_section_heading("Quick actions")
    action_cards = [
        ("Study Assistant", "Ask questions about your notes", ":material/auto_awesome:", "home_assistant", ("Study Assistant",)),
        ("Explore Library", "Browse your subject folders", ":material/folder:", "home_library", ("My Library",)),
        ("Upload Materials", "Add a PDF to your library", ":material/upload_file:", "home_upload", ("My Library", "Upload Documents")),
        ("Manage Subjects", "Create and organize folders", ":material/create_new_folder:", "home_subjects", ("My Library", "Subjects")),
    ]

    row1 = st.columns(2, gap="small")
    for col, (title, desc, icon, key, target) in zip(row1, action_cards[:2]):
        col.button(f"**{title}** {desc}", icon=icon, key=key, use_container_width=True, on_click=navigate_to, args=target)

    row2 = st.columns(2, gap="small")
    for col, (title, desc, icon, key, target) in zip(row2, action_cards[2:]):
        col.button(f"**{title}** {desc}", icon=icon, key=key, use_container_width=True, on_click=navigate_to, args=target)

    render_section_heading("Recent chats")
    if saved_chats:
        recent_items = list(reversed(list(saved_chats.items())))[:3]
        recent_cols = st.columns(len(recent_items), gap="small")
        for col, (cid, chat_data) in zip(recent_cols, recent_items):
            msg_count = len(chat_data.get("messages", []))
            col.button(
                f"{escape_md(chat_data.get('title') or 'Untitled chat')} ({msg_count} msgs)",
                icon=":material/history:",
                key=f"recent_{cid}",
                use_container_width=True,
                on_click=open_chat,
                args=(cid,),
            )
    else:
        render_empty_dashed(SVG_ICONS["chat"], "No recent chats", "Your latest conversations will appear here.")

    lib_head_left, lib_head_right = st.columns([4, 1], vertical_alignment="center")
    with lib_head_left:
        render_section_heading("Your subject libraries")
    with lib_head_right:
        st.button(
            "View library",
            icon=":material/arrow_forward:",
            icon_position="right",
            key="dash_view_library",
            use_container_width=True,
            on_click=navigate_to,
            args=("My Library",),
        )

    if subjects:
        render_subject_cards(subjects, columns_per_row=4, key_prefix="folder_dash")
    else:
        render_empty_dashed(SVG_ICONS["folder"], "Start with a subject", "Create a folder to organize your notes, slides, and readings.")
        with st.container(horizontal=True, horizontal_alignment="center"):
            st.button(
                "Create subject",
                icon=":material/add:",
                type="primary",
                on_click=navigate_to,
                args=("My Library", "Subjects"),
            )


# ==========================================
# 10. STUDY ASSISTANT PAGE (Mockup 1 + ChatGPT Thread)
# ==========================================
elif selected_page == "Study Assistant":
    if not pdf_files or not all_chunks:
        with st.container(border=True):
            n_left, n_right = st.columns([3.5, 1.3], vertical_alignment="center")
            with n_left:
                st.markdown(
                    '<div class="sm-empty-kb-title">Your study assistant needs a PDF</div>'
                    '<div class="sm-empty-kb-desc">Upload study material to get answers with page citations.</div>',
                    unsafe_allow_html=True,
                )
            with n_right:
                st.button(
                    "Go to My Library",
                    icon=":material/arrow_forward:",
                    icon_position="right",
                    key="empty_kb_lib_btn",
                    use_container_width=True,
                    on_click=navigate_to,
                    args=("My Library", "Upload Documents"),
                )
    else:
        chats = load_chats()
        chat_id = st.session_state.get("chat_id")
        history = chats.get(chat_id, {}).get("messages", [])
        grouped_answers = group_by_subject({"current": {"messages": history}})

        # Middle: Clean, centered, independently scrollable conversation area
        chat_area = st.container(key="chat_conversation")

        with chat_area:
            if not history:
                active_scope = st.session_state.get("assistant_subject", "All Subjects")
                hero_logo_html = (
                    f'<img src="data:image/png;base64,{logo_b64}" class="sm-chat-empty-logo" alt="StudyMate AI logo">'
                    if logo_b64
                    else ""
                )
                st.markdown(
                    f'<div class="sm-chat-empty sm-anim-up">'
                    f'{hero_logo_html}'
                    f'<div class="sm-chat-empty-title">What are we studying today?</div>'
                    f'<p class="sm-chat-empty-desc">'
                    f'Ask anything from <strong>{html.escape(active_scope)}</strong>, '
                    f'choose marks below for exam-length answers, or attach a question photo.'
                    f'</p>'
                    f'</div>',
                    unsafe_allow_html=True,
                )

                suggestions = [
                    "Summarize key concepts from my notes",
                    "Explain a topic for 5 marks with example",
                    "List common troubleshooting steps",
                ]
                s_cols = st.columns(3, gap="small")
                for idx, (col, text) in enumerate(zip(s_cols, suggestions)):
                    col.button(
                        text,
                        key=f"prompt_chip_{idx}",
                        use_container_width=True,
                        on_click=ask_prompt_chip,
                        args=(text,),
                    )
            else:
                for idx, message in enumerate(history):
                    if message["role"] == "user":
                        show_message(message)
                    else:
                        with st.container(key=f"ai_turn_{idx}"):
                            show_reply(message)

        # Bottom: Persistent ChatGPT-style composer
        with st.bottom:
            with st.container(border=True, key="sticky_search_dock"):
                scope_col, marks_col, export_col = st.columns(
                    [2.1, 1.55, 1.15],
                    vertical_alignment="bottom",
                )
                with scope_col:
                    scope = st.selectbox(
                        "Subject",
                        ["All Subjects"] + subjects,
                        key="assistant_subject",
                    )
                with marks_col:
                    marks = st.selectbox(
                        "Marks Format",
                        [None] + list(MARK_STYLES),
                        format_func=lambda m: f"{m} marks" if m else "Standard answer",
                        key="assistant_marks",
                    )
                with export_col:
                    if grouped_answers:
                        st.download_button(
                            "Export PDF",
                            icon=":material/download:",
                            data=make_answers_pdf(grouped_answers),
                            file_name="studymate_chat.pdf",
                            mime="application/pdf",
                            help="Download this conversation as a PDF",
                            key=f"pdf_{chat_id or 'new'}",
                            use_container_width=True,
                        )
                    else:
                        st.button(
                            "Export PDF",
                            icon=":material/download:",
                            key=f"pdf_disabled_{chat_id or 'new'}",
                            help="Ask a question first to export answers as PDF",
                            use_container_width=True,
                            disabled=True,
                        )

                typed = st.chat_input(
                    "Ask anything from your study materials...",
                    accept_file=True,
                    file_type=["png", "jpg", "jpeg"],
                )

        question = st.session_state.pop("pending_question", None)

        if typed:
            question = typed.text.strip()

            if typed.files:
                try:
                    with st.spinner("Reading text from your image using RapidOCR..."):
                        image_text = read_question_image(typed.files[0])
                    question = f"{question}\n\nText from image: {image_text}".strip()
                except ValueError as e:
                    st.warning(str(e))
                    question = None

        if question and question.strip():
            user_message = {"role": "user", "content": question}
            history.append(user_message)

            with chat_area:
                show_message(user_message)

                with st.container(key="ai_turn_live"):
                    with st.spinner("Searching your study materials and drafting an answer..."):
                        reply = answer_question(question, scope, marks)
                    show_reply(reply)

            history.append(reply)

            if chat_id not in chats:
                chat_id = uuid.uuid4().hex
                chats[chat_id] = {
                    "title": " ".join(question.split())[:28],
                    "messages": history,
                }
                st.session_state["chat_id"] = chat_id
            else:
                chats[chat_id]["messages"] = history

            save_chats(chats)
            st.session_state["scroll_chat_bottom"] = True
            st.rerun()

        # Auto-scroll to the latest message after submitting a new question
        if st.session_state.pop("scroll_chat_bottom", False):
            components.html(
                """
                <script>
                (function() {
                    const scrollDown = () => {
                        const doc = window.parent.document;
                        const conv = doc.querySelector('.st-key-chat_conversation');
                        if (conv && conv.scrollHeight > conv.clientHeight) {
                            conv.scrollTo({ top: conv.scrollHeight, behavior: 'smooth' });
                            return;
                        }
                        const main = doc.querySelector('[data-testid="stMain"]');
                        if (main) {
                            main.scrollTo({ top: main.scrollHeight, behavior: 'smooth' });
                        }
                    };
                    setTimeout(scrollDown, 80);
                    setTimeout(scrollDown, 260);
                })();
                </script>
                """,
                height=0,
            )


# ==========================================
# 11. MY LIBRARY PAGE (Mockup 2)
# ==========================================
elif selected_page == "My Library":
    render_banner(
        title="My Library",
        description="Keep your subjects and study PDFs organized in one workspace.",
        kicker="Study Resources",
        pill=False,
        show_art=False,
    )

    library_tabs = ["Subjects", "Upload Documents", "Manage Documents"]

    if "library_tab" in st.session_state:
        requested_tab = st.session_state.pop("library_tab")
        if requested_tab in library_tabs:
            st.session_state["library_navigation"] = requested_tab

    if st.session_state.get("library_navigation") not in library_tabs:
        st.session_state["library_navigation"] = "Subjects"

    active_tab = st.session_state["library_navigation"]

    with st.container(key="lib_tabs_bar"):
        tab_cols = st.columns([1, 1.3, 1.3, 2.2], gap="small")
        for column, tab in zip(tab_cols[:3], library_tabs):
            column.button(
                tab,
                key=f"tab_{tab}",
                type="primary" if active_tab == tab else "secondary",
                use_container_width=True,
                on_click=navigate_to,
                args=("My Library", tab),
            )

    # Open subject folder view
    if active_tab == "Subjects" and st.session_state.get("open_subject") in subjects:
        show_subject(st.session_state["open_subject"])

    # Subjects tab
    elif active_tab == "Subjects":
        with st.container(border=True):
            st.markdown(
                '<div class="sm-card-title">Create a subject</div>'
                '<div class="sm-card-sub">Give related documents a place to live.</div>',
                unsafe_allow_html=True,
            )
            with st.form("create_subject_form", border=False):
                in_col, sub_col = st.columns([3.7, 1.2], vertical_alignment="center")
                with in_col:
                    new_subject = st.text_input(
                        "Subject name",
                        placeholder="e.g. Organic Chemistry",
                        label_visibility="collapsed",
                    )
                with sub_col:
                    create_clicked = st.form_submit_button(
                        "Create subject",
                        icon=":material/add:",
                        type="primary",
                        use_container_width=True,
                    )

                if create_clicked:
                    try:
                        cleaned = check_subject_name(new_subject, subjects)
                        create_subject(cleaned, DOCUMENTS_DIR)
                        load_rag_pipeline.clear()
                        st.session_state["flash"] = f"Subject '{cleaned}' created successfully!"
                        st.rerun()
                    except ValueError as e:
                        st.warning(str(e))

        render_section_heading(
            "Subject folders",
            f"{len(subjects)} subject{'s' if len(subjects) != 1 else ''} in your library",
        )

        if subjects:
            render_subject_cards(subjects, columns_per_row=4, key_prefix="folder_lib")
        else:
            render_empty_dashed(SVG_ICONS["folder_plus"], "No subjects yet", "Create your first folder with the form above.")

        delete_subject_section(subjects)

    # Upload Documents tab
    elif active_tab == "Upload Documents":
        with st.container(border=True):
            render_section_heading("Upload Study Materials", "Digital and scanned PDFs supported")

            if subjects:
                selected_upload_subject = st.selectbox(
                    "Destination subject folder",
                    subjects,
                    key="library_upload_subject",
                )

                uploaded_file = st.file_uploader(
                    "Drop your PDF here or browse files",
                    type=["pdf"],
                    key=f"library_pdf_upload_{st.session_state.get('upload_count', 0)}",
                )

                if uploaded_file is not None:
                    file_size = format_file_size(uploaded_file.size)
                    st.info(f"Ready to upload: **{uploaded_file.name}** ({file_size}) → **{selected_upload_subject}**")

                    if st.button(
                        "Upload Document",
                        icon=":material/cloud_upload:",
                        type="primary",
                        use_container_width=True,
                    ):
                        try:
                            with st.spinner("Validating and saving PDF..."):
                                filename, note = upload_pdf(uploaded_file, selected_upload_subject)
                            st.session_state["flash"] = (
                                f"{filename} uploaded to {selected_upload_subject}!{note}"
                            )
                            st.session_state["upload_count"] = (
                                st.session_state.get("upload_count", 0) + 1
                            )
                            st.rerun()
                        except ValueError as e:
                            st.warning(str(e))
                        except Exception as e:
                            print("PDF upload error:", e)
                            st.error("Unable to upload this document. Please check the PDF file.")
            else:
                st.warning("Create a subject folder before uploading PDF documents.")
                st.button(
                    "Go to Subjects",
                    icon=":material/folder_copy:",
                    type="primary",
                    on_click=navigate_to,
                    args=("My Library", "Subjects"),
                )

    # Manage Documents tab
    elif active_tab == "Manage Documents":
        render_section_heading(
            "Your Uploaded Documents",
            f"{len(pdf_files)} PDF{'s' if len(pdf_files) != 1 else ''}",
        )

        if pdf_files:
            pdf_options = {
                pdf.relative_to(DOCUMENTS_DIR).as_posix(): pdf
                for pdf in pdf_files
            }

            for idx, (relative_path, pdf_path) in enumerate(pdf_options.items()):
                parts = pdf_path.relative_to(DOCUMENTS_DIR).parts
                subj_label = parts[0] if len(parts) > 1 else "General"
                render_document_row(pdf_path, subject_name=subj_label, key_suffix=f"mng_{idx}")

            st.write("")
            with st.container(key="manage_doc_actions_row"):
                move_col, del_col = st.columns(2, gap="medium")

                # Move Document Card
                with move_col:
                    with st.container(border=True, key="move_doc_card"):
                        render_section_heading("Move Document", "Reassign to another subject")
                        selected_move_pdf = st.selectbox(
                            "Select a document",
                            list(pdf_options.keys()),
                            key="delete_document_select",
                        )

                        if subjects:
                            target_subject = st.selectbox(
                                "Move to subject",
                                subjects,
                                key="move_target",
                            )

                            with st.container(key="move_doc_btn_wrap"):
                                if st.button(
                                    "Move Document",
                                    icon=":material/drive_file_move:",
                                    use_container_width=True,
                                ):
                                    source = pdf_options[selected_move_pdf]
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

                # Delete Document Card
                with del_col:
                    with st.container(border=True, key="delete_doc_card"):
                        render_section_heading("Delete Document", "Remove permanently")
                        selected_del_pdf = st.selectbox(
                            "Select a document to delete",
                            list(pdf_options.keys()),
                            key="delete_only_select",
                        )
                        confirm_delete = st.checkbox(
                            "I confirm that I want to delete this document.",
                            key=f"confirm_{selected_del_pdf}",
                        )

                        with st.container(key="danger_delete_doc"):
                            if st.button(
                                "Delete Selected Document",
                                icon=":material/delete:",
                                type="primary",
                                use_container_width=True,
                            ):
                                if not confirm_delete:
                                    st.warning("Please confirm before deleting.")
                                else:
                                    try:
                                        pdf_options[selected_del_pdf].unlink(missing_ok=True)
                                        load_rag_pipeline.clear()
                                        st.session_state["flash"] = f"{selected_del_pdf} deleted successfully!"
                                        st.rerun()
                                    except OSError as e:
                                        print("Delete error:", e)
                                        st.error("Unable to delete this document.")
        else:
            st.info("No documents have been uploaded yet.")


# ==========================================
# 12. FOOTER
# ==========================================
if selected_page != "Study Assistant":
    render_footer()
