# StudyMate AI — UI/UX Workflow Document

This document describes the complete user interface architecture, screen-by-screen workflows, navigation flows, interactive states, design system, and responsive behavior of **StudyMate AI**.

**Source files:**
- Application entry & views: [src/app.py](src/app.py)
- Design tokens, CSS & reusable components: [src/ui_theme.py](src/ui_theme.py)
- Theme configuration: [.streamlit/config.toml](.streamlit/config.toml) · [src/config.toml](src/config.toml)

---

## 1. High-Level Navigation Flow

```mermaid
flowchart TD
    Start["App Launch (Streamlit)"] --> Welcome["Welcome Page (Sidebar Hidden)"]
    Welcome -->|"Click: Welcome to Dashboard"| Dashboard["Dashboard"]

    subgraph Sidebar["Persistent Sidebar Navigation"]
        NavDash["Dashboard"]
        NavChat["Study Assistant"]
        NavLib["My Library"]
        NavWel["Welcome Page"]
        NewChat["+ New Chat"]
        ChatHist["Chat History List"]
        SideSub["Subject Shortcuts"]
        Collapse["Collapse Sidebar (Bottom)"]
    end

    Dashboard <--> Sidebar
    StudyAssistant["Study Assistant (Chat UI)"] <--> Sidebar
    MyLibrary["My Library"] <--> Sidebar

    Dashboard -->|"Quick Search (Ask AI)"| StudyAssistant
    Dashboard -->|"Quick Action: Study Assistant"| StudyAssistant
    Dashboard -->|"Quick Action: Explore / Upload / Subjects"| MyLibrary
    Dashboard -->|"Recent Chat Card"| StudyAssistant
    Dashboard -->|"Subject Folder Card"| SubjectView["Subject Detail View"]

    NavWel --> Welcome
    NewChat --> StudyAssistant
    ChatHist -->|"Load Conversation"| StudyAssistant
    SideSub --> SubjectView

    MyLibrary --> TabSubjects["Tab: Subjects"]
    MyLibrary --> TabUpload["Tab: Upload Documents"]
    MyLibrary --> TabManage["Tab: Manage Documents"]
    TabSubjects -->|"Click Folder"| SubjectView
    SubjectView -->|"Upload PDF here"| TabUpload
    SubjectView -->|"Back to Subjects"| TabSubjects
```

---

## 2. Screen-by-Screen UI Workflow

### 2.1 Welcome Page (Entry Screen)
- **Layout:** Full-width centered landing screen with the sidebar and top header bar hidden for a focused first impression.
- **Performance:** The RAG pipeline (`load_rag_pipeline`) is **not** loaded on this screen so initial page load is fast.
- **UI Elements (top → bottom):**
  1. Compact brand bar (`logo.png` + **StudyMate AI**).
  2. Hero card: floating app logo, feature badge (`AI-Powered Personal Study Companion`), headline, and concise intro text.
  3. Centered primary CTA button: **`Welcome to Dashboard`** (visible above the fold on desktop, laptop, tablet, and mobile).
  4. Capability highlights row (`Grounded in your own PDFs`, `Built-in OCR for scanned pages`, `Subject-wise semantic search`).
  5. **Why StudyMate AI** — 3-column feature card grid.
  6. **How It Works** — 4-step workflow grid (`Create Subjects` → `Upload PDFs` → `Ask Anything` → `Revise & Export`).
  7. Footer.
- **User Action:** Clicking **`Welcome to Dashboard`** calls `navigate_to("Dashboard")`, revealing the persistent sidebar and loading the RAG index.

### 2.2 Persistent Sidebar (App Screens)
Visible on **Dashboard**, **Study Assistant**, and **My Library**.

| Section | Elements & Behavior |
|---|---|
| **Brand Card** | `StudyMate AI` logo + title + subtitle (`Smart study workspace`). |
| **Workspace** | Active-highlighted navigation buttons: `Dashboard`, `Study Assistant`, `My Library`, `Welcome Page`. |
| **Chat History** | Primary `+ New Chat` button, scrollable list of saved conversations (`chat_history.json`), and per-item close (`×`) delete button. |
| **Your Subjects** | Clickable folder shortcuts (`side_sub_*`) that jump directly into the subject detail view inside **My Library**. |
| **Library Overview** | Two compact stat cards showing total **Subjects** and **PDF Docs**. |
| **Collapse Footer** | Native Streamlit collapse control repositioned to the sticky bottom bar (`<< Collapse Sidebar`). |

### 2.3 Dashboard
- **Top Bar:** Breadcrumb (`StudyMate AI / Dashboard`).
- **Hero Banner:** Workspace kicker, greeting heading, and short description.
- **Unified Search Card (`dashboard_search_card`):**
  - Question input field + **`Ask AI`** primary submit button (supports pressing Enter).
  - **Subject** dropdown (`All Subjects` or any subject folder).
  - **Answer format (Marks)** dropdown (`Standard answer`, `2`, `3`, `5`, `10`, `13`, or `16` marks).
  - **`Export PDF`** button (exports all saved Q&A organized by subject; disabled with tooltip if none exist).
  - Submitting carries the chosen **Subject** and **Marks** straight into **Study Assistant**.
- **KPI Overview Grid (4 cards):** `Subject Libraries`, `Uploaded PDFs`, `Indexed Chunks`, `Saved Chats`.
- **Quick Actions (2×2 grid):**
  - `Study Assistant` → Study Assistant screen
  - `Explore Library` → My Library
  - `Upload Materials` → My Library → `Upload Documents` tab
  - `Manage Subjects` → My Library → `Subjects` tab
- **Recent Chats Row:** Up to 3 most recent conversations with message counts; clicking resumes the chat.
- **Your Subject Libraries:** Responsive grid of clickable folder cards showing each subject name and PDF count.

### 2.4 Study Assistant (ChatGPT-Style Conversation UI)
Designed around three clean vertical zones:

```text
┌──────────────────────────────────────────────┐
│ StudyMate AI  /  Study Assistant             │  ← Top Breadcrumb
├──────────────────────────────────────────────┤
│                                              │
│          What are we studying today?         │  ← Empty state OR
│          [Prompt]  [Prompt]  [Prompt]        │    scrollable chat
│                                              │
│                       ┌──────────────────┐   │
│                       │ User Question    │   │  ← Right-aligned pill
│                       └──────────────────┘   │
│                                              │
│  ✦  [Subject] [Marks]                        │  ← Borderless AI reply
│     AI-generated answer text...              │    on clean canvas
│     SOURCES CITED                            │
│     ▸ file.pdf · Page 2                      │  ← Collapsible source
│                                              │
├──────────────────────────────────────────────┤
│ Subject        Marks Format      Export PDF  │  ← Row 1 (Controls)
│ ┌──────────────────────────────────────────┐ │
│ │ + Ask anything from your study materials ↑│ │  ← Row 2 (Composer)
│ └──────────────────────────────────────────┘ │
└──────────────────────────────────────────────┘
```

#### Chat Interaction Sequence

```mermaid
sequenceDiagram
    actor User
    participant Composer as Bottom Composer (st.bottom)
    participant App as Study Assistant (app.py)
    participant OCR as RapidOCR (ocr_utils.py)
    participant RAG as FAISS + Groq Pipeline
    participant Store as chat_history.json

    User->>Composer: Select Subject & Marks (optional)
    alt Image Attached (PNG/JPG)
        User->>Composer: Type question (optional) + Attach image
        Composer->>App: Submit typed message + file
        App->>OCR: extract_text_from_image()
        OCR-->>App: Extracted text appended to question
    else Text Question
        User->>Composer: Type question + Press Enter / Send
        Composer->>App: Submit question
    end

    App->>App: Append & render User message bubble
    App->>RAG: search_selected_subject() + generate_answer()
    Note over App,RAG: Shows spinner while searching & drafting
    RAG-->>App: Answer text + source chunks (or "not found")
    App->>App: Render AI reply + badges + source expanders
    App->>Store: Save updated chat atomically
    App->>App: Set scroll_chat_bottom = True & rerun
    App-->>User: Smooth auto-scroll to latest AI response
```

- **Empty Knowledge Base Handling:** If no PDFs exist, displays an info card with a **`Go to My Library`** button linking directly to `Upload Documents`.
- **Empty Chat State:** Borderless centered greeting with 3 clickable starter suggestion pills.
- **Persistent Bottom Composer (`sticky_search_dock`):** Remains fixed at the bottom while the central conversation (`chat_conversation`, `max-width: 780px`) scrolls independently with bottom padding so the last response is never obscured.
- **PDF Export:** Active download button (`studymate_chat.pdf`) when the current conversation contains cited answers; disabled beforehand.

### 2.5 My Library
Uses a 3-tab switcher (`Subjects`, `Upload Documents`, `Manage Documents`):

| Tab | Workflow & Actions |
|---|---|
| **Subjects** | Create a new subject folder (with name validation & duplicate checks) → browse clickable folder cards → collapsible **Danger Zone** expander to permanently delete a subject (requires confirmation checkbox). |
| **Subject Detail View** | Reached by clicking any subject folder (Dashboard, Library, or Sidebar). Shows `Back to Subjects`, **`Upload PDF here`** shortcut (pre-selects that subject), and card rows for each PDF with file size and **`Download`** button. |
| **Upload Documents** | Select destination subject → drag/drop or browse PDF → preview file name, size, and target folder → **`Upload Document`** validates encryption/readability/empty pages, notes scanned pages needing RapidOCR, saves PDF, and clears the cached RAG pipeline for re-indexing. |
| **Manage Documents** | Lists all PDFs with subject badge, file size, and download button → side-by-side **Move Document** card (reassign PDF to another subject folder) and **Delete Document** card (checkbox-confirmed permanent deletion). |

---

## 3. Design System & Theme Tokens

| Token | Value | Usage |
|---|---|---|
| `--bg` | `#F8FAFC` | Application canvas background |
| `--surface` | `#FFFFFF` | Cards, sidebar, bottom composer, input surfaces |
| `--surface-muted` | `#F1F5F9` | Subtle hover & neutral badge backgrounds |
| `--primary` | `#2563EB` | Primary actions, active highlights, links, focus ring |
| `--primary-hover` | `#1D4ED8` | Primary hover state |
| `--primary-soft` | `#EFF6FF` | User chat bubble, active nav background, icon tints |
| `--primary-border` | `#BFDBFE` | Active highlights & card focus borders |
| `--secondary` | `#0F766E` | AI avatar, marks pills, secondary feature accents |
| `--secondary-soft` | `#F0FDFA` | Secondary badge & icon backgrounds |
| `--text` | `#0F172A` | Primary headings & body text |
| `--text-secondary` | `#475569` | Descriptions & secondary controls |
| `--muted` | `#64748B` | Captions, labels, hints, footer |
| `--border` | `#E2E8F0` | Standard hairline borders & dividers |
| `--danger` | `#DC2626` | Destructive delete buttons |
| **Font Family** | `Plus Jakarta Sans` | Loaded via Google Fonts with system sans-serif fallback |

---

## 4. Responsive Breakpoints

| Viewport | Breakpoint | Layout Adaptations |
|---|---|---|
| **Desktop** | `> 1024px` | Full sidebar + `1180px` max content (`780px` reading column in chat); 4-column KPI & subject grids; single-row composer controls. |
| **Tablet (Landscape)** | `≤ 1024px` | Slightly tighter horizontal padding (`1.35rem`); KPI, feature, and workflow grids reflow to 2 columns. |
| **Tablet / Mobile** | `≤ 768px` | Feature & step grids stack to 1 column; buttons enlarge to `44px` minimum touch targets; user chat bubbles expand to `90%` width; composer wraps `Subject` & `Marks Format` side-by-side (`46%` each) with `Export PDF` full-width below; safe-area bottom inset respected (`env(safe-area-inset-bottom)`). |
| **Small Phone** | `≤ 480px` | KPI cards stack into 1 column; top breadcrumb adapts vertically. |
| **Accessibility** | `prefers-reduced-motion` | Animations and transitions automatically disabled for reduced-motion users. |

---

## 5. Session State & Navigation Keys

| `st.session_state` Key | Purpose |
|---|---|
| `page` | Active screen (`"Welcome"`, `"Dashboard"`, `"Study Assistant"`, `"My Library"`). |
| `library_tab` / `library_navigation` | Selected tab inside **My Library**. |
| `open_subject` | Currently opened subject folder in the Subject Detail View. |
| `chat_id` | Active conversation UUID (or `None` for a new chat). |
| `pending_question` | Transfers a quick-search question or starter prompt chip into **Study Assistant**. |
| `assistant_subject` / `assistant_marks` | Active search scope & marks format (`None`, `2`, `3`, `5`, `10`, `13`, `16`). |
| `home_subject` / `home_marks` | Dashboard search card selections carried into **Study Assistant**. |
| `scroll_chat_bottom` | One-shot flag triggering smooth auto-scroll to the latest AI message. |
| `flash` | One-shot success confirmation message after create/upload/move/delete actions. |
| `upload_count` | Resets the Streamlit `st.file_uploader` widget after a successful upload. |

---

## 6. Reusable UI Component Inventory (`src/ui_theme.py`)

| Function | Responsibility |
|---|---|
| `inject_styles(hide_sidebar)` | Injects global CSS design system and optionally hides sidebar/header on the **Welcome** page. |
| `render_brand_card(logo_b64)` | Displays the sidebar **StudyMate AI** logo and tagline card. |
| `render_topbar(current_page)` | Renders the minimal breadcrumb bar (`StudyMate AI / <Page>`). |
| `render_page_header(title, description)` | Renders consistent screen headings and subtitles. |
| `render_section_heading(title, subtitle)` | Renders section titles with an optional right-aligned meta label. |
| `render_kpi_grid(items)` | Renders the responsive KPI metric card grid on the **Dashboard**. |
| `render_side_stats(subject_count, doc_count)` | Renders compact `Subjects` and `PDF Docs` counters in the sidebar. |
| `render_footer()` | Renders the minimal app footer (omitted on the full-height chat screen). |
| `SVG_ICONS` | Inline uniform-stroke SVG icon dictionary (`folder`, `file`, `layers`, `chat`, `spark`, `scan`, `shield`). |
