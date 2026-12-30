"""Design tokens, responsive CSS, and reusable UI components for StudyMate AI."""

import html
import json
import streamlit as st
import streamlit.components.v1 as components


GLOBAL_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {
    color-scheme: light;
    --bg: #F8FAFC;
    --surface: #FFFFFF;
    --surface-muted: #F1F5F9;
    --primary: #2563EB;
    --primary-hover: #1D4ED8;
    --primary-soft: #EFF6FF;
    --primary-border: #BFDBFE;
    --secondary: #0F766E;
    --secondary-soft: #F0FDFA;
    --secondary-border: #99F6E4;
    --purple: #6D28D9;
    --purple-soft: #F5F3FF;
    --amber: #B45309;
    --amber-soft: #FFFBEB;
    --text: #0F172A;
    --text-secondary: #475569;
    --muted: #64748B;
    --border: #E2E8F0;
    --border-strong: #CBD5E1;
    --danger: #DC2626;
    --danger-soft: #FEF2F2;
    --danger-border: #FECACA;
    --shadow-xs: 0 1px 2px rgba(15, 23, 42, 0.04);
    --shadow-sm: 0 2px 8px rgba(15, 23, 42, 0.05);
    --shadow-md: 0 12px 28px -8px rgba(15, 23, 42, 0.08), 0 4px 10px -4px rgba(15, 23, 42, 0.04);
    --radius-sm: 10px;
    --radius-md: 14px;
    --radius-lg: 18px;
    --radius-xl: 24px;
    --ease: cubic-bezier(0.22, 1, 0.36, 1);
}

/* ==========================================
   BASE & TYPOGRAPHY
   ========================================== */
html, body, .stApp {
    font-family: 'Plus Jakarta Sans', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
    background: var(--bg) !important;
    color: var(--text) !important;
    -webkit-font-smoothing: antialiased;
    overflow-x: clip;
}

.stApp p, .stApp input, .stApp textarea, .stApp button, .stApp select, .stApp label,
[data-testid="stMarkdownContainer"] {
    font-family: 'Plus Jakarta Sans', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

[data-testid="stAppViewContainer"] {
    background: var(--bg) !important;
}

[data-testid="stMain"] {
    background: var(--bg) !important;
    overflow-y: auto !important;
    overflow-x: hidden !important;
    align-items: center !important;
}

[data-testid="stHeader"] {
    height: 3.75rem !important;
    min-height: 3.75rem !important;
    background: #FFFFFF !important;
    border-bottom: 1px solid var(--border) !important;
    z-index: 95 !important;
    display: flex !important;
    align-items: center !important;
}

[data-testid="stHeader"] [data-testid="stToolbar"] {
    position: relative !important;
    z-index: 2 !important;
    margin-left: auto !important;
}

.sm-header-breadcrumb {
    position: absolute;
    left: 0;
    right: 0;
    top: 0;
    bottom: 0;
    display: flex;
    align-items: center;
    padding: 0 9rem 0 2rem;
    z-index: 1;
    pointer-events: none;
    overflow: hidden;
}

[data-testid="stHeader"]:has([data-testid="stExpandSidebarButton"]) .sm-header-breadcrumb,
[data-testid="stHeader"]:has([data-testid="collapsedControl"]) .sm-header-breadcrumb {
    padding-left: 3.75rem;
}

@media (max-width: 768px) {
    .sm-header-breadcrumb {
        padding: 0 6.5rem 0 3.25rem;
    }
}

[data-testid="stMainBlockContainer"],
.block-container {
    max-width: none !important;
    width: 100% !important;
    margin-left: 0 !important;
    margin-right: 0 !important;
    padding: 4.95rem 2rem 2rem !important;
    overflow: visible !important;
}

[data-testid="stMainBlockContainer"] > [data-testid="stVerticalBlock"] > [data-testid="stElementContainer"]:has(iframe[height="0"]) {
    position: absolute !important;
    width: 0 !important;
    height: 0 !important;
    overflow: hidden !important;
    pointer-events: none !important;
    margin: 0 !important;
    padding: 0 !important;
}

[data-testid="stMainBlockContainer"] > [data-testid="stVerticalBlock"] {
    overflow: visible !important;
}

#MainMenu, footer { visibility: hidden; }
[data-testid="stToolbarActions"] { opacity: 0.5; transition: opacity 0.2s var(--ease); }
[data-testid="stToolbarActions"]:hover { opacity: 1; }

hr {
    border: none !important;
    border-top: 1px solid var(--border) !important;
    margin: 1.15rem 0 !important;
}

[data-testid="stWidgetLabel"] label,
[data-testid="stWidgetLabel"] p,
[data-testid="stCheckbox"] label p {
    color: var(--text);
}

[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] p {
    color: var(--muted) !important;
    font-size: 12.5px !important;
}

/* ==========================================
   ANIMATIONS
   ========================================== */
@keyframes smFadeUp {
    from { opacity: 0; transform: translateY(12px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes smFadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}

@keyframes smFloat {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-5px); }
}

.sm-anim-up { animation: smFadeUp 0.42s var(--ease) both; }
.sm-anim-up-d1 { animation: smFadeUp 0.48s 0.08s var(--ease) both; }
.sm-anim-fade { animation: smFadeIn 0.3s var(--ease) both; }

/* ==========================================
   BASE BUTTONS & FORM CONTROLS
   ========================================== */
.stButton > button,
.stDownloadButton > button,
[data-testid="stFormSubmitButton"] > button {
    border-radius: var(--radius-sm) !important;
    border: 1px solid var(--border) !important;
    background: var(--surface) !important;
    color: var(--text) !important;
    min-height: 40px !important;
    font-size: 13.5px !important;
    font-weight: 600 !important;
    box-shadow: var(--shadow-xs) !important;
    transition: all 0.18s var(--ease) !important;
}

.stButton > button:hover,
.stDownloadButton > button:hover,
[data-testid="stFormSubmitButton"] > button:hover {
    border-color: var(--primary-border) !important;
    background: var(--primary-soft) !important;
    color: var(--primary) !important;
    transform: translateY(-1px);
    box-shadow: var(--shadow-sm) !important;
}

.stButton > button:focus-visible,
.stDownloadButton > button:focus-visible,
[data-testid="stFormSubmitButton"] > button:focus-visible {
    outline: 3px solid rgba(37, 99, 235, 0.25) !important;
    outline-offset: 2px !important;
}

button[kind="primary"],
button[data-testid^="stBaseButton-primary"],
[data-testid="stFormSubmitButton"] > button[kind="primary"],
[data-testid="stFormSubmitButton"] > button[data-testid^="stBaseButton-primary"] {
    background: var(--primary) !important;
    border: 1px solid var(--primary) !important;
    color: #FFFFFF !important;
    box-shadow: 0 4px 14px -2px rgba(37, 99, 235, 0.28) !important;
}

button[kind="primary"] p,
button[kind="primary"] span,
button[kind="primary"] [data-testid="stIconMaterial"],
button[data-testid^="stBaseButton-primary"] p,
button[data-testid^="stBaseButton-primary"] span,
button[data-testid^="stBaseButton-primary"] [data-testid="stIconMaterial"] {
    color: #FFFFFF !important;
}

button[kind="primary"]:hover,
button[data-testid^="stBaseButton-primary"]:hover,
[data-testid="stFormSubmitButton"] > button[data-testid^="stBaseButton-primary"]:hover {
    background: var(--primary-hover) !important;
    border-color: var(--primary-hover) !important;
    color: #FFFFFF !important;
    box-shadow: 0 8px 20px -4px rgba(37, 99, 235, 0.35) !important;
}

button[kind="primary"]:disabled,
button[data-testid^="stBaseButton-primary"]:disabled {
    opacity: 0.55 !important;
    transform: none !important;
}

div[class*="st-key-danger_"] button {
    background: var(--danger) !important;
    border-color: var(--danger) !important;
    color: #FFFFFF !important;
}

div[class*="st-key-danger_"] button p,
div[class*="st-key-danger_"] button span,
div[class*="st-key-danger_"] button [data-testid="stIconMaterial"] {
    color: #FFFFFF !important;
}

div[class*="st-key-danger_"] button:hover {
    background: #B91C1C !important;
    border-color: #B91C1C !important;
}

[data-testid="stTextInput"] div[data-baseweb="input"] {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-sm) !important;
    color: var(--text) !important;
    box-shadow: none !important;
    min-height: 40px !important;
    height: 40px !important;
    display: flex !important;
    align-items: center !important;
    overflow: hidden !important;
    transition: border-color 0.16s var(--ease), box-shadow 0.16s var(--ease) !important;
}

[data-testid="stTextInput"] div[data-baseweb="input"]:focus-within {
    border-color: var(--primary) !important;
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12) !important;
}

[data-testid="stTextInput"] input {
    color: var(--text) !important;
    -webkit-text-fill-color: var(--text) !important;
    background: transparent !important;
    min-height: 38px !important;
}

/* Prevent box-model overflow in all horizontal column rows */
*, *::before, *::after {
    box-sizing: border-box;
}

[data-testid="stHorizontalBlock"],
[data-testid="stColumn"] {
    min-width: 0 !important;
    max-width: 100% !important;
}

/* Keep Streamlit 1.69's native Selectbox clean: single outer border, centered chevron, no duplicate icon/border */
[data-testid="stSelectbox"] {
    width: 100% !important;
    min-width: 0 !important;
}

[data-testid="stSelectbox"] input {
    color: var(--text) !important;
    -webkit-text-fill-color: var(--text) !important;
    min-height: 0 !important;
}

[data-testid="stSelectbox"] button[aria-label="Clear value"] {
    display: none !important;
}

[data-testid="stSelectbox"] button[aria-label="Open"] {
    border: none !important;
    border-radius: 0 !important;
    background: transparent !important;
    box-shadow: none !important;
    padding: 0 10px !important;
    margin: 0 !important;
    min-height: 0 !important;
    height: 100% !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    transform: none !important;
}

[data-testid="stSelectbox"] button[aria-label="Open"] svg {
    display: block !important;
    margin: 0 !important;
    padding: 0 !important;
    color: var(--text-secondary) !important;
}

[data-testid="stTextInput"] input::placeholder {
    color: #94A3B8 !important;
    -webkit-text-fill-color: #94A3B8 !important;
}

[data-baseweb="popover"] > div,
[role="listbox"],
[role="option"] {
    background: var(--surface) !important;
    color: var(--text) !important;
}

[role="option"]:hover,
[role="option"][aria-selected="true"] {
    background: var(--primary-soft) !important;
    color: var(--primary) !important;
}

[data-testid="stFileUploaderDropzone"] {
    background: var(--primary-soft) !important;
    border: 1.5px dashed var(--primary-border) !important;
    border-radius: var(--radius-md) !important;
    padding: 1.6rem 1.25rem !important;
}

[data-testid="stFileUploaderDropzone"]:hover {
    border-color: var(--primary) !important;
    background: #E0ECFF !important;
}

[data-testid="stFileUploaderDropzone"] button {
    background: var(--surface) !important;
    color: var(--primary) !important;
    border: 1px solid var(--primary-border) !important;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-lg) !important;
    box-shadow: var(--shadow-xs);
}

/* ==========================================
   SIDEBAR (Clean, Airy, Docked Footer Collapse)
   ========================================== */
[data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border) !important;
    transition: width 200ms var(--ease), min-width 200ms var(--ease), max-width 200ms var(--ease) !important;
}

/* Rail flyout trigger buttons (hidden when expanded, shown when collapsed on desktop) */
.sm-rail-trigger {
    display: none;
    align-items: center;
    justify-content: center;
    width: 38px;
    height: 38px;
    margin: 2px auto;
    border: none;
    border-radius: var(--radius-sm);
    background: transparent;
    color: var(--text-secondary);
    cursor: pointer;
    transition: background 150ms ease, color 150ms ease;
}

.sm-rail-trigger:hover,
.sm-rail-trigger:focus-visible,
.sm-rail-trigger[aria-expanded="true"] {
    background: var(--primary-soft);
    color: var(--primary);
    outline: none;
}

.sm-rail-trigger:focus-visible {
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.25);
}

/* Logo hover expand overlay (only active when collapsed on desktop) */
.sm-brand-logo-wrap {
    position: relative;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}

.sm-brand-expand-icon {
    display: none;
    position: absolute;
    inset: 0;
    align-items: center;
    justify-content: center;
    border-radius: 10px;
    background: var(--primary-soft);
    color: var(--primary);
    border: 1px solid var(--primary-border);
    font-size: 16px;
    font-weight: 800;
}

/* Floating tooltip & list flyout attached to body */
#sm-rail-tooltip {
    position: fixed;
    z-index: 999999;
    padding: 6px 10px;
    border-radius: 8px;
    background: #0F172A;
    color: #FFFFFF;
    font-family: 'Plus Jakarta Sans', system-ui, sans-serif;
    font-size: 12px;
    font-weight: 600;
    line-height: 1.2;
    white-space: nowrap;
    pointer-events: none;
    opacity: 0;
    transform: translateX(-4px);
    transition: opacity 140ms ease, transform 140ms ease;
    box-shadow: 0 8px 20px -6px rgba(15, 23, 42, 0.35);
}

#sm-rail-tooltip.visible {
    opacity: 1;
    transform: translateX(0);
}

#sm-rail-flyout {
    position: fixed;
    z-index: 999998;
    width: 260px;
    max-height: min(68vh, 460px);
    background: #FFFFFF;
    border: 1px solid var(--border);
    border-radius: 14px;
    box-shadow: 0 18px 40px -12px rgba(15, 23, 42, 0.18), 0 4px 12px -4px rgba(15, 23, 42, 0.06);
    display: none;
    flex-direction: column;
    overflow: hidden;
    font-family: 'Plus Jakarta Sans', system-ui, sans-serif;
}

#sm-rail-flyout.open {
    display: flex;
    animation: smFadeIn 140ms ease both;
}

.sm-flyout-head {
    padding: 11px 14px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--muted);
    border-bottom: 1px solid var(--border);
    flex-shrink: 0;
}

.sm-flyout-list {
    padding: 6px;
    overflow-y: auto;
    display: flex;
    flex-direction: column;
    gap: 2px;
}

.sm-flyout-item {
    display: flex;
    align-items: center;
    gap: 9px;
    width: 100%;
    padding: 8px 10px;
    border: none;
    border-radius: 8px;
    background: transparent;
    color: var(--text-secondary);
    font-family: inherit;
    font-size: 13px;
    font-weight: 500;
    text-align: left;
    cursor: pointer;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    transition: background 140ms ease, color 140ms ease;
}

.sm-flyout-item:hover,
.sm-flyout-item:focus-visible {
    background: var(--primary-soft);
    color: var(--primary);
    outline: none;
}

.sm-flyout-item.active {
    background: var(--primary-soft);
    color: var(--primary);
    font-weight: 600;
}

.sm-flyout-empty {
    padding: 14px 12px;
    font-size: 12.5px;
    color: var(--muted);
    text-align: center;
}

/* Top-right ChatGPT-style sidebar panel icon button (zero text) */
.sm-panel-toggle {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 34px;
    height: 34px;
    margin-left: auto;
    padding: 0;
    border: 1px solid transparent;
    border-radius: 9px;
    background: transparent;
    color: var(--text-secondary);
    cursor: pointer;
    flex-shrink: 0;
    transition: background 150ms ease, color 150ms ease, border-color 150ms ease;
}

.sm-panel-toggle:hover {
    background: var(--surface-muted);
    color: var(--primary);
    border-color: var(--border);
}

.sm-panel-toggle:focus-visible {
    outline: 2px solid var(--primary);
    outline-offset: 2px;
}

.sm-panel-toggle-logo {
    display: none;
    width: 100%;
    height: 100%;
    align-items: center;
    justify-content: center;
}

.sm-panel-toggle-logo .sm-brand-logo {
    width: 100%;
    height: 100%;
    border-radius: 10px;
    object-fit: cover;
    display: block;
    box-shadow: 0 3px 10px rgba(37, 99, 235, 0.22);
}

.sm-panel-toggle-icon {
    display: inline-flex;
    align-items: center;
    justify-content: center;
}

@media (max-width: 768px) {
    .sm-panel-toggle {
        display: none !important;
    }
}

/* ==========================================
   COLLAPSED 56px ICON RAIL (Desktop & Tablet >= 769px)
   Mobile (< 768px) uses Streamlit's native slide-in drawer
   ========================================== */
@media (min-width: 769px) {
    /* Hide Streamlit's default sidebar header & bottom collapse button completely */
    [data-testid="stSidebar"] [data-testid="stSidebarHeader"],
    [data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"] {
        display: none !important;
        height: 0 !important;
        min-height: 0 !important;
        padding: 0 !important;
        margin: 0 !important;
        border: none !important;
        overflow: hidden !important;
    }

    html.sm-sidebar-collapsed [data-testid="stSidebar"] {
        width: 56px !important;
        min-width: 56px !important;
        max-width: 56px !important;
        overflow: visible !important;
    }

    html.sm-sidebar-collapsed [data-testid="stSidebar"] [data-testid="stSidebarContent"] {
        overflow-x: hidden !important;
        overflow-y: auto !important;
        scrollbar-gutter: auto !important;
        padding-left: 0 !important;
        padding-right: 0 !important;
    }

    html.sm-sidebar-collapsed [data-testid="stSidebar"] [data-testid="stSidebarUserContent"] {
        padding-left: 6px !important;
        padding-right: 6px !important;
        align-items: center !important;
    }

    html.sm-sidebar-collapsed [data-testid="stSidebar"] [data-testid="stSidebarUserContent"] [data-testid="stVerticalBlock"] {
        align-items: center !important;
        gap: 0.35rem !important;
    }

    /* Hide text labels, section headings, inline list items, dividers, and Library Overview */
    html.sm-sidebar-collapsed [data-testid="stSidebar"] .sm-brand-text-wrap,
    html.sm-sidebar-collapsed [data-testid="stSidebar"] .sm-side-label,
    html.sm-sidebar-collapsed [data-testid="stSidebar"] hr,
    html.sm-sidebar-collapsed [data-testid="stSidebar"] .st-key-side_overview_sticky,
    html.sm-sidebar-collapsed [data-testid="stSidebar"] [data-testid="stLayoutWrapper"]:has(.st-key-side_overview_sticky),
    html.sm-sidebar-collapsed [data-testid="stSidebar"] [data-testid="stElementContainer"]:has(.sm-side-label),
    html.sm-sidebar-collapsed [data-testid="stSidebar"] [data-testid="stElementContainer"]:has(hr),
    html.sm-sidebar-collapsed [data-testid="stSidebar"] [data-testid="stCaptionContainer"],
    html.sm-sidebar-collapsed [data-testid="stSidebar"] div[class*="st-key-chat_"],
    html.sm-sidebar-collapsed [data-testid="stSidebar"] div[class*="st-key-del_"],
    html.sm-sidebar-collapsed [data-testid="stSidebar"] div[class*="st-key-side_sub_"],
    html.sm-sidebar-collapsed [data-testid="stSidebar"] .st-key-side_add_subject,
    html.sm-sidebar-collapsed [data-testid="stSidebar"] .st-key-side_toggle_chats,
    html.sm-sidebar-collapsed [data-testid="stSidebar"] .st-key-side_toggle_subjects,
    html.sm-sidebar-collapsed [data-testid="stSidebar"] [data-testid="stHorizontalBlock"]:has(div[class*="st-key-chat_"]),
    html.sm-sidebar-collapsed [data-testid="stSidebar"] [data-testid="stElementContainer"]:has(div[class*="st-key-chat_"]),
    html.sm-sidebar-collapsed [data-testid="stSidebar"] [data-testid="stElementContainer"]:has(div[class*="st-key-side_sub_"]),
    html.sm-sidebar-collapsed [data-testid="stSidebar"] [data-testid="stElementContainer"]:has(.st-key-side_add_subject),
    html.sm-sidebar-collapsed [data-testid="stSidebar"] [data-testid="stElementContainer"]:has(.st-key-side_toggle_chats),
    html.sm-sidebar-collapsed [data-testid="stSidebar"] [data-testid="stElementContainer"]:has(.st-key-side_toggle_subjects),
    html.sm-sidebar-collapsed [data-testid="stSidebar"] .sm-rail-trigger[data-sm-flyout="subjects"],
    html.sm-sidebar-collapsed [data-testid="stSidebar"] [data-testid="stElementContainer"]:has(.sm-rail-trigger[data-sm-flyout="subjects"]),
    html.sm-sidebar-collapsed [data-testid="stSidebar"] .st-key-nav_assistant,
    html.sm-sidebar-collapsed [data-testid="stSidebar"] [data-testid="stElementContainer"]:has(.st-key-nav_assistant) {
        display: none !important;
    }

    /* Show only Chat History flyout trigger icon */
    html.sm-sidebar-collapsed [data-testid="stSidebar"] .sm-rail-trigger[data-sm-flyout="chats"] {
        display: flex !important;
    }

    /* Keep toggle centered at the top of the 56px rail; hide logo text & logo */
    html.sm-sidebar-collapsed [data-testid="stSidebar"] .sm-brand-row {
        justify-content: center !important;
        padding: 2px 0 8px !important;
    }

    html.sm-sidebar-collapsed [data-testid="stSidebar"] .sm-brand-logo-wrap {
        display: none !important;
    }

    html.sm-sidebar-collapsed [data-testid="stSidebar"] .sm-panel-toggle {
        margin: 0 auto !important;
        width: 38px !important;
        height: 38px !important;
        border-radius: 10px !important;
        border-color: transparent !important;
        background: transparent !important;
    }

    html.sm-sidebar-collapsed [data-testid="stSidebar"] .sm-panel-toggle .sm-panel-toggle-logo {
        display: flex !important;
    }

    html.sm-sidebar-collapsed [data-testid="stSidebar"] .sm-panel-toggle .sm-panel-toggle-icon {
        display: none !important;
    }

    html.sm-sidebar-collapsed [data-testid="stSidebar"] .sm-panel-toggle:hover,
    html.sm-sidebar-collapsed [data-testid="stSidebar"] .sm-panel-toggle:focus-visible {
        background: var(--primary-soft) !important;
        border-color: var(--primary-border) !important;
        color: var(--primary) !important;
    }

    html.sm-sidebar-collapsed [data-testid="stSidebar"] .sm-panel-toggle:hover .sm-panel-toggle-logo,
    html.sm-sidebar-collapsed [data-testid="stSidebar"] .sm-panel-toggle:focus-visible .sm-panel-toggle-logo {
        display: none !important;
    }

    html.sm-sidebar-collapsed [data-testid="stSidebar"] .sm-panel-toggle:hover .sm-panel-toggle-icon,
    html.sm-sidebar-collapsed [data-testid="stSidebar"] .sm-panel-toggle:focus-visible .sm-panel-toggle-icon {
        display: flex !important;
    }

    /* Centered 38x38 icon-only nav & New Chat buttons */
    html.sm-sidebar-collapsed [data-testid="stSidebar"] div[class*="st-key-nav_"],
    html.sm-sidebar-collapsed [data-testid="stSidebar"] .st-key-new_chat {
        width: 38px !important;
        margin: 0 auto !important;
    }

    html.sm-sidebar-collapsed [data-testid="stSidebar"] div[class*="st-key-nav_"] button,
    html.sm-sidebar-collapsed [data-testid="stSidebar"] .st-key-new_chat button {
        width: 38px !important;
        min-width: 38px !important;
        height: 38px !important;
        min-height: 38px !important;
        padding: 0 !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        gap: 0 !important;
        overflow: hidden !important;
        white-space: nowrap !important;
    }

    html.sm-sidebar-collapsed [data-testid="stSidebar"] div[class*="st-key-nav_"] button > div,
    html.sm-sidebar-collapsed [data-testid="stSidebar"] .st-key-new_chat button > div {
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        width: 100% !important;
        height: 100% !important;
        padding: 0 !important;
        margin: 0 !important;
        gap: 0 !important;
    }

    html.sm-sidebar-collapsed [data-testid="stSidebar"] div[class*="st-key-nav_"] button [data-testid="stMarkdownContainer"],
    html.sm-sidebar-collapsed [data-testid="stSidebar"] .st-key-new_chat button [data-testid="stMarkdownContainer"],
    html.sm-sidebar-collapsed [data-testid="stSidebar"] div[class*="st-key-nav_"] button p,
    html.sm-sidebar-collapsed [data-testid="stSidebar"] .st-key-new_chat button p {
        display: none !important;
        width: 0 !important;
        margin: 0 !important;
        padding: 0 !important;
    }

    html.sm-sidebar-collapsed [data-testid="stSidebar"] div[class*="st-key-nav_"] button [data-testid="stIconMaterial"],
    html.sm-sidebar-collapsed [data-testid="stSidebar"] .st-key-new_chat button [data-testid="stIconMaterial"] {
        margin: 0 !important;
        padding: 0 !important;
        line-height: 1 !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
    }

    /* Hide Streamlit's resize handle drag jitter while collapsed */
    html.sm-sidebar-collapsed [data-testid="stSidebarResizeHandle"] {
        pointer-events: none !important;
        opacity: 0 !important;
    }
}

[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
    display: flex !important;
    flex-direction: column !important;
    height: 100vh !important;
    height: 100dvh !important;
    max-height: 100dvh !important;
    overflow: hidden !important;
    padding-top: 0 !important;
    padding-bottom: 0 !important;
}

[data-testid="stSidebar"] [data-testid="stSidebarUserContent"] {
    order: 1 !important;
    flex: 1 1 0% !important;
    min-height: 0 !important;
    display: flex !important;
    flex-direction: column !important;
    overflow: hidden !important;
    padding-top: 0.9rem !important;
    padding-bottom: 0 !important;
}

[data-testid="stSidebar"] [data-testid="stSidebarUserContent"] > div {
    flex: 1 1 0% !important;
    min-height: 0 !important;
    display: flex !important;
    flex-direction: column !important;
    overflow: hidden !important;
}

[data-testid="stSidebar"] [data-testid="stSidebarUserContent"] > div > [data-testid="stVerticalBlock"] {
    flex: 1 1 0% !important;
    min-height: 0 !important;
    display: flex !important;
    flex-direction: column !important;
    overflow: hidden !important;
    gap: 0.35rem !important;
}

/* Scrollable middle region between top brand row and pinned Library Overview */
[data-testid="stSidebar"] [data-testid="stVerticalBlock"] > :has(.st-key-side_scroll_area),
[data-testid="stSidebar"] .st-key-side_scroll_area {
    flex: 1 1 0% !important;
    min-height: 0 !important;
    display: flex !important;
    flex-direction: column !important;
    overflow-y: auto !important;
    overflow-x: hidden !important;
    padding-bottom: 0.75rem !important;
}

[data-testid="stSidebar"] [data-testid="stVerticalBlock"] > :has(.st-key-side_scroll_area) {
    overflow: hidden !important;
    padding-bottom: 0 !important;
}

html.sm-sidebar-collapsed [data-testid="stSidebar"] .st-key-side_scroll_area {
    align-items: center !important;
    scrollbar-gutter: auto !important;
}

/* Pinned Library Overview anchored at bottom of sidebar */
[data-testid="stSidebar"] .st-key-side_overview_sticky {
    flex: 0 0 auto !important;
    position: relative !important;
    z-index: 15 !important;
    margin: 0 !important;
    padding: 0.65rem 0 0.85rem !important;
    background: var(--surface) !important;
    border-top: 1px solid var(--border) !important;
}

html.sm-dark [data-testid="stSidebar"] .st-key-side_overview_sticky {
    background: var(--surface) !important;
    border-top: 1px solid var(--border-strong) !important;
}

/* Subtle "See more" / "See less" link buttons in sidebar */
[data-testid="stSidebar"] .st-key-side_toggle_chats button,
[data-testid="stSidebar"] .st-key-side_toggle_subjects button {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    justify-content: flex-start !important;
    min-height: 28px !important;
    height: 28px !important;
    padding: 2px 8px !important;
}

[data-testid="stSidebar"] .st-key-side_toggle_chats button > div,
[data-testid="stSidebar"] .st-key-side_toggle_subjects button > div {
    justify-content: flex-start !important;
}

[data-testid="stSidebar"] .st-key-side_toggle_chats button p,
[data-testid="stSidebar"] .st-key-side_toggle_subjects button p {
    font-size: 12.5px !important;
    font-weight: 600 !important;
    color: var(--primary) !important;
}

[data-testid="stSidebar"] .st-key-side_toggle_chats button:hover,
[data-testid="stSidebar"] .st-key-side_toggle_subjects button:hover {
    background: var(--primary-soft) !important;
    transform: none !important;
}

[data-testid="stSidebar"] .st-key-side_overview_sticky .sm-side-label {
    padding-top: 2px !important;
    padding-bottom: 6px !important;
}

[data-testid="stSidebar"] [data-testid="stSidebarHeader"] {
    padding: 0.5rem 0.5rem 0.25rem !important;
    min-height: 0 !important;
    height: auto !important;
    background: var(--surface) !important;
    justify-content: flex-end !important;
}

[data-testid="stExpandSidebarButton"] button,
[data-testid="collapsedControl"] button {
    border-radius: var(--radius-sm) !important;
    color: var(--text) !important;
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    min-width: 36px !important;
    min-height: 36px !important;
}

[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
    gap: 0.55rem !important;
}

[data-testid="stSidebar"] hr {
    margin: 0.7rem 0 !important;
}

[data-testid="stSidebar"] [data-testid="stElementContainer"]:has(.sm-side-label),
[data-testid="stSidebar"] [data-testid="stMarkdown"]:has(.sm-side-label),
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"]:has(.sm-side-label) {
    height: auto !important;
    min-height: 28px !important;
    margin: 0 0 8px 0 !important;
    padding: 0 !important;
    overflow: visible !important;
    position: relative !important;
    z-index: 2 !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdown"] {
    margin-bottom: 0 !important;
}

[data-testid="stSidebar"] [data-testid="stElementContainer"]:has(.sm-brand-row) {
    margin-bottom: 8px !important;
}

[data-testid="stSidebar"] .st-key-nav_dashboard,
[data-testid="stSidebar"] .st-key-new_chat {
    margin-top: 4px !important;
}

[data-testid="stSidebar"] .st-key-nav_dashboard button,
[data-testid="stSidebar"] .st-key-new_chat button {
    transform: none !important;
}

[data-testid="stSidebar"]::-webkit-scrollbar,
[data-testid="stSidebarContent"]::-webkit-scrollbar {
    width: 6px;
}

[data-testid="stSidebar"]::-webkit-scrollbar-thumb,
[data-testid="stSidebarContent"]::-webkit-scrollbar-thumb {
    background: var(--border-strong);
    border-radius: 999px;
}

.sm-brand-row {
    display: flex;
    align-items: center;
    gap: 11px;
    padding: 4px 4px 10px;
}

.sm-brand-logo {
    width: 38px;
    height: 38px;
    border-radius: 10px;
    object-fit: cover;
    flex-shrink: 0;
    box-shadow: 0 3px 10px rgba(37, 99, 235, 0.22);
}

.sm-brand-name {
    font-size: 17px;
    font-weight: 800;
    letter-spacing: -0.025em;
    color: var(--text);
    line-height: 1.15;
}

.sm-brand-name span {
    color: var(--primary);
}

.sm-brand-sub {
    font-size: 11.5px;
    font-weight: 500;
    color: var(--muted);
    margin-top: 1px;
}

.sm-side-label {
    display: block;
    font-size: 10.5px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--muted);
    line-height: 1.6;
    padding: 10px 4px 6px;
    margin: 0;
}

[data-testid="stSidebar"] div[class*="st-key-nav_"] button {
    justify-content: flex-start !important;
    border: none !important;
    background: transparent !important;
    color: var(--text-secondary) !important;
    border-radius: var(--radius-sm) !important;
    min-height: 38px !important;
    padding: 0 10px !important;
    font-weight: 500 !important;
    box-shadow: none !important;
}

[data-testid="stSidebar"] div[class*="st-key-nav_"] button > div {
    justify-content: flex-start !important;
}

[data-testid="stSidebar"] div[class*="st-key-nav_"] button:hover {
    background: var(--surface-muted) !important;
    color: var(--text) !important;
    transform: none !important;
    box-shadow: none !important;
}

[data-testid="stSidebar"] div[class*="st-key-nav_"] button[kind="primary"],
[data-testid="stSidebar"] div[class*="st-key-nav_"] button[data-testid^="stBaseButton-primary"] {
    background: var(--primary-soft) !important;
    color: var(--primary) !important;
    border: none !important;
    box-shadow: none !important;
    font-weight: 700 !important;
}

[data-testid="stSidebar"] div[class*="st-key-nav_"] button[kind="primary"] p,
[data-testid="stSidebar"] div[class*="st-key-nav_"] button[kind="primary"] [data-testid="stIconMaterial"],
[data-testid="stSidebar"] div[class*="st-key-nav_"] button[data-testid^="stBaseButton-primary"] p,
[data-testid="stSidebar"] div[class*="st-key-nav_"] button[data-testid^="stBaseButton-primary"] [data-testid="stIconMaterial"],
[data-testid="stSidebar"] div[class*="st-key-nav_"] button[data-testid^="stBaseButton-primary"]:hover p,
[data-testid="stSidebar"] div[class*="st-key-nav_"] button[data-testid^="stBaseButton-primary"]:hover [data-testid="stIconMaterial"] {
    color: var(--primary) !important;
    font-weight: 700 !important;
}

[data-testid="stSidebar"] div[class*="st-key-nav_"] button[data-testid^="stBaseButton-primary"]:hover {
    background: #E0ECFF !important;
}

.st-key-new_chat button {
    background: var(--primary) !important;
    border: none !important;
    color: #FFFFFF !important;
    border-radius: var(--radius-sm) !important;
    min-height: 40px !important;
    font-weight: 600 !important;
    box-shadow: 0 4px 12px rgba(37, 99, 235, 0.22) !important;
}

.st-key-new_chat button:hover {
    background: var(--primary-hover) !important;
    color: #FFFFFF !important;
}

.st-key-new_chat button p,
.st-key-new_chat button span,
.st-key-new_chat button [data-testid="stIconMaterial"],
.st-key-new_chat button:hover p,
.st-key-new_chat button:hover [data-testid="stIconMaterial"] {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] div[class*="st-key-chat_"] button {
    justify-content: flex-start !important;
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    min-height: 34px !important;
    padding: 4px 8px !important;
}

[data-testid="stSidebar"] div[class*="st-key-chat_"] button > div {
    justify-content: flex-start !important;
    min-width: 0 !important;
    max-width: 100% !important;
    overflow: hidden !important;
}

[data-testid="stSidebar"] div[class*="st-key-chat_"] button [data-testid="stMarkdownContainer"] {
    min-width: 0 !important;
    max-width: 100% !important;
    overflow: hidden !important;
}

[data-testid="stSidebar"] div[class*="st-key-chat_"] button p {
    font-size: 13px !important;
    font-weight: 500 !important;
    display: block !important;
    max-width: 100% !important;
    white-space: nowrap !important;
    overflow: hidden !important;
    text-overflow: ellipsis !important;
    color: var(--text-secondary) !important;
}

[data-testid="stSidebar"] div[class*="st-key-chat_"] button:hover {
    background: var(--surface-muted) !important;
    transform: none !important;
}

[data-testid="stSidebar"] div[class*="st-key-chat_"] button[data-testid^="stBaseButton-primary"] {
    background: var(--primary-soft) !important;
    border-left: 3px solid var(--primary) !important;
    border-radius: 4px 8px 8px 4px !important;
}

[data-testid="stSidebar"] div[class*="st-key-chat_"] button[data-testid^="stBaseButton-primary"] p {
    color: var(--primary) !important;
    font-weight: 600 !important;
}

[data-testid="stSidebar"] div[class*="st-key-del_"] button {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    min-height: 30px !important;
    padding: 0 4px !important;
    color: var(--muted) !important;
}

[data-testid="stSidebar"] div[class*="st-key-del_"] button:hover {
    color: var(--danger) !important;
    background: var(--danger-soft) !important;
    transform: none !important;
}

@media (hover: hover) and (pointer: fine) {
    [data-testid="stSidebar"] div[class*="st-key-del_"] { opacity: 0; transition: opacity 0.15s ease; }
    [data-testid="stSidebar"] [data-testid="stHorizontalBlock"]:hover div[class*="st-key-del_"],
    [data-testid="stSidebar"] [data-testid="stHorizontalBlock"]:focus-within div[class*="st-key-del_"] { opacity: 1; }
}

[data-testid="stSidebar"] div[class*="st-key-side_sub_"] button,
[data-testid="stSidebar"] .st-key-side_add_subject button {
    justify-content: flex-start !important;
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    min-height: 32px !important;
    padding: 2px 8px !important;
}

[data-testid="stSidebar"] div[class*="st-key-side_sub_"] button > div,
[data-testid="stSidebar"] .st-key-side_add_subject button > div {
    justify-content: flex-start !important;
    min-width: 0;
}

[data-testid="stSidebar"] div[class*="st-key-side_sub_"] button p {
    font-size: 13px !important;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    color: var(--text-secondary) !important;
}

[data-testid="stSidebar"] .st-key-side_add_subject button p,
[data-testid="stSidebar"] .st-key-side_add_subject button [data-testid="stIconMaterial"] {
    font-size: 13px !important;
    color: var(--primary) !important;
    font-weight: 600 !important;
}

[data-testid="stSidebar"] div[class*="st-key-side_sub_"] button:hover,
[data-testid="stSidebar"] .st-key-side_add_subject button:hover {
    background: var(--primary-soft) !important;
    transform: none !important;
}

.sm-side-stats {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
    margin-top: 2px;
}

.sm-side-stat {
    background: var(--bg);
    border: 1px solid var(--border);
    border-radius: var(--radius-sm);
    padding: 10px 12px;
}

.sm-side-stat-val {
    font-size: 19px;
    font-weight: 800;
    color: var(--text);
    line-height: 1.1;
}

.sm-side-stat-lbl {
    font-size: 11px;
    font-weight: 500;
    color: var(--muted);
    margin-top: 2px;
}

/* ==========================================
   STICKY HEADER BREADCRUMBS & SECTION HEADINGS
   ========================================== */
.sm-breadcrumb {
    display: inline-flex;
    align-items: center;
    flex-wrap: nowrap;
    gap: 8px;
    font-size: 13.5px;
    line-height: 1;
    color: var(--muted);
    font-weight: 500;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

.sm-breadcrumb .sm-bc-sep {
    color: #94A3B8;
    font-size: 15px;
    line-height: 1;
}

.sm-breadcrumb strong {
    color: var(--text);
    font-weight: 700;
}

.sm-section-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    margin: 22px 0 12px;
}

.sm-section-title {
    font-size: 16px;
    font-weight: 700;
    letter-spacing: -0.015em;
    color: var(--text);
    margin: 0;
}

.sm-section-sub {
    font-size: 12.5px;
    color: var(--muted);
    font-weight: 500;
}

/* ==========================================
   WELCOME LANDING PAGE (Pixel-Perfect Reference)
   ========================================== */
.st-key-welcome_header_bar {
    background: transparent !important;
    border: none !important;
    border-bottom: none !important;
    box-shadow: none !important;
    width: 100% !important;
    max-width: none !important;
    margin: 0 !important;
    padding: 12px 0 10px !important;
    height: auto !important;
    min-height: 54px !important;
    display: flex !important;
    align-items: center !important;
}

.st-key-welcome_header_bar [data-testid="stHorizontalBlock"] {
    width: 100% !important;
    align-items: center !important;
    gap: 0 !important;
}

.st-key-welcome_header_bar [data-testid="stElementContainer"],
.st-key-welcome_header_bar [data-testid="stMarkdown"],
.st-key-welcome_header_bar [data-testid="stMarkdownContainer"] {
    margin: 0 !important;
    padding: 0 !important;
}

.st-key-welcome_header_bar [data-testid="stColumn"] {
    display: flex !important;
    align-items: center !important;
}

.st-key-welcome_header_bar [data-testid="stColumn"]:last-child {
    justify-content: flex-end !important;
}

.sm-w-logo-box {
    width: 34px;
    height: 34px;
    border-radius: 9px;
    background: #2563EB;
    color: #FFFFFF;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    box-shadow: 0 2px 6px rgba(37, 99, 235, 0.22);
}

.sm-w-logo-img {
    width: 34px;
    height: 34px;
    border-radius: 9px;
    object-fit: cover;
    display: block;
    flex-shrink: 0;
    box-shadow: 0 2px 6px rgba(37, 99, 235, 0.22);
}

.sm-w-brand-text {
    font-size: 16.5px;
    font-weight: 800;
    letter-spacing: -0.025em;
    color: #101828;
    line-height: 1;
}

.sm-w-brand-text span {
    color: #2563EB;
}

.sm-w-nav-links {
    display: flex;
    align-items: center;
    justify-content: flex-end;
    gap: 28px;
    white-space: nowrap;
}

.sm-w-nav-links a {
    color: #475569;
    text-decoration: none;
    font-size: 13.5px;
    font-weight: 600;
    transition: color 0.15s ease;
}

.sm-w-nav-links a:hover {
    color: #2563EB;
}

.st-key-welcome_top_open {
    display: flex !important;
    justify-content: flex-end !important;
}

.st-key-welcome_top_open button {
    background: #FFFFFF !important;
    color: #101828 !important;
    border: 1px solid #E5E7EB !important;
    border-radius: 9px !important;
    min-height: 36px !important;
    height: 36px !important;
    padding: 0 14px !important;
    font-size: 13px !important;
    font-weight: 600 !important;
    box-shadow: 0 1px 2px rgba(16, 24, 40, 0.04) !important;
    width: auto !important;
}

.st-key-welcome_top_open button:hover {
    border-color: #BFDBFE !important;
    background: #EFF6FF !important;
    color: #2563EB !important;
    transform: none !important;
}

.st-key-welcome_hero_card {
    background:
        radial-gradient(circle at 74% 52%, rgba(37, 99, 235, 0.10), transparent 44%),
        linear-gradient(135deg, #F3F8FF 0%, #E7F0FF 100%) !important;
    border: 1px solid #DBEAFE !important;
    border-radius: 22px !important;
    padding: 40px 56px !important;
    min-height: clamp(460px, calc(100vh - 142px), 630px) !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    box-shadow: 0 1px 3px rgba(16, 24, 40, 0.03) !important;
    margin-top: 6px !important;
    margin-bottom: 16px !important;
    overflow: hidden !important;
}

.st-key-welcome_hero_card > [data-testid="stVerticalBlockBorderWrapper"],
.st-key-welcome_hero_card > [data-testid="stVerticalBlock"] {
    width: 100% !important;
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
}

.st-key-welcome_hero_card [data-testid="stHorizontalBlock"] {
    width: 100% !important;
    align-items: center !important;
}

.st-key-welcome_hero_card [data-testid="stColumn"] {
    display: flex !important;
    flex-direction: column !important;
    justify-content: center !important;
}

.sm-w-left {
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    margin-bottom: 24px;
}

.sm-w-left h1,
.sm-w-left p {
    padding: 0 !important;
}

.st-key-welcome_hero_card .st-key-welcome_to_dashboard {
    margin: 0 !important;
}

.st-key-welcome_to_dashboard button {
    min-width: 226px !important;
    min-height: 46px !important;
    height: 46px !important;
    padding: 0 22px !important;
    border-radius: 10px !important;
    font-size: 14px !important;
    font-weight: 700 !important;
    letter-spacing: -0.01em !important;
    background: #2563EB !important;
    border: none !important;
    box-shadow: 0 8px 18px -6px rgba(37, 99, 235, 0.45) !important;
    transition: background 0.16s ease, box-shadow 0.16s ease !important;
}

.st-key-welcome_to_dashboard button:hover {
    background: #1D4ED8 !important;
    transform: none !important;
    box-shadow: 0 10px 22px -6px rgba(37, 99, 235, 0.55) !important;
}

.sm-w-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 5px 12px;
    border-radius: 999px;
    background: #FFFFFF;
    border: 1px solid #DBEAFE;
    color: #2563EB;
    font-size: 11.5px;
    font-weight: 700;
    margin-bottom: 18px;
}

.sm-w-title {
    font-size: clamp(42px, 5vw, 66px) !important;
    font-weight: 800 !important;
    letter-spacing: -0.045em !important;
    line-height: 1.05 !important;
    color: #101828 !important;
    margin: 0 0 16px 0 !important;
    padding: 0 !important;
}

.sm-w-title [data-testid="stHeaderActionElements"],
.sm-w-title > span:has(> a),
.sm-w-title > span:empty {
    display: none !important;
    width: 0 !important;
    height: 0 !important;
    margin: 0 !important;
    padding: 0 !important;
}

.sm-sr-only {
    position: absolute !important;
    width: 1px !important;
    height: 1px !important;
    padding: 0 !important;
    margin: -1px !important;
    overflow: hidden !important;
    clip: rect(0, 0, 0, 0) !important;
    white-space: nowrap !important;
    border: 0 !important;
}

.sm-type-row {
    display: block;
    line-height: 1.05;
}

.sm-type-slot {
    display: inline-grid;
    align-items: baseline;
    vertical-align: top;
}

.sm-type-ghost {
    grid-area: 1 / 1;
    visibility: hidden;
    white-space: nowrap;
    padding-right: 6px;
}

.sm-type-live {
    grid-area: 1 / 1;
    width: 0%;
    opacity: 0;
    overflow: hidden;
    white-space: nowrap;
    box-sizing: border-box;
    padding-right: 0;
    border-right: 3px solid transparent;
}

.sm-type-1 {
    animation:
        sm-type-reveal 0.84s steps(14, end) 0.15s 1 forwards,
        sm-cursor-line1 0.84s step-end 0.15s 1 forwards;
}

.sm-type-2 {
    animation:
        sm-type-reveal 0.66s steps(11, end) 1.27s 1 forwards,
        sm-cursor-line2 3.10s linear 1.27s 1 forwards;
}

@keyframes sm-type-reveal {
    0% { width: 0%; padding-right: 0; opacity: 1; }
    1% { padding-right: 5px; opacity: 1; }
    100% { width: 100%; padding-right: 5px; opacity: 1; }
}

@keyframes sm-cursor-line1 {
    0% { border-right-color: currentColor; }
    99.9% { border-right-color: currentColor; }
    100% { border-right-color: transparent; }
}

/* Line 2: 0-21% typing (0.66s), 21-86% blinking (2.0s), 86-100% fade out */
@keyframes sm-cursor-line2 {
    0%, 21.3% { border-right-color: currentColor; }
    21.4%, 29.4% { border-right-color: transparent; }
    29.5%, 37.5% { border-right-color: currentColor; }
    37.6%, 45.6% { border-right-color: transparent; }
    45.7%, 53.7% { border-right-color: currentColor; }
    53.8%, 61.8% { border-right-color: transparent; }
    61.9%, 69.9% { border-right-color: currentColor; }
    70.0%, 78.0% { border-right-color: transparent; }
    78.1%, 85.8% { border-right-color: currentColor; }
    100% { border-right-color: transparent; }
}

@media (max-width: 768px) {
    .sm-type-row {
        display: flex;
        justify-content: center;
    }
}

@media (prefers-reduced-motion: reduce) {
    .sm-type-live {
        width: 100% !important;
        opacity: 1 !important;
        padding-right: 5px !important;
        animation: none !important;
        border-right-color: transparent !important;
    }
}

.sm-w-title .accent {
    color: #2563EB;
    display: block;
    background: none;
    -webkit-text-fill-color: #2563EB;
}

.sm-w-desc {
    font-size: 16px;
    line-height: 1.6;
    color: #475569;
    max-width: 460px;
    margin: 0 !important;
    padding: 0 !important;
}

.sm-w-illus {
    display: flex;
    align-items: center;
    justify-content: center;
    animation: none;
}

.sm-w-illus svg {
    width: 100%;
    max-width: 490px;
    height: auto;
    overflow: visible;
}

/* Hero illustration pure-CSS animations (transform, opacity, stroke-dashoffset only) */
.sm-illus-orbit {
    transform-box: view-box;
    transform-origin: 195px 140px;
    animation: sm-illus-spin 40s linear infinite;
}

.sm-illus-doc-group {
    will-change: transform;
    animation: sm-illus-float-doc 5s ease-in-out infinite;
}

.sm-illus-chart-line {
    stroke-dasharray: 76;
    stroke-dashoffset: 76;
    animation: sm-illus-draw 1.1s ease-out 0.45s 1 forwards;
}

.sm-illus-chart-dot {
    opacity: 0;
    animation: sm-illus-fade-in 0.3s ease-out 1.45s 1 forwards;
}

.sm-illus-badge-1 {
    will-change: transform;
    animation: sm-illus-float-b1 6.2s ease-in-out -1.4s infinite;
}

.sm-illus-badge-1-in {
    opacity: 0;
    animation: sm-illus-badge-enter 0.6s ease-out 0.3s 1 forwards;
}

.sm-illus-badge-2 {
    will-change: transform;
    animation: sm-illus-float-b2 7s ease-in-out -2.8s infinite;
}

.sm-illus-badge-2-in {
    opacity: 0;
    animation: sm-illus-badge-enter 0.6s ease-out 0.65s 1 forwards;
}

.sm-illus-twinkle {
    transform-box: fill-box;
    transform-origin: center;
    will-change: transform, opacity;
}
.sm-tw-1 { animation: sm-illus-twinkle 3.2s ease-in-out -0.4s infinite; }
.sm-tw-2 { animation: sm-illus-twinkle 3.9s ease-in-out -1.7s infinite; }
.sm-tw-3 { animation: sm-illus-twinkle 4.4s ease-in-out -0.9s infinite; }
.sm-tw-4 { animation: sm-illus-twinkle 3.6s ease-in-out -2.2s infinite; }
.sm-tw-5 { animation: sm-illus-twinkle 4.8s ease-in-out -1.1s infinite; }
.sm-tw-6 { animation: sm-illus-twinkle 4.1s ease-in-out -2.9s infinite; }

@keyframes sm-illus-spin {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
}

@keyframes sm-illus-float-doc {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-8px); }
}

@keyframes sm-illus-float-b1 {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-5px); }
}

@keyframes sm-illus-float-b2 {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-6px); }
}

@keyframes sm-illus-badge-enter {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes sm-illus-draw {
    from { stroke-dashoffset: 76; }
    to { stroke-dashoffset: 0; }
}

@keyframes sm-illus-fade-in {
    from { opacity: 0; }
    to { opacity: 1; }
}

@keyframes sm-illus-twinkle {
    0%, 100% { opacity: 0.45; transform: scale(0.88); }
    50% { opacity: 1; transform: scale(1.08); }
}

@media (prefers-reduced-motion: reduce) {
    .sm-illus-orbit,
    .sm-illus-doc-group,
    .sm-illus-chart-line,
    .sm-illus-chart-dot,
    .sm-illus-badge-1,
    .sm-illus-badge-1-in,
    .sm-illus-badge-2,
    .sm-illus-badge-2-in,
    .sm-illus-twinkle {
        animation: none !important;
        transform: none !important;
        opacity: 1 !important;
        stroke-dashoffset: 0 !important;
    }
}

.sm-cap-strip {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    background: #FFFFFF;
    border: 1px solid #E5E7EB;
    border-radius: 12px;
    overflow: hidden;
    margin: 14px 0 46px;
    box-shadow: 0 1px 2px rgba(16, 24, 40, 0.03);
}

.sm-cap-item {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 9px;
    padding: 15px 16px;
    font-size: 13px;
    font-weight: 600;
    color: #334155;
    border-right: 1px solid #E5E7EB;
}

.sm-cap-item:hover {
    background: #FFFFFF;
    color: #334155;
}

.sm-cap-item:last-child { border-right: none; }
.sm-cap-item svg { color: #2563EB; flex-shrink: 0; }

.sm-w-sec-kicker {
    text-align: center;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #2563EB;
    margin-bottom: 8px;
}

.sm-w-sec-title {
    text-align: center;
    font-size: clamp(26px, 3.6vw, 38px);
    font-weight: 800;
    letter-spacing: -0.035em;
    color: #101828;
    line-height: 1.12;
    margin: 0 0 8px;
}

.sm-w-sec-sub {
    text-align: center;
    font-size: 14px;
    color: #64748B;
    margin: 0 0 26px;
}

.sm-feat-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 16px;
    margin-bottom: 38px;
}

.sm-feat-card {
    background: #FFFFFF;
    border: 1px solid #E5E7EB;
    border-radius: 16px;
    padding: 24px 22px;
    box-shadow: 0 1px 3px rgba(16, 24, 40, 0.03);
    text-align: left;
    transition: border-color 0.18s ease, box-shadow 0.18s ease;
}

.sm-feat-card:hover {
    transform: none;
    border-color: #CBD5E1;
    box-shadow: 0 4px 12px rgba(16, 24, 40, 0.05);
}

.sm-icon-box {
    width: 38px;
    height: 38px;
    border-radius: 10px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    background: #EFF6FF;
    color: #2563EB;
    flex-shrink: 0;
}

.sm-icon-box.teal { background: #F0FDFA; color: #0D9488; }
.sm-icon-box.purple { background: #F5F3FF; color: #7C3AED; }
.sm-icon-box.amber { background: #FFFBEB; color: #B45309; }

.sm-feat-title {
    font-size: 17px;
    font-weight: 700;
    letter-spacing: -0.015em;
    color: #101828;
    margin: 18px 0 8px;
}

.sm-feat-desc {
    font-size: 13.5px;
    line-height: 1.58;
    color: #475569;
    margin: 0;
}

.sm-how-wrap {
    background: #FFFFFF;
    border: 1px solid #E5E7EB;
    border-radius: 20px;
    padding: 26px 26px 28px;
    margin-bottom: 28px;
    box-shadow: 0 1px 3px rgba(16, 24, 40, 0.03);
}

.sm-how-head {
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    margin-bottom: 20px;
    gap: 12px;
}

.sm-how-back {
    font-size: 12.5px;
    font-weight: 600;
    color: #101828;
    text-decoration: none;
    white-space: nowrap;
}

.sm-how-back:hover { color: #2563EB; }

.sm-steps-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 14px;
}

.sm-step-card {
    background: #F7F8FA;
    border: 1px solid #E5E7EB;
    border-radius: 14px;
    padding: 18px 16px;
    box-shadow: none;
}

.sm-step-card:hover {
    transform: none;
    border-color: #CBD5E1;
}

.sm-step-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 16px;
}

.sm-step-icon {
    color: #2563EB;
    display: inline-flex;
    align-items: center;
    justify-content: center;
}

.sm-step-num {
    font-size: 11px;
    font-weight: 700;
    color: #2563EB;
    background: #EFF6FF;
    border: 1px solid #DBEAFE;
    padding: 2px 8px;
    border-radius: 999px;
}

.sm-step-title {
    font-size: 14.5px;
    font-weight: 700;
    color: #101828;
    margin-bottom: 5px;
}

.sm-step-desc {
    font-size: 12.5px;
    color: #64748B;
    line-height: 1.48;
}

.st-key-welcome_footer_bar {
    border-top: 1px solid #E5E7EB !important;
    padding: 18px 0 6px !important;
    margin-top: 8px !important;
}

.st-key-welcome_footer_bar [data-testid="stHorizontalBlock"] {
    align-items: center !important;
}

.st-key-welcome_footer_open {
    display: flex !important;
    justify-content: flex-end !important;
}

.st-key-welcome_footer_open button {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    color: #2563EB !important;
    font-size: 13px !important;
    font-weight: 700 !important;
    min-height: 32px !important;
    padding: 0 4px !important;
    width: auto !important;
}

.st-key-welcome_footer_open button p,
.st-key-welcome_footer_open button [data-testid="stIconMaterial"] {
    color: #2563EB !important;
}

.st-key-welcome_footer_open button:hover {
    background: transparent !important;
    text-decoration: underline !important;
    transform: none !important;
}

/* ==========================================
   GRADIENT HERO BANNERS (Dashboard & Library)
   ========================================== */
.sm-banner {
    background: radial-gradient(circle at 92% 45%, rgba(37, 99, 235, 0.14), transparent 44%),
                linear-gradient(135deg, #F5F9FF 0%, #EBF3FF 100%);
    border: 1px solid #DBEAFE;
    border-radius: var(--radius-lg);
    padding: clamp(1.35rem, 3vw, 2rem) clamp(1.35rem, 3vw, 2.15rem);
    margin-bottom: 16px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
    overflow: hidden;
}

.sm-banner-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 4px 11px;
    border-radius: 999px;
    background: #FFFFFF;
    border: 1px solid var(--primary-border);
    color: var(--primary);
    font-size: 11.5px;
    font-weight: 700;
    margin-bottom: 10px;
}

.sm-banner-kicker {
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--muted);
    margin-bottom: 4px;
}

.sm-banner-title {
    font-size: clamp(24px, 3vw, 32px);
    font-weight: 800;
    letter-spacing: -0.03em;
    color: var(--text);
    line-height: 1.15;
    margin: 0 0 6px;
}

.sm-banner-desc {
    font-size: 14px;
    color: var(--text-secondary);
    margin: 0;
    max-width: 540px;
    line-height: 1.5;
}

.sm-banner-art {
    flex-shrink: 0;
    opacity: 0.9;
}

/* ==========================================
   DASHBOARD CARDS (Mockup 3)
   ========================================== */
.st-key-dashboard_search_card {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-lg) !important;
    padding: 1.15rem 1.25rem 1.2rem !important;
    box-shadow: var(--shadow-xs) !important;
    margin-bottom: 8px !important;
    width: 100% !important;
    max-width: 100% !important;
    box-sizing: border-box !important;
    overflow: hidden !important;
}

.st-key-dashboard_search_card [data-testid="stVerticalBlock"] {
    gap: 0.7rem !important;
}

.st-key-dashboard_search_card [data-testid="stHorizontalBlock"] {
    width: 100% !important;
    max-width: 100% !important;
    align-items: flex-end !important;
}

.st-key-dashboard_search_card [data-testid="stWidgetLabel"] p {
    font-size: 11.5px !important;
    font-weight: 600 !important;
    color: var(--text-secondary) !important;
    margin-bottom: 3px !important;
}

.st-key-dashboard_search_card [data-testid="stSelectbox"] {
    margin-bottom: 0 !important;
}

.st-key-dashboard_search_card .stButton > button,
.st-key-dashboard_search_card .stDownloadButton > button {
    height: 40px !important;
    min-height: 40px !important;
    white-space: nowrap !important;
}

.sm-card-title {
    font-size: 15.5px;
    font-weight: 700;
    color: var(--text);
    margin: 0 0 2px;
}

.sm-card-sub {
    font-size: 12.5px;
    color: var(--muted);
    margin: 0 0 10px;
}

/* 2x2 Workspace Overview KPI Grid */
.sm-kpi-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 12px;
    margin-bottom: 8px;
}

.sm-kpi-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius-md);
    padding: 15px 18px;
    display: flex;
    align-items: center;
    gap: 14px;
    box-shadow: var(--shadow-xs);
    transition: border-color 0.18s var(--ease), transform 0.18s var(--ease);
}

.sm-kpi-card:hover {
    border-color: var(--primary-border);
    transform: translateY(-1px);
}

.sm-kpi-value {
    font-size: 22px;
    font-weight: 800;
    color: var(--text);
    line-height: 1.1;
}

.sm-kpi-label {
    font-size: 12px;
    font-weight: 500;
    color: var(--muted);
    margin-top: 2px;
}

/* Quick Actions Horizontal Cards with Chevron (exact keys only - avoids colliding with home_subject / home_marks!) */
.st-key-home_assistant button,
.st-key-home_library button,
.st-key-home_upload button,
.st-key-home_subjects button {
    min-height: 70px !important;
    padding: 12px 16px !important;
    border-radius: var(--radius-md) !important;
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    box-shadow: var(--shadow-xs) !important;
    justify-content: flex-start !important;
    text-align: left !important;
    position: relative !important;
}

.st-key-home_assistant button > div,
.st-key-home_library button > div,
.st-key-home_upload button > div,
.st-key-home_subjects button > div {
    justify-content: flex-start !important;
    gap: 12px !important;
    width: 100% !important;
}

.st-key-home_assistant button::after,
.st-key-home_library button::after,
.st-key-home_upload button::after,
.st-key-home_subjects button::after {
    content: "›";
    position: absolute;
    right: 16px;
    font-size: 20px;
    color: var(--muted);
    font-weight: 400;
    transition: transform 0.18s var(--ease), color 0.18s var(--ease);
}

.st-key-home_assistant button [data-testid="stIconMaterial"],
.st-key-home_library button [data-testid="stIconMaterial"],
.st-key-home_upload button [data-testid="stIconMaterial"],
.st-key-home_subjects button [data-testid="stIconMaterial"] {
    width: 38px !important;
    height: 38px !important;
    border-radius: 10px !important;
    background: var(--primary-soft) !important;
    color: var(--primary) !important;
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;
    font-size: 19px !important;
    flex-shrink: 0 !important;
}

.st-key-home_upload button [data-testid="stIconMaterial"],
.st-key-home_subjects button [data-testid="stIconMaterial"] {
    background: var(--secondary-soft) !important;
    color: var(--secondary) !important;
}

.st-key-home_assistant button p,
.st-key-home_library button p,
.st-key-home_upload button p,
.st-key-home_subjects button p {
    white-space: normal !important;
    text-align: left !important;
    font-size: 12px !important;
    color: var(--muted) !important;
    line-height: 1.35 !important;
    margin: 0 !important;
    padding-right: 18px !important;
}

.st-key-home_assistant button strong,
.st-key-home_library button strong,
.st-key-home_upload button strong,
.st-key-home_subjects button strong {
    display: block !important;
    font-size: 13.5px !important;
    font-weight: 700 !important;
    color: var(--text) !important;
    margin-bottom: 2px !important;
}

.st-key-home_assistant button:hover,
.st-key-home_library button:hover,
.st-key-home_upload button:hover,
.st-key-home_subjects button:hover {
    border-color: var(--primary-border) !important;
    background: #FBFDFF !important;
    transform: translateY(-2px) !important;
    box-shadow: var(--shadow-sm) !important;
}

.st-key-home_assistant button:hover::after,
.st-key-home_library button:hover::after,
.st-key-home_upload button:hover::after,
.st-key-home_subjects button:hover::after {
    transform: translateX(3px);
    color: var(--primary);
}

/* Dashed Empty State Card (Dashboard & Library) */
.sm-empty-dashed {
    background: #FBFDFE;
    border: 1.5px dashed var(--border-strong);
    border-radius: var(--radius-lg);
    padding: 2rem 1.25rem;
    text-align: center;
    margin-bottom: 8px;
}

.sm-empty-dashed-icon {
    width: 40px;
    height: 40px;
    border-radius: 11px;
    background: var(--primary-soft);
    color: var(--primary);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 10px;
}

.sm-empty-dashed-title {
    font-size: 14px;
    font-weight: 700;
    color: var(--text);
    margin-bottom: 4px;
}

.sm-empty-dashed-desc {
    font-size: 12.5px;
    color: var(--muted);
    margin: 0;
}

/* Subject Folder Cards */
div[class*="st-key-folder_"] button {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-md) !important;
    min-height: 108px !important;
    padding: 14px 12px !important;
    flex-direction: column !important;
    justify-content: center !important;
    align-items: center !important;
    gap: 8px !important;
    box-shadow: var(--shadow-xs) !important;
}

div[class*="st-key-folder_"] button::before {
    content: "";
    width: 42px;
    height: 34px;
    background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 52'%3E%3Cpath fill='%232563EB' d='M4 8a5 5 0 0 1 5-5h15l6 6h25a5 5 0 0 1 5 5v9H4V8z'/%3E%3Crect fill='%2360A5FA' x='4' y='15' width='56' height='33' rx='5'/%3E%3Crect fill='%23DBEAFE' x='12' y='24' width='26' height='4' rx='2'/%3E%3C/svg%3E") center / contain no-repeat;
}

div[class*="st-key-folder_"] button p {
    font-size: 13px !important;
    font-weight: 700 !important;
    color: var(--text) !important;
    white-space: normal !important;
    overflow-wrap: anywhere !important;
    text-align: center !important;
    margin: 0 !important;
}

div[class*="st-key-folder_"] button p + p {
    font-size: 11.5px !important;
    font-weight: 500 !important;
    color: var(--muted) !important;
    margin-top: 2px !important;
}

div[class*="st-key-folder_"] button:hover {
    border-color: var(--primary-border) !important;
    background: var(--primary-soft) !important;
    transform: translateY(-2px) !important;
}

div[class*="st-key-recent_"] button {
    justify-content: flex-start !important;
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-md) !important;
    min-height: 48px !important;
}

div[class*="st-key-recent_"] button > div {
    justify-content: flex-start !important;
    min-width: 0;
}

div[class*="st-key-recent_"] button p {
    white-space: nowrap !important;
    overflow: hidden !important;
    text-overflow: ellipsis !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}

/* ==========================================
   MY LIBRARY SEGMENTED TABS (Mockup 2)
   ========================================== */
.st-key-lib_tabs_bar {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-md) !important;
    padding: 5px !important;
    margin-bottom: 14px !important;
    box-shadow: var(--shadow-xs) !important;
}

div[class*="st-key-tab_"] button {
    min-height: 36px !important;
    border-radius: 9px !important;
    border: none !important;
    background: transparent !important;
    box-shadow: none !important;
    color: var(--text-secondary) !important;
    font-weight: 600 !important;
}

div[class*="st-key-tab_"] button:hover {
    background: var(--surface-muted) !important;
    color: var(--text) !important;
    transform: none !important;
    box-shadow: none !important;
}

div[class*="st-key-tab_"] button[data-testid^="stBaseButton-primary"],
div[class*="st-key-tab_"] button[data-testid^="stBaseButton-primary"]:hover {
    background: var(--primary-soft) !important;
    color: var(--primary) !important;
    border: none !important;
    box-shadow: none !important;
}

div[class*="st-key-tab_"] button[data-testid^="stBaseButton-primary"] p,
div[class*="st-key-tab_"] button[data-testid^="stBaseButton-primary"] [data-testid="stIconMaterial"],
div[class*="st-key-tab_"] button[data-testid^="stBaseButton-primary"]:hover p,
div[class*="st-key-tab_"] button[data-testid^="stBaseButton-primary"]:hover [data-testid="stIconMaterial"] {
    color: var(--primary) !important;
    font-weight: 700 !important;
}

.sm-doc-meta {
    display: flex;
    align-items: center;
    gap: 12px;
    min-width: 0;
}

.sm-doc-icon {
    width: 38px;
    height: 38px;
    border-radius: 10px;
    background: var(--primary-soft);
    border: 1px solid var(--primary-border);
    color: var(--primary);
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    font-weight: 700;
    font-size: 11px;
}

.sm-doc-info { min-width: 0; }
.sm-doc-name { font-size: 14px; font-weight: 600; color: var(--text); overflow-wrap: anywhere; }
.sm-doc-sub { display: flex; align-items: center; flex-wrap: wrap; gap: 8px; font-size: 12px; color: var(--muted); margin-top: 2px; }
.sm-badge { padding: 2px 8px; border-radius: 999px; font-size: 11px; font-weight: 600; background: var(--surface-muted); color: var(--text-secondary); border: 1px solid var(--border); }

.sm-danger-banner {
    background: var(--danger-soft);
    border: 1px solid var(--danger-border);
    border-radius: var(--radius-sm);
    padding: 10px 14px;
    color: #991B1B;
    font-size: 13px;
    margin-bottom: 12px;
}

/* Equal-height Move Document & Delete Document cards */
.st-key-manage_doc_actions_row [data-testid="stHorizontalBlock"] {
    display: flex !important;
    align-items: stretch !important;
}

.st-key-manage_doc_actions_row [data-testid="stColumn"] {
    display: flex !important;
    flex-direction: column !important;
    flex: 1 1 0 !important;
}

.st-key-manage_doc_actions_row [data-testid="stColumn"] > div,
.st-key-manage_doc_actions_row [data-testid="stColumn"] > div > [data-testid="stVerticalBlock"],
.st-key-manage_doc_actions_row [data-testid="stLayoutWrapper"] {
    display: flex !important;
    flex-direction: column !important;
    flex: 1 1 auto !important;
    height: 100% !important;
}

.st-key-move_doc_card,
.st-key-delete_doc_card {
    display: flex !important;
    flex-direction: column !important;
    flex: 1 1 auto !important;
    height: 100% !important;
}

.st-key-move_doc_card > [data-testid="stVerticalBlock"],
.st-key-delete_doc_card > [data-testid="stVerticalBlock"] {
    display: flex !important;
    flex-direction: column !important;
    flex: 1 1 auto !important;
    height: 100% !important;
}

.st-key-move_doc_card .st-key-move_doc_btn_wrap,
.st-key-delete_doc_card .st-key-danger_delete_doc {
    margin-top: auto !important;
    padding-top: 0.4rem !important;
}

/* ==========================================
   STUDY ASSISTANT (Mockup 1 + Continuous Chat Thread)
   Only the conversation scrolls; header + composer stay pinned.
   ========================================== */
[data-testid="stMain"]:has(.st-key-chat_conversation) {
    height: 100vh !important;
    height: 100dvh !important;
    max-height: 100dvh !important;
    overflow: hidden !important;
    display: flex !important;
    flex-direction: column !important;
}

[data-testid="stMain"]:has(.st-key-chat_conversation) > div:not([data-testid="stMainBlockContainer"]):not([data-testid="stBottom"]) {
    display: none !important;
    flex: 0 0 0% !important;
}

[data-testid="stMain"]:has(.st-key-chat_conversation) [data-testid="stMainBlockContainer"],
[data-testid="stMainBlockContainer"]:has(.st-key-chat_conversation) {
    max-width: none !important;
    width: 100% !important;
    flex: 1 1 0% !important;
    min-height: 0 !important;
    display: flex !important;
    flex-direction: column !important;
    padding-top: 3.75rem !important;
    padding-bottom: 0 !important;
    overflow: hidden !important;
}

[data-testid="stMainBlockContainer"]:has(.st-key-chat_conversation) > [data-testid="stVerticalBlock"] {
    flex: 1 1 0% !important;
    min-height: 0 !important;
    display: flex !important;
    flex-direction: column !important;
    overflow: hidden !important;
    gap: 0 !important;
}

[data-testid="stMainBlockContainer"]:has(.st-key-chat_conversation) > [data-testid="stVerticalBlock"] > :has(.st-key-chat_conversation) {
    flex: 1 1 0% !important;
    min-height: 0 !important;
    display: flex !important;
    flex-direction: column !important;
    overflow: hidden !important;
}

.st-key-chat_conversation {
    max-width: 960px !important;
    width: 100% !important;
    flex: 1 1 0% !important;
    min-height: 0 !important;
    margin: 0 auto !important;
    padding: 0.75rem 0.75rem 1.75rem !important;
    overflow-y: auto !important;
    overflow-x: hidden !important;
    overscroll-behavior: contain !important;
    scrollbar-gutter: stable !important;
}

.st-key-chat_conversation > [data-testid="stVerticalBlock"] {
    gap: 0.35rem !important;
}

.sm-chat-empty {
    background: transparent;
    border: none;
    width: 100%;
    padding: clamp(2.25rem, 8vh, 5rem) 1rem 1.25rem;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 10px;
    text-align: center;
    margin-inline: auto;
    margin-bottom: 0.5rem;
}

.sm-chat-empty-logo {
    width: clamp(48px, 6vw, 56px);
    height: auto;
    display: block;
    object-fit: contain;
    margin: 0 auto 6px;
}

.sm-chat-empty-title {
    width: 100%;
    font-size: clamp(24px, 3.2vw, 32px);
    font-weight: 800;
    letter-spacing: -0.03em;
    color: var(--text);
    text-align: center !important;
    margin: 0 auto !important;
    line-height: 1.2;
}

[data-testid="stMarkdownContainer"] .sm-chat-empty-desc,
.sm-chat-empty-desc {
    width: 100%;
    max-width: 480px;
    font-size: 14px;
    color: var(--muted);
    text-align: center !important;
    text-wrap: balance;
    margin-inline: auto !important;
    margin-top: 0 !important;
    margin-bottom: 0 !important;
    line-height: 1.55;
}

div[class*="st-key-prompt_"] button {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    min-height: 38px !important;
    padding: 6px 12px !important;
}

div[class*="st-key-prompt_"] button p {
    font-size: 12.5px !important;
    font-weight: 600 !important;
    color: var(--text-secondary) !important;
    white-space: normal !important;
}

div[class*="st-key-prompt_"] button:hover {
    border-color: var(--primary-border) !important;
    background: var(--primary-soft) !important;
}

div[class*="st-key-prompt_"] button:hover p {
    color: var(--primary) !important;
}

/* USER right-aligned bubble */
.sm-turn-label {
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--muted);
    line-height: 1.2;
}

.sm-turn-user {
    display: flex;
    flex-direction: column;
    align-items: flex-end;
    width: 100%;
    margin: 1.35rem 0 0.85rem;
}

.sm-turn-user .sm-turn-label { margin: 0 6px 5px 0; }

.sm-user-bubble {
    background: var(--primary-soft);
    border: 1px solid rgba(191, 219, 254, 0.9);
    color: var(--text);
    border-radius: 18px 18px 4px 18px;
    padding: 11px 16px;
    max-width: min(76%, 560px);
    width: fit-content;
    font-size: 15px;
    font-weight: 500;
    line-height: 1.55;
    overflow-wrap: anywhere;
}

/* AI left-aligned borderless response */
div[class*="st-key-ai_turn_"],
div[class*="st-key-ai_msg_"] {
    width: 100% !important;
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding: 0 !important;
    margin: 0 0 0.5rem !important;
}

div[class*="st-key-ai_turn_"] [data-testid="stMarkdownContainer"] p,
div[class*="st-key-ai_turn_"] [data-testid="stMarkdownContainer"] li {
    color: var(--text) !important;
    font-size: 15px !important;
    line-height: 1.7 !important;
}

.sm-turn-ai-head {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
    margin: 0.25rem 0 2px;
}

.sm-ai-dot {
    width: 8px;
    height: 8px;
    border-radius: 999px;
    background: var(--secondary);
}

.sm-msg-badge {
    padding: 1px 8px;
    border-radius: 999px;
    font-size: 10.5px;
    font-weight: 600;
    background: var(--primary-soft);
    color: var(--primary);
    border: 1px solid var(--primary-border);
}

.sm-msg-badge.marks {
    background: var(--secondary-soft);
    color: var(--secondary);
    border-color: var(--secondary-border);
}

.sm-sources-label {
    font-size: 11.5px;
    font-weight: 700;
    color: var(--muted);
    margin: 8px 0 2px;
}

div[class*="st-key-ai_turn_"] [data-testid="stExpander"] details {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
}

div[class*="st-key-ai_turn_"] [data-testid="stExpander"] summary {
    padding: 0.2rem 0.45rem !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    color: var(--text-secondary) !important;
    border-radius: 6px !important;
}

div[class*="st-key-ai_turn_"] [data-testid="stExpander"] summary:hover {
    background: var(--surface-muted) !important;
    color: var(--primary) !important;
}

div[class*="st-key-ai_turn_"] [data-testid="stExpander"] [data-testid="stExpanderDetails"] {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    padding: 0.7rem 0.9rem !important;
    margin: 4px 0 6px !important;
}

/* Fixed Bottom Composer */
[data-testid="stBottom"] {
    position: sticky !important;
    bottom: 0 !important;
    left: 0 !important;
    width: 100% !important;
    flex: 0 0 auto !important;
    z-index: 95 !important;
    background: #FFFFFF !important;
    border-top: 1px solid var(--border) !important;
    box-shadow: 0 -4px 12px rgba(15, 23, 42, 0.03) !important;
    padding-top: 0.65rem !important;
}

[data-testid="stBottom"] > div { background: transparent !important; }

[data-testid="stBottomBlockContainer"] {
    max-width: 960px !important;
    width: 100% !important;
    margin: 0 auto !important;
    padding: 0 2rem max(0.85rem, env(safe-area-inset-bottom)) !important;
    background: transparent !important;
}

.st-key-sticky_search_dock {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding: 0 !important;
}

.st-key-sticky_search_dock [data-testid="stVerticalBlock"] { gap: 0.5rem !important; }
.st-key-sticky_search_dock [data-testid="stWidgetLabel"] p {
    font-size: 11.5px !important;
    font-weight: 600 !important;
    color: var(--text-secondary) !important;
    margin-bottom: 2px !important;
}
.st-key-sticky_search_dock [data-testid="stSelectbox"] {
    margin-bottom: 0 !important;
}
.st-key-sticky_search_dock .stDownloadButton > button,
.st-key-sticky_search_dock .stButton > button {
    min-height: 38px !important;
    height: 38px !important;
    font-size: 13px !important;
    background: var(--surface-muted) !important;
    border-color: var(--border) !important;
    color: var(--text-secondary) !important;
}
.st-key-sticky_search_dock .stDownloadButton > button:hover {
    background: var(--primary-soft) !important;
    border-color: var(--primary-border) !important;
    color: var(--primary) !important;
}
.st-key-sticky_search_dock [data-testid="stChatInput"] > div {
    border-radius: 14px !important;
    border: 1px solid var(--border-strong) !important;
    background: var(--surface) !important;
}
.st-key-sticky_search_dock [data-testid="stChatInput"] > div:focus-within {
    border-color: var(--primary) !important;
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12) !important;
}
.st-key-sticky_search_dock [data-testid="stChatInput"] textarea {
    max-height: 180px !important;
    overflow-y: auto !important;
}

/* ==========================================
   FOOTERS
   ========================================== */
.sm-footer-bar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    padding: 18px 0 6px;
    margin-top: 28px;
    border-top: 1px solid var(--border);
    font-size: 12.5px;
    color: var(--muted);
    flex-wrap: wrap;
}

.sm-footer-bar strong { color: var(--text); font-weight: 700; }

.sm-w-footer {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    padding: 18px 0 8px;
    margin-top: 12px;
    border-top: 1px solid var(--border);
    font-size: 12.5px;
    color: var(--muted);
    flex-wrap: wrap;
}

/* ==========================================
   RESPONSIVE BREAKPOINTS
   ========================================== */
@media (max-width: 1024px) {
    [data-testid="stMainBlockContainer"],
    .block-container { padding: 3.75rem 1.35rem 2rem !important; }
    .sm-steps-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    [data-testid="stBottomBlockContainer"] { padding: 0 1.35rem max(0.85rem, env(safe-area-inset-bottom)) !important; }
}

@media (max-width: 768px) {
    [data-testid="stMainBlockContainer"],
    .block-container { padding: 3.75rem 1rem 1.75rem !important; }
    .sm-topbar { padding-right: 4rem; }
    [data-testid="stBottomBlockContainer"] { padding: 0 1rem max(0.75rem, env(safe-area-inset-bottom)) !important; }
    .st-key-welcome_hero_card { padding: 1.5rem 1.25rem !important; }
    .sm-w-left { align-items: center; text-align: center; }
    .st-key-welcome_hero_card .st-key-welcome_to_dashboard { display: flex !important; justify-content: center !important; width: 100% !important; }
    .sm-w-desc { margin: 0 auto; }
    .sm-w-illus svg { max-width: 240px; }
    .sm-w-nav-links { display: none; }
    .sm-cap-strip, .sm-feat-grid, .sm-steps-grid, .sm-kpi-grid { grid-template-columns: 1fr; }
    .sm-cap-item { border-right: none; border-bottom: 1px solid var(--border); justify-content: flex-start; }
    .sm-cap-item:last-child { border-bottom: none; }
    .sm-banner-art { display: none; }
    .sm-user-bubble { max-width: 90%; }
    .stButton > button, .stDownloadButton > button { min-height: 44px !important; }
    .st-key-sticky_search_dock [data-testid="stHorizontalBlock"],
    .st-key-dashboard_search_card [data-testid="stHorizontalBlock"] { flex-wrap: wrap !important; gap: 0.55rem !important; }
    .st-key-sticky_search_dock [data-testid="stColumn"],
    .st-key-dashboard_search_card [data-testid="stColumn"] { min-width: 140px !important; flex: 1 1 46% !important; }
    .st-key-sticky_search_dock [data-testid="stColumn"]:last-child,
    .st-key-dashboard_search_card [data-testid="stColumn"]:last-child { flex: 1 1 100% !important; }
    .st-key-manage_doc_actions_row [data-testid="stHorizontalBlock"] { flex-direction: column !important; }
    .st-key-move_doc_card, .st-key-delete_doc_card { height: auto !important; }
}

.sm-w-how-title {
    margin: 0;
    font-size: 26px;
    font-weight: 800;
    letter-spacing: -0.03em;
    color: var(--text);
    line-height: 1.15;
}

.sm-w-footer-note {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    font-size: 12.5px;
    color: var(--muted);
}

.sm-w-footer-check {
    color: #0D9488;
    display: inline-flex;
}

.sm-empty-kb-title {
    font-size: 14px;
    font-weight: 700;
    color: var(--text);
}

.sm-empty-kb-desc {
    font-size: 12.5px;
    color: var(--muted);
}

/* Theme toggle button (header & Welcome navbar) */
.sm-theme-toggle {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 34px;
    height: 34px;
    padding: 0;
    border-radius: 9px;
    border: 1px solid var(--border);
    background: var(--surface);
    color: var(--text-secondary);
    cursor: pointer;
    flex-shrink: 0;
    pointer-events: auto;
    transition: background 150ms ease, color 150ms ease, border-color 150ms ease;
}

.sm-theme-toggle:hover {
    background: var(--primary-soft);
    border-color: var(--primary-border);
    color: var(--primary);
}

.sm-theme-toggle:focus-visible {
    outline: 2px solid var(--primary);
    outline-offset: 2px;
}

.sm-header-theme-wrap {
    position: absolute !important;
    right: 7.65rem !important;
    top: 0 !important;
    bottom: 0 !important;
    z-index: 4 !important;
    display: inline-flex !important;
    align-items: center !important;
    margin: 0 !important;
    pointer-events: auto !important;
}

@media (max-width: 768px) {
    .sm-header-theme-wrap {
        right: 4.5rem !important;
    }
}

[data-testid="stHeader"] [data-testid="stToolbar"] {
    margin-left: auto !important;
}

@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; }
}
</style>
"""


DARK_THEME_CSS = """
<style>
html.sm-dark {
    color-scheme: dark;
    --bg: #0B1120;
    --surface: #111827;
    --surface-muted: #1E293B;
    --primary: #3B82F6;
    --primary-hover: #60A5FA;
    --primary-soft: rgba(59, 130, 246, 0.16);
    --primary-border: rgba(59, 130, 246, 0.36);
    --secondary: #2DD4BF;
    --secondary-soft: rgba(45, 212, 191, 0.14);
    --secondary-border: rgba(45, 212, 191, 0.32);
    --purple: #A78BFA;
    --purple-soft: rgba(167, 139, 250, 0.16);
    --amber: #FBBF24;
    --amber-soft: rgba(251, 191, 36, 0.14);
    --text: #F1F5F9;
    --text-secondary: #CBD5E1;
    --muted: #94A3B8;
    --border: #1E293B;
    --border-strong: #334155;
    --danger: #F87171;
    --danger-soft: rgba(248, 113, 113, 0.14);
    --danger-border: rgba(248, 113, 113, 0.36);
    --shadow-xs: 0 1px 2px rgba(0, 0, 0, 0.35);
    --shadow-sm: 0 2px 10px rgba(0, 0, 0, 0.35);
    --shadow-md: 0 14px 32px -8px rgba(0, 0, 0, 0.5);
}

/* Global canvas, header, sidebar, bottom composer */
html.sm-dark,
html.sm-dark body,
html.sm-dark .stApp,
html.sm-dark [data-testid="stAppViewContainer"],
html.sm-dark [data-testid="stMain"],
html.sm-dark [data-testid="stMainBlockContainer"],
html.sm-dark .block-container {
    background: var(--bg) !important;
    color: var(--text) !important;
}

html.sm-dark [data-testid="stHeader"] {
    background: var(--surface) !important;
    border-bottom: 1px solid var(--border-strong) !important;
}

html.sm-dark [data-testid="stHeader"] button,
html.sm-dark [data-testid="stHeader"] [data-testid="stToolbar"] button,
html.sm-dark [data-testid="stHeader"] [data-testid="stToolbar"] span {
    color: var(--text) !important;
}

html.sm-dark [data-testid="stSidebar"],
html.sm-dark [data-testid="stSidebarContent"],
html.sm-dark [data-testid="stSidebar"] .st-key-side_overview_sticky {
    background: var(--surface) !important;
    border-color: var(--border-strong) !important;
    color: var(--text) !important;
}

html.sm-dark .sm-brand-name,
html.sm-dark .sm-side-stat-val,
html.sm-dark .sm-breadcrumb strong,
html.sm-dark .sm-w-brand-text {
    color: var(--text) !important;
}

html.sm-dark .sm-brand-sub,
html.sm-dark .sm-side-label,
html.sm-dark .sm-side-stat-lbl,
html.sm-dark .sm-breadcrumb {
    color: var(--muted) !important;
}

html.sm-dark .sm-side-stat {
    background: var(--surface-muted) !important;
    border-color: var(--border-strong) !important;
}

html.sm-dark [data-testid="stSidebar"] div[class*="st-key-nav_"] button,
html.sm-dark [data-testid="stSidebar"] div[class*="st-key-chat_"] button,
html.sm-dark [data-testid="stSidebar"] div[class*="st-key-side_sub_"] button {
    color: var(--text-secondary) !important;
}

html.sm-dark [data-testid="stSidebar"] div[class*="st-key-nav_"] button:hover,
html.sm-dark [data-testid="stSidebar"] div[class*="st-key-chat_"] button:hover,
html.sm-dark [data-testid="stSidebar"] div[class*="st-key-side_sub_"] button:hover {
    background: var(--surface-muted) !important;
    color: var(--text) !important;
}

html.sm-dark [data-testid="stSidebar"] div[class*="st-key-nav_"] button[data-testid^="stBaseButton-primary"] {
    background: var(--primary-soft) !important;
    color: #93C5FD !important;
}

html.sm-dark [data-testid="stSidebar"] div[class*="st-key-nav_"] button[data-testid^="stBaseButton-primary"] p,
html.sm-dark [data-testid="stSidebar"] div[class*="st-key-nav_"] button[data-testid^="stBaseButton-primary"] span,
html.sm-dark [data-testid="stSidebar"] div[class*="st-key-nav_"] button[data-testid^="stBaseButton-primary"] [data-testid="stIconMaterial"] {
    color: #93C5FD !important;
}

html.sm-dark [data-testid="stSidebar"] div[class*="st-key-chat_"] button[data-testid^="stBaseButton-primary"] {
    background: var(--surface-muted) !important;
    color: var(--text) !important;
}

html.sm-dark #sm-rail-flyout {
    background: var(--surface) !important;
    border-color: var(--border-strong) !important;
    color: var(--text) !important;
}

html.sm-dark #sm-rail-tooltip {
    background: #1E293B !important;
    border: 1px solid #334155 !important;
    color: #F8FAFC !important;
}

/* Native text, headings, captions, dividers */
html.sm-dark [data-testid="stMarkdownContainer"] h1,
html.sm-dark [data-testid="stMarkdownContainer"] h2,
html.sm-dark [data-testid="stMarkdownContainer"] h3,
html.sm-dark [data-testid="stMarkdownContainer"] h4,
html.sm-dark [data-testid="stMarkdownContainer"] strong {
    color: var(--text) !important;
}

html.sm-dark [data-testid="stMarkdownContainer"] p,
html.sm-dark [data-testid="stMarkdownContainer"] li {
    color: var(--text-secondary) !important;
}

html.sm-dark [data-testid="stMarkdownContainer"] code {
    background: var(--surface-muted) !important;
    color: #93C5FD !important;
}

html.sm-dark [data-testid="stMarkdownContainer"] pre {
    background: #0F172A !important;
    border: 1px solid var(--border-strong) !important;
}

html.sm-dark [data-testid="stCaptionContainer"],
html.sm-dark [data-testid="stCaptionContainer"] p,
html.sm-dark [data-testid="stWidgetLabel"] p {
    color: var(--muted) !important;
}

html.sm-dark hr {
    border-top-color: var(--border-strong) !important;
}

/* Inputs, Selectboxes, Dropdown Popovers, Chat Input, File Uploader */
html.sm-dark input,
html.sm-dark textarea,
html.sm-dark [data-testid="stTextInput"] input,
html.sm-dark [data-testid="stSelectbox"] > div > div,
html.sm-dark [data-testid="stSelectbox"] button {
    background-color: var(--surface-muted) !important;
    color: var(--text) !important;
    border-color: var(--border-strong) !important;
}

html.sm-dark input::placeholder,
html.sm-dark textarea::placeholder {
    color: #64748B !important;
}

html.sm-dark [data-baseweb="popover"],
html.sm-dark [role="listbox"],
html.sm-dark [data-testid="stPopoverBody"] {
    background: var(--surface) !important;
    border: 1px solid var(--border-strong) !important;
    color: var(--text) !important;
}

html.sm-dark [role="option"] {
    background: transparent !important;
    color: var(--text) !important;
}

html.sm-dark [role="option"]:hover,
html.sm-dark [role="option"][aria-selected="true"] {
    background: var(--surface-muted) !important;
    color: #93C5FD !important;
}

html.sm-dark [data-testid="stFileUploaderDropzone"] {
    background: var(--surface) !important;
    border-color: var(--border-strong) !important;
    color: var(--text-secondary) !important;
}

html.sm-dark [data-testid="stExpander"] details,
html.sm-dark [data-testid="stExpander"] summary {
    background: var(--surface) !important;
    border-color: var(--border-strong) !important;
    color: var(--text) !important;
}

html.sm-dark [data-testid="stCheckbox"] label span {
    color: var(--text-secondary) !important;
}

/* Buttons */
html.sm-dark .stButton > button,
html.sm-dark .stDownloadButton > button,
html.sm-dark [data-testid="stDownloadButton"] button {
    background: var(--surface) !important;
    color: var(--text) !important;
    border-color: var(--border-strong) !important;
}

html.sm-dark .stButton > button:hover,
html.sm-dark .stDownloadButton > button:hover,
html.sm-dark [data-testid="stDownloadButton"] button:hover {
    background: var(--surface-muted) !important;
    border-color: var(--primary-border) !important;
    color: #93C5FD !important;
}

html.sm-dark .stButton > button[data-testid^="stBaseButton-primary"],
html.sm-dark .st-key-new_chat button,
html.sm-dark .st-key-welcome_to_dashboard button {
    background: #2563EB !important;
    color: #FFFFFF !important;
    border-color: transparent !important;
}

html.sm-dark .stButton > button[data-testid^="stBaseButton-primary"] p,
html.sm-dark .stButton > button[data-testid^="stBaseButton-primary"] span,
html.sm-dark .stButton > button[data-testid^="stBaseButton-primary"] [data-testid="stIconMaterial"] {
    color: #FFFFFF !important;
}

html.sm-dark .stButton > button[data-testid^="stBaseButton-primary"]:hover,
html.sm-dark .st-key-new_chat button:hover,
html.sm-dark .st-key-welcome_to_dashboard button:hover {
    background: #1D4ED8 !important;
    color: #FFFFFF !important;
}

html.sm-dark div[class*="st-key-tab_"] button[data-testid^="stBaseButton-primary"],
html.sm-dark div[class*="st-key-tab_"] button[data-testid^="stBaseButton-primary"]:hover {
    background: var(--primary-soft) !important;
    border: 1px solid var(--primary-border) !important;
}

html.sm-dark div[class*="st-key-tab_"] button[data-testid^="stBaseButton-primary"] p,
html.sm-dark div[class*="st-key-tab_"] button[data-testid^="stBaseButton-primary"] span,
html.sm-dark div[class*="st-key-tab_"] button[data-testid^="stBaseButton-primary"] [data-testid="stIconMaterial"] {
    color: #93C5FD !important;
}

html.sm-dark .stButton > button:disabled,
html.sm-dark .stDownloadButton > button:disabled,
html.sm-dark [data-testid="stDownloadButton"] button:disabled,
html.sm-dark .st-key-sticky_search_dock button:disabled {
    background: var(--surface-muted) !important;
    color: #64748B !important;
    border-color: var(--border) !important;
    opacity: 0.72 !important;
}

html.sm-dark .stButton > button:disabled p,
html.sm-dark .stButton > button:disabled span,
html.sm-dark .stButton > button:disabled [data-testid="stIconMaterial"] {
    color: #64748B !important;
}

/* KPI & Feature Icon Boxes */
html.sm-dark .sm-icon-box {
    background: rgba(59, 130, 246, 0.16) !important;
    color: #60A5FA !important;
}
html.sm-dark .sm-icon-box.teal {
    background: rgba(45, 212, 191, 0.14) !important;
    color: #2DD4BF !important;
}
html.sm-dark .sm-icon-box.purple {
    background: rgba(167, 139, 250, 0.16) !important;
    color: #A78BFA !important;
}
html.sm-dark .sm-icon-box.amber {
    background: rgba(251, 191, 36, 0.14) !important;
    color: #FBBF24 !important;
}

/* Dashboard, Library & Study Assistant Surfaces */
html.sm-dark .sm-banner {
    background: linear-gradient(135deg, #0F172A 0%, #172554 100%) !important;
    border-color: rgba(59, 130, 246, 0.28) !important;
}

html.sm-dark .sm-banner-pill {
    background: rgba(15, 23, 42, 0.85) !important;
    border-color: rgba(59, 130, 246, 0.35) !important;
    color: #93C5FD !important;
}

html.sm-dark .sm-banner-title,
html.sm-dark .sm-kpi-value,
html.sm-dark .sm-section-title,
html.sm-dark .sm-chat-empty-title,
html.sm-dark .sm-footer-bar strong {
    color: var(--text) !important;
}

html.sm-dark .sm-banner-desc,
html.sm-dark .sm-kpi-label,
html.sm-dark .sm-section-sub,
html.sm-dark .sm-chat-empty-desc,
html.sm-dark .sm-footer-bar {
    color: var(--muted) !important;
}

html.sm-dark .st-key-dashboard_search_card,
html.sm-dark .sm-kpi-card,
html.sm-dark .st-key-move_doc_card,
html.sm-dark .st-key-delete_doc_card,
html.sm-dark .st-key-library_tabs,
html.sm-dark [data-testid="stVerticalBlockBorderWrapper"] {
    background: var(--surface) !important;
    border-color: var(--border-strong) !important;
}

html.sm-dark .sm-user-bubble {
    background: var(--primary-soft) !important;
    border-color: var(--primary-border) !important;
    color: var(--text) !important;
}

html.sm-dark [data-testid="stBottom"] {
    background: var(--surface) !important;
    border-top: 1px solid var(--border-strong) !important;
    box-shadow: 0 -4px 16px rgba(0, 0, 0, 0.35) !important;
}

html.sm-dark .st-key-sticky_search_dock .stDownloadButton > button,
html.sm-dark .st-key-sticky_search_dock .stButton > button,
html.sm-dark .st-key-sticky_search_dock [data-testid="stDownloadButton"] button {
    background: var(--surface-muted) !important;
    border-color: var(--border-strong) !important;
    color: var(--text) !important;
}

html.sm-dark .st-key-sticky_search_dock .stDownloadButton > button p,
html.sm-dark .st-key-sticky_search_dock .stDownloadButton > button span,
html.sm-dark .st-key-sticky_search_dock .stDownloadButton > button [data-testid="stIconMaterial"] {
    color: var(--text) !important;
}

html.sm-dark .st-key-sticky_search_dock [data-testid="stChatInput"] > div {
    background: var(--surface-muted) !important;
    border-color: var(--border-strong) !important;
}

html.sm-dark .st-key-sticky_search_dock [data-testid="stChatInput"] textarea {
    color: var(--text) !important;
}

html.sm-dark .sm-footer-bar {
    border-top-color: var(--border-strong) !important;
}

/* Welcome Page Dark Mode */
html.sm-dark .st-key-welcome_hero_card {
    background:
        radial-gradient(circle at 74% 52%, rgba(59, 130, 246, 0.16), transparent 44%),
        linear-gradient(135deg, #0F172A 0%, #172554 100%) !important;
    border-color: rgba(59, 130, 246, 0.30) !important;
}

html.sm-dark .sm-w-badge {
    background: rgba(15, 23, 42, 0.85) !important;
    border-color: rgba(59, 130, 246, 0.35) !important;
    color: #93C5FD !important;
}

html.sm-dark .sm-w-title,
html.sm-dark .sm-w-sec-title,
html.sm-dark .sm-w-how-title,
html.sm-dark .sm-feat-title,
html.sm-dark .sm-step-title {
    color: var(--text) !important;
}

html.sm-dark .sm-w-title .accent {
    color: #60A5FA !important;
    -webkit-text-fill-color: #60A5FA !important;
}

html.sm-dark .sm-w-desc,
html.sm-dark .sm-w-sec-sub,
html.sm-dark .sm-feat-desc,
html.sm-dark .sm-step-desc,
html.sm-dark .sm-w-nav-links a {
    color: var(--text-secondary) !important;
}

html.sm-dark .sm-w-nav-links a:hover {
    color: #60A5FA !important;
}

html.sm-dark .sm-cap-strip,
html.sm-dark .sm-feat-card,
html.sm-dark .sm-how-wrap {
    background: var(--surface) !important;
    border-color: var(--border-strong) !important;
}

html.sm-dark .sm-cap-item {
    color: var(--text-secondary) !important;
    border-color: var(--border-strong) !important;
}

html.sm-dark .sm-cap-item:hover {
    background: var(--surface) !important;
    color: var(--text) !important;
}

html.sm-dark .sm-cap-item svg {
    color: #60A5FA !important;
}

html.sm-dark .sm-step-card {
    background: var(--surface-muted) !important;
    border-color: var(--border-strong) !important;
}

html.sm-dark .sm-step-num {
    background: rgba(59, 130, 246, 0.16) !important;
    color: #93C5FD !important;
}

html.sm-dark .sm-w-footer {
    border-top-color: var(--border-strong) !important;
    color: var(--muted) !important;
}
</style>
"""


HIDE_SIDEBAR_CSS = """
<style>
html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
    background: #F7F8FA !important;
}
[data-testid="stSidebar"],
[data-testid="stSidebarCollapseButton"],
[data-testid="stExpandSidebarButton"],
[data-testid="collapsedControl"] {
    display: none !important;
}
header[data-testid="stHeader"] {
    height: 0 !important;
    min-height: 0 !important;
    background: transparent !important;
    border: none !important;
    overflow: hidden !important;
}
#sm-header-breadcrumb {
    display: none !important;
}
[data-testid="stMainBlockContainer"],
.block-container {
    width: 92% !important;
    max-width: 1400px !important;
    margin: 0 auto !important;
    padding: 0 0 28px !important;
    background: #F7F8FA !important;
}
[data-testid="stMainBlockContainer"] > [data-testid="stVerticalBlock"] {
    gap: 0 !important;
}
[data-testid="stMainBlockContainer"] > [data-testid="stVerticalBlock"] > [data-testid="stElementContainer"]:has(style) {
    display: none !important;
    height: 0 !important;
    margin: 0 !important;
    padding: 0 !important;
}
[data-testid="stMainBlockContainer"] > [data-testid="stVerticalBlock"] > [data-testid="stElementContainer"]:has(iframe[height="0"]) {
    position: absolute !important;
    width: 0 !important;
    height: 0 !important;
    overflow: hidden !important;
    pointer-events: none !important;
    margin: 0 !important;
    padding: 0 !important;
}
@media (max-width: 1024px) {
    .st-key-welcome_hero_card {
        padding: 36px 32px !important;
        min-height: auto !important;
    }
    .sm-w-illus svg { max-width: 380px; }
}
@media (max-width: 768px) {
    [data-testid="stMainBlockContainer"],
    .block-container { width: 100% !important; padding: 0 18px 24px !important; }
    .st-key-welcome_header_bar { width: 100% !important; margin: 0 !important; padding: 10px 0 !important; height: auto !important; min-height: 52px !important; }
    .st-key-welcome_hero_card { padding: 28px 22px !important; min-height: auto !important; }
    .st-key-welcome_hero_card [data-testid="stHorizontalBlock"] { flex-direction: column !important; gap: 1.5rem !important; }
    .st-key-welcome_hero_card [data-testid="stColumn"] { width: 100% !important; min-width: 100% !important; max-width: 100% !important; flex: 0 0 auto !important; }
    .sm-w-badge { white-space: nowrap !important; max-width: 100% !important; font-size: 11px !important; }
    .sm-w-title { font-size: clamp(32px, 9vw, 44px) !important; }
    .sm-w-illus svg { max-width: 280px; }
}
</style>
"""


def render_theme_controller() -> None:
    """Persist Light/Dark mode in localStorage and wire header + Welcome toggles."""
    components.html(
        """
        <script>
        (function() {
            const win = window.parent;
            const doc = win.document;
            const KEY = 'sm_theme';
            const MOON_SVG = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>';
            const SUN_SVG = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="5"/><line x1="12" y1="1" x2="12" y2="3"/><line x1="12" y1="21" x2="12" y2="23"/><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"/><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"/><line x1="1" y1="12" x2="3" y2="12"/><line x1="21" y1="12" x2="23" y2="12"/><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"/><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"/></svg>';

            const isDark = () => {
                try { return win.localStorage.getItem(KEY) === 'dark'; } catch (e) { return false; }
            };

            const syncButtons = (dark) => {
                ['sm-theme-toggle', 'sm-welcome-theme-toggle'].forEach(id => {
                    const btn = doc.getElementById(id);
                    if (!btn) return;
                    btn.innerHTML = dark ? SUN_SVG : MOON_SVG;
                    btn.setAttribute('aria-pressed', String(dark));
                    const label = dark ? 'Switch to light mode' : 'Switch to dark mode';
                    btn.setAttribute('aria-label', label);
                    btn.title = label;
                });
            };

            const applyTheme = (dark, persist = true) => {
                doc.documentElement.classList.toggle('sm-dark', dark);
                if (persist) {
                    try { win.localStorage.setItem(KEY, dark ? 'dark' : 'light'); } catch (e) {}
                }
                syncButtons(dark);
            };

            const bindBtn = (btn) => {
                if (!win.__smToggleTheme) {
                    win.__smToggleTheme = new win.Function(
                        "var doc = window.document, KEY = 'sm_theme';" +
                        "var MOON = " + JSON.stringify(MOON_SVG) + ";" +
                        "var SUN = " + JSON.stringify(SUN_SVG) + ";" +
                        "var next = !doc.documentElement.classList.contains('sm-dark');" +
                        "doc.documentElement.classList.toggle('sm-dark', next);" +
                        "try { window.localStorage.setItem(KEY, next ? 'dark' : 'light'); } catch (e) {}" +
                        "['sm-theme-toggle', 'sm-welcome-theme-toggle'].forEach(function(id) {" +
                        "  var b = doc.getElementById(id); if (!b) return;" +
                        "  b.innerHTML = next ? SUN : MOON;" +
                        "  b.setAttribute('aria-pressed', String(next));" +
                        "  var lbl = next ? 'Switch to light mode' : 'Switch to dark mode';" +
                        "  b.setAttribute('aria-label', lbl); b.title = lbl;" +
                        "});"
                    );
                }
                if (btn) {
                    btn.onclick = new win.Function(
                        'e',
                        "if (e) { e.preventDefault(); e.stopPropagation(); } window.__smToggleTheme();"
                    );
                }
            };

            const mountHeaderToggle = () => {
                const header = doc.querySelector('header[data-testid="stHeader"]');
                if (!header) return;
                // Only mount in app header when Welcome navbar toggle is absent
                if (doc.getElementById('sm-welcome-theme-toggle')) return;
                let wrap = doc.getElementById('sm-header-theme-wrap');
                if (!wrap) {
                    wrap = doc.createElement('div');
                    wrap.id = 'sm-header-theme-wrap';
                    wrap.className = 'sm-header-theme-wrap';
                    const btn = doc.createElement('button');
                    btn.type = 'button';
                    btn.id = 'sm-theme-toggle';
                    btn.className = 'sm-theme-toggle';
                    wrap.appendChild(btn);
                    const toolbar = header.querySelector('[data-testid="stToolbar"]');
                    if (toolbar) {
                        header.insertBefore(wrap, toolbar);
                    } else {
                        header.appendChild(wrap);
                    }
                }
                bindBtn(doc.getElementById('sm-theme-toggle'));
            };

            const init = () => {
                const welcomeBtn = doc.getElementById('sm-welcome-theme-toggle');
                if (welcomeBtn) {
                    const stale = doc.getElementById('sm-header-theme-wrap');
                    if (stale) stale.remove();
                    bindBtn(welcomeBtn);
                } else {
                    mountHeaderToggle();
                }
                applyTheme(isDark(), false);
            };

            init();
            setTimeout(init, 120);
            setTimeout(init, 350);
        })();
        </script>
        """,
        height=0,
    )


def inject_styles(hide_sidebar: bool = False) -> None:
    """Inject global theme CSS (and optionally hide sidebar on Welcome page)."""
    st.markdown(GLOBAL_CSS, unsafe_allow_html=True)
    st.markdown(DARK_THEME_CSS, unsafe_allow_html=True)
    if hide_sidebar:
        st.markdown(HIDE_SIDEBAR_CSS, unsafe_allow_html=True)
    render_theme_controller()


def render_brand_card(logo_b64: str) -> None:
    """Render clean borderless sidebar brand header."""
    if logo_b64:
        logo_html = f'<img src="data:image/png;base64,{logo_b64}" class="sm-brand-logo" alt="StudyMate AI logo">'
    else:
        logo_html = '<div class="sm-brand-logo" style="background:#2563EB;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:800;">S</div>'

    panel_svg = (
        '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<rect x="3" y="3" width="18" height="18" rx="3"/>'
        '<line x1="9" y1="3" x2="9" y2="21"/>'
        '</svg>'
    )
    st.markdown(
        f'<div class="sm-brand-row">'
        f'<span class="sm-brand-logo-wrap">{logo_html}</span>'
        f'<div class="sm-brand-text-wrap" style="min-width:0;flex:1 1 auto;">'
        f'<div class="sm-brand-name">StudyMate <span>AI</span></div>'
        f'<div class="sm-brand-sub">Smart study workspace</div>'
        f'</div>'
        f'<button type="button" id="sm-sidebar-toggle" class="sm-panel-toggle" '
        f'aria-label="Collapse sidebar" aria-expanded="true">'
        f'<span class="sm-panel-toggle-logo">{logo_html}</span>'
        f'<span class="sm-panel-toggle-icon">{panel_svg}</span>'
        f'</button>'
        f'</div>',
        unsafe_allow_html=True,
    )


def render_topbar(current_page: str, sub_page: str | None = None) -> None:
    """Mount breadcrumb trail and theme toggle directly inside Streamlit's sticky header bar."""
    parts = ['<span>StudyMate AI</span>']
    if sub_page:
        parts.append(f'<span class="sm-bc-sep">›</span><span>{html.escape(current_page)}</span>')
        parts.append(f'<span class="sm-bc-sep">›</span><strong>{html.escape(sub_page)}</strong>')
    else:
        parts.append(f'<span class="sm-bc-sep">›</span><strong>{html.escape(current_page)}</strong>')

    bc_inner = f'<nav class="sm-breadcrumb" aria-label="Breadcrumb">{"".join(parts)}</nav>'
    bc_json = json.dumps(bc_inner)

    components.html(
        f"""
        <script>
        (function() {{
            const win = window.parent;
            const doc = win.document;
            const htmlContent = {bc_json};
            const KEY = 'sm_theme';
            const MOON_SVG = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>';
            const SUN_SVG = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="5"/><line x1="12" y1="1" x2="12" y2="3"/><line x1="12" y1="21" x2="12" y2="23"/><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"/><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"/><line x1="1" y1="12" x2="3" y2="12"/><line x1="21" y1="12" x2="23" y2="12"/><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"/><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"/></svg>';

            const syncToggle = (btn, dark) => {{
                if (!btn) return;
                btn.innerHTML = dark ? SUN_SVG : MOON_SVG;
                btn.setAttribute('aria-pressed', String(dark));
                const label = dark ? 'Switch to light mode' : 'Switch to dark mode';
                btn.setAttribute('aria-label', label);
                btn.title = label;
            }};

            const ensureGlobalToggle = () => {{
                if (!win.__smToggleTheme) {{
                    win.__smToggleTheme = new win.Function(
                        "var doc = window.document, KEY = 'sm_theme';" +
                        "var MOON = " + JSON.stringify(MOON_SVG) + ";" +
                        "var SUN = " + JSON.stringify(SUN_SVG) + ";" +
                        "var next = !doc.documentElement.classList.contains('sm-dark');" +
                        "doc.documentElement.classList.toggle('sm-dark', next);" +
                        "try {{ window.localStorage.setItem(KEY, next ? 'dark' : 'light'); }} catch (e) {{}}" +
                        "['sm-theme-toggle', 'sm-welcome-theme-toggle'].forEach(function(id) {{" +
                        "  var b = doc.getElementById(id); if (!b) return;" +
                        "  b.innerHTML = next ? SUN : MOON;" +
                        "  b.setAttribute('aria-pressed', String(next));" +
                        "  var lbl = next ? 'Switch to light mode' : 'Switch to dark mode';" +
                        "  b.setAttribute('aria-label', lbl); b.title = lbl;" +
                        "}});"
                    );
                }}
            }};

            const mount = () => {{
                ensureGlobalToggle();
                const header = doc.querySelector('header[data-testid="stHeader"]');
                if (!header) return false;
                let el = doc.getElementById('sm-header-breadcrumb');
                if (!el) {{
                    el = doc.createElement('div');
                    el.id = 'sm-header-breadcrumb';
                    el.className = 'sm-header-breadcrumb';
                    header.insertBefore(el, header.firstChild);
                }} else if (el.parentElement !== header) {{
                    header.insertBefore(el, header.firstChild);
                }}
                if (el.innerHTML !== htmlContent) {{
                    el.innerHTML = htmlContent;
                }}

                let wrap = doc.getElementById('sm-header-theme-wrap');
                if (!wrap) {{
                    wrap = doc.createElement('div');
                    wrap.id = 'sm-header-theme-wrap';
                    wrap.className = 'sm-header-theme-wrap';
                    const btn = doc.createElement('button');
                    btn.type = 'button';
                    btn.id = 'sm-theme-toggle';
                    btn.className = 'sm-theme-toggle';
                    wrap.appendChild(btn);
                    const toolbar = header.querySelector('[data-testid="stToolbar"]');
                    if (toolbar) {{
                        header.insertBefore(wrap, toolbar);
                    }} else {{
                        header.appendChild(wrap);
                    }}
                }}
                const tbtn = doc.getElementById('sm-theme-toggle');
                if (tbtn) {{
                    tbtn.onclick = function(e) {{
                        if (e) {{ e.preventDefault(); e.stopPropagation(); }}
                        win.__smToggleTheme();
                    }};
                }}
                let dark = false;
                try {{ dark = win.localStorage.getItem(KEY) === 'dark'; }} catch (e) {{}}
                doc.documentElement.classList.toggle('sm-dark', dark);
                syncToggle(tbtn, dark);
                return true;
            }};
            if (!mount()) {{
                setTimeout(mount, 80);
                setTimeout(mount, 250);
            }}
        }})();
        </script>
        """,
        height=0,
    )


def render_banner(title: str, description: str, kicker: str = "", pill: bool = False, show_art: bool = False) -> None:
    """Render soft-blue gradient page hero banner matching Dashboard & Library mockups."""
    badge_html = ""
    if kicker and pill:
        badge_html = f'<div class="sm-banner-pill">{SVG_ICONS["spark"]} {html.escape(kicker)}</div>'
    elif kicker:
        badge_html = f'<div class="sm-banner-kicker">{html.escape(kicker)}</div>'

    art_html = ""
    if show_art:
        art_html = (
            '<div class="sm-banner-art">'
            '<svg width="160" height="100" viewBox="0 0 160 100" fill="none" xmlns="http://www.w3.org/2000/svg">'
            '<circle cx="135" cy="50" r="64" stroke="#BFDBFE" stroke-width="1.2" opacity="0.6"/>'
            '<circle cx="135" cy="50" r="42" stroke="#93C5FD" stroke-width="1.2" opacity="0.55"/>'
            '<path d="M110 34L113.5 43.5L123 47L113.5 50.5L110 60L106.5 50.5L97 47L106.5 43.5L110 34Z" fill="#60A5FA"/>'
            '</svg>'
            '</div>'
        )

    st.markdown(
        f'<div class="sm-banner sm-anim-up">'
        f'<div>{badge_html}<h1 class="sm-banner-title">{html.escape(title)}</h1><p class="sm-banner-desc">{html.escape(description)}</p></div>'
        f'{art_html}'
        f'</div>',
        unsafe_allow_html=True,
    )


def render_section_heading(title: str, subtitle: str = "") -> None:
    """Render clean section title with optional right-aligned meta text."""
    sub_html = f'<span class="sm-section-sub">{html.escape(subtitle)}</span>' if subtitle else ""
    st.markdown(
        f'<div class="sm-section-head">'
        f'<div class="sm-section-title">{html.escape(title)}</div>'
        f'{sub_html}'
        f'</div>',
        unsafe_allow_html=True,
    )


def render_kpi_grid(items: list[dict]) -> None:
    """Render 2x2 horizontal KPI cards with left tinted icon box."""
    cards = []
    for item in items:
        tone = item.get("tone", "")
        cards.append(
            f'<div class="sm-kpi-card">'
            f'<div class="sm-icon-box {tone}">{item["icon"]}</div>'
            f'<div>'
            f'<div class="sm-kpi-value">{html.escape(str(item["value"]))}</div>'
            f'<div class="sm-kpi-label">{html.escape(item["label"])}</div>'
            f'</div>'
            f'</div>'
        )
    st.markdown(f'<div class="sm-kpi-grid sm-anim-up-d1">{"".join(cards)}</div>', unsafe_allow_html=True)


def render_empty_dashed(icon_svg: str, title: str, description: str) -> None:
    """Render minimal dashed empty-state box matching mockups."""
    st.markdown(
        f'<div class="sm-empty-dashed">'
        f'<div class="sm-empty-dashed-icon">{icon_svg}</div>'
        f'<div class="sm-empty-dashed-title">{html.escape(title)}</div>'
        f'<p class="sm-empty-dashed-desc">{html.escape(description)}</p>'
        f'</div>',
        unsafe_allow_html=True,
    )


def render_side_stats(subject_count: int, doc_count: int) -> None:
    """Render compact sidebar overview stat cards."""
    st.markdown(
        f'<div class="sm-side-stats">'
        f'<div class="sm-side-stat"><div class="sm-side-stat-val">{subject_count}</div><div class="sm-side-stat-lbl">Subjects</div></div>'
        f'<div class="sm-side-stat"><div class="sm-side-stat-val">{doc_count}</div><div class="sm-side-stat-lbl">PDF Docs</div></div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def render_sidebar_controller(chats_meta: list[dict], subjects_meta: list[dict]) -> None:
    """Attach ChatGPT-style collapsible rail controller, keyboard shortcut, tooltips, flyouts & localStorage persistence."""
    payload = json.dumps({"chats": chats_meta, "subjects": subjects_meta}, ensure_ascii=False)
    components.html(
        f"""
        <script>
        (function() {{
            const doc = window.parent.document;
            const win = window.parent;
            const DATA = {payload};
            const KEY = 'sm_sidebar_collapsed';
            const DESKTOP_BP = 769;

            const isDesktop = () => win.innerWidth >= DESKTOP_BP;

            const getToggleBtn = () => doc.getElementById('sm-sidebar-toggle');

            // Ensure single floating tooltip element on body
            let tooltip = doc.getElementById('sm-rail-tooltip');
            if (!tooltip) {{
                tooltip = doc.createElement('div');
                tooltip.id = 'sm-rail-tooltip';
                tooltip.setAttribute('role', 'tooltip');
                doc.body.appendChild(tooltip);
            }}

            // Ensure single scrollable flyout element on body
            let flyout = doc.getElementById('sm-rail-flyout');
            if (!flyout) {{
                flyout = doc.createElement('div');
                flyout.id = 'sm-rail-flyout';
                flyout.setAttribute('role', 'menu');
                doc.body.appendChild(flyout);
            }}

            let activeTrigger = null;
            let hideTimer = null;

            const hideTooltip = () => tooltip.classList.remove('visible');

            const showTooltip = (el, text) => {{
                if (!isDesktop() || !doc.documentElement.classList.contains('sm-sidebar-collapsed') || !text) return;
                const r = el.getBoundingClientRect();
                tooltip.textContent = text;
                tooltip.style.left = (r.right + 10) + 'px';
                tooltip.style.top = (r.top + r.height / 2 - 12) + 'px';
                tooltip.classList.add('visible');
            }};

            const closeFlyout = () => {{
                flyout.classList.remove('open');
                if (activeTrigger) {{
                    activeTrigger.setAttribute('aria-expanded', 'false');
                    activeTrigger = null;
                }}
            }};

            const openFlyout = (trigger, kind) => {{
                if (!isDesktop() || !doc.documentElement.classList.contains('sm-sidebar-collapsed')) return;
                clearTimeout(hideTimer);
                hideTooltip();
                const items = kind === 'chats' ? DATA.chats : DATA.subjects;
                const title = kind === 'chats' ? 'Chat History' : 'Your Subjects';

                flyout.innerHTML = '';
                const head = doc.createElement('div');
                head.className = 'sm-flyout-head';
                head.textContent = title;
                flyout.appendChild(head);

                const list = doc.createElement('div');
                list.className = 'sm-flyout-list';

                if (!items || items.length === 0) {{
                    const empty = doc.createElement('div');
                    empty.className = 'sm-flyout-empty';
                    empty.textContent = kind === 'chats' ? 'No saved conversations yet.' : 'No subjects yet.';
                    list.appendChild(empty);
                }} else {{
                    items.forEach(item => {{
                        const btn = doc.createElement('button');
                        btn.type = 'button';
                        btn.className = 'sm-flyout-item' + (item.active ? ' active' : '');
                        btn.textContent = item.label;
                        btn.setAttribute('role', 'menuitem');
                        btn.addEventListener('click', () => {{
                            closeFlyout();
                            const target = doc.querySelector(item.selector);
                            if (target) target.click();
                        }});
                        list.appendChild(btn);
                    }});
                }}

                flyout.appendChild(list);
                const r = trigger.getBoundingClientRect();
                flyout.style.left = (r.right + 10) + 'px';
                const maxTop = win.innerHeight - Math.min(460, win.innerHeight * 0.68) - 16;
                flyout.style.top = Math.max(12, Math.min(r.top, maxTop)) + 'px';
                flyout.classList.add('open');

                if (activeTrigger && activeTrigger !== trigger) {{
                    activeTrigger.setAttribute('aria-expanded', 'false');
                }}
                trigger.setAttribute('aria-expanded', 'true');
                activeTrigger = trigger;
            }};

            const syncToggleAria = (collapsed) => {{
                const btn = getToggleBtn();
                if (btn) {{
                    btn.setAttribute('aria-expanded', String(!collapsed));
                    btn.setAttribute('aria-label', collapsed ? 'Expand sidebar' : 'Collapse sidebar');
                    btn.title = collapsed ? 'Expand sidebar (Ctrl+Shift+S)' : 'Collapse sidebar (Ctrl+Shift+S)';
                }}
            }};

            const setCollapsed = (collapsed, persist = true) => {{
                if (!isDesktop()) {{
                    doc.documentElement.classList.remove('sm-sidebar-collapsed');
                    closeFlyout();
                    hideTooltip();
                    return;
                }}
                doc.documentElement.classList.toggle('sm-sidebar-collapsed', collapsed);
                if (persist) {{
                    try {{ win.localStorage.setItem(KEY, collapsed ? '1' : '0'); }} catch (e) {{}}
                }}
                closeFlyout();
                hideTooltip();
                syncToggleAria(collapsed);
            }};

            // Restore persisted state immediately
            let saved = false;
            try {{ saved = win.localStorage.getItem(KEY) === '1'; }} catch (e) {{}}
            setCollapsed(saved, false);

            // Bind tooltip & ARIA labels to main nav + New Chat buttons
            const btnLabels = [
                ['.st-key-nav_dashboard button', 'Dashboard'],
                ['.st-key-nav_assistant button', 'Study Assistant'],
                ['.st-key-nav_library button', 'My Library'],
                ['.st-key-nav_welcome button', 'Welcome Page'],
                ['.st-key-new_chat button', 'New Chat'],
            ];

            btnLabels.forEach(([sel, label]) => {{
                const btn = doc.querySelector(sel);
                if (!btn || btn.dataset.smBound) return;
                btn.dataset.smBound = '1';
                btn.setAttribute('aria-label', label);
                btn.addEventListener('mouseenter', () => showTooltip(btn, label));
                btn.addEventListener('mouseleave', hideTooltip);
                btn.addEventListener('focus', () => showTooltip(btn, label));
                btn.addEventListener('blur', hideTooltip);
            }});

            // Bind list flyout trigger icons (Chat History & Your Subjects)
            doc.querySelectorAll('.sm-rail-trigger').forEach(trigger => {{
                if (trigger.dataset.smBound) return;
                trigger.dataset.smBound = '1';
                const kind = trigger.getAttribute('data-sm-flyout');
                trigger.addEventListener('mouseenter', () => openFlyout(trigger, kind));
                trigger.addEventListener('mouseleave', () => {{
                    hideTimer = setTimeout(() => {{
                        if (!flyout.matches(':hover')) closeFlyout();
                    }}, 180);
                }});
                trigger.addEventListener('click', (e) => {{
                    e.stopPropagation();
                    if (activeTrigger === trigger && flyout.classList.contains('open')) {{
                        closeFlyout();
                    }} else {{
                        openFlyout(trigger, kind);
                    }}
                }});
                trigger.addEventListener('focus', () => openFlyout(trigger, kind));
            }});

            // Keep flyout open while hovering inside it
            if (!flyout.dataset.smBound) {{
                flyout.dataset.smBound = '1';
                flyout.addEventListener('mouseenter', () => clearTimeout(hideTimer));
                flyout.addEventListener('mouseleave', () => {{
                    hideTimer = setTimeout(closeFlyout, 160);
                }});
            }}

            // Bind top-right panel icon toggle button
            const toggleBtn = getToggleBtn();
            if (toggleBtn && !toggleBtn.dataset.smBound) {{
                toggleBtn.dataset.smBound = '1';
                toggleBtn.addEventListener('click', (e) => {{
                    if (!isDesktop()) return;
                    e.preventDefault();
                    e.stopPropagation();
                    const next = !doc.documentElement.classList.contains('sm-sidebar-collapsed');
                    setCollapsed(next);
                }});
                toggleBtn.addEventListener('mouseenter', () => {{
                    const collapsed = doc.documentElement.classList.contains('sm-sidebar-collapsed');
                    showTooltip(toggleBtn, collapsed ? 'Expand sidebar' : 'Collapse sidebar');
                }});
                toggleBtn.addEventListener('mouseleave', hideTooltip);
                toggleBtn.addEventListener('focus', () => {{
                    const collapsed = doc.documentElement.classList.contains('sm-sidebar-collapsed');
                    showTooltip(toggleBtn, collapsed ? 'Expand sidebar' : 'Collapse sidebar');
                }});
                toggleBtn.addEventListener('blur', hideTooltip);
            }}

            // Deduplicated global listeners: Ctrl/Cmd+Shift+S, Escape, Outside click, Resize
            if (win.__smSidebarGlobalInit !== true) {{
                win.__smSidebarGlobalInit = true;

                doc.addEventListener('keydown', (e) => {{
                    if ((e.ctrlKey || e.metaKey) && e.shiftKey && e.key.toLowerCase() === 's') {{
                        if (!isDesktop()) return;
                        e.preventDefault();
                        const next = !doc.documentElement.classList.contains('sm-sidebar-collapsed');
                        try {{ win.localStorage.setItem(KEY, next ? '1' : '0'); }} catch (err) {{}}
                        doc.documentElement.classList.toggle('sm-sidebar-collapsed', next);
                        const f = doc.getElementById('sm-rail-flyout');
                        if (f) f.classList.remove('open');
                        const t = doc.getElementById('sm-rail-tooltip');
                        if (t) t.classList.remove('visible');
                        const b = doc.getElementById('sm-sidebar-toggle');
                        if (b) {{
                            b.setAttribute('aria-expanded', String(!next));
                            b.setAttribute('aria-label', next ? 'Expand sidebar' : 'Collapse sidebar');
                            b.title = next ? 'Expand sidebar (Ctrl+Shift+S)' : 'Collapse sidebar (Ctrl+Shift+S)';
                        }}
                    }} else if (e.key === 'Escape') {{
                        const f = doc.getElementById('sm-rail-flyout');
                        if (f) f.classList.remove('open');
                    }}
                }});

                doc.addEventListener('click', (e) => {{
                    const f = doc.getElementById('sm-rail-flyout');
                    if (f && f.classList.contains('open') && !f.contains(e.target) && !e.target.closest('.sm-rail-trigger')) {{
                        f.classList.remove('open');
                    }}
                }});

                win.addEventListener('resize', () => {{
                    if (!isDesktop()) {{
                        doc.documentElement.classList.remove('sm-sidebar-collapsed');
                        const f = doc.getElementById('sm-rail-flyout');
                        if (f) f.classList.remove('open');
                        const t = doc.getElementById('sm-rail-tooltip');
                        if (t) t.classList.remove('visible');
                    }} else {{
                        let s = false;
                        try {{ s = win.localStorage.getItem(KEY) === '1'; }} catch (err) {{}}
                        doc.documentElement.classList.toggle('sm-sidebar-collapsed', s);
                    }}
                }});
            }}
        }})();
        </script>
        """,
        height=0,
    )


def render_footer() -> None:
    """Render minimal split footer matching Dashboard & Library mockups."""
    st.markdown(
        '<div class="sm-footer-bar">'
        '<strong>StudyMate AI</strong>'
        '<span>Your personal RAG study workspace · Powered by FAISS &amp; Groq</span>'
        '</div>',
        unsafe_allow_html=True,
    )


SVG_ICONS = {
    "folder": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"/></svg>',
    "folder_plus": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"/><line x1="12" y1="11" x2="12" y2="17"/><line x1="9" y1="14" x2="15" y2="14"/></svg>',
    "file": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/></svg>',
    "layers": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/></svg>',
    "chat": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
    "spark": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m12 3-1.9 5.8a2 2 0 0 1-1.3 1.3L3 12l5.8 1.9a2 2 0 0 1 1.3 1.3L12 21l1.9-5.8a2 2 0 0 1 1.3-1.3L21 12l-5.8-1.9a2 2 0 0 1-1.3-1.3Z"/></svg>',
    "scan": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7V5a2 2 0 0 1 2-2h2"/><path d="M17 3h2a2 2 0 0 1 2 2v2"/><path d="M21 17v2a2 2 0 0 1-2 2h-2"/><path d="M7 21H5a2 2 0 0 1-2-2v-2"/><line x1="7" y1="12" x2="17" y2="12"/></svg>',
    "shield": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
    "upload": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>',
    "download": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>',
    "cap": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg>',
    "book": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>',
    "file_search": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><circle cx="11.5" cy="14.5" r="2.5"/><line x1="13.5" y1="16.5" x2="15.5" y2="18.5"/></svg>',
    "check": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>',
}

WELCOME_HERO_ILLUSTRATION = """
<svg viewBox="0 0 380 280" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <!-- Circular grid backdrop & dashed orbit -->
  <circle class="sm-illus-orbit" cx="195" cy="140" r="118" stroke="#CBD5E1" stroke-width="1" stroke-dasharray="4 5" opacity="0.75"/>
  <circle cx="195" cy="140" r="88" stroke="#BFDBFE" stroke-width="1.2" opacity="0.8"/>
  <circle cx="195" cy="140" r="58" stroke="#DBEAFE" stroke-width="1.2" opacity="0.8"/>
  <line x1="195" y1="16" x2="195" y2="264" stroke="#E2E8F0" stroke-width="1" stroke-dasharray="3 4"/>
  <line x1="70" y1="140" x2="320" y2="140" stroke="#E2E8F0" stroke-width="1" stroke-dasharray="3 4"/>
  <!-- Connecting dots -->
  <path d="M98 100H126M262 84H286M104 202H128" stroke="#BFDBFE" stroke-width="1.2" stroke-dasharray="3 3"/>
  <circle class="sm-illus-twinkle sm-tw-3" cx="96" cy="100" r="3" fill="#93C5FD"/>
  <circle class="sm-illus-twinkle sm-tw-4" cx="288" cy="84" r="3.5" fill="#93C5FD"/>
  <circle class="sm-illus-twinkle sm-tw-5" cx="102" cy="202" r="2.5" fill="#BFDBFE"/>
  <!-- Solid blue backing layer + Tilted white PDF document -->
  <g class="sm-illus-doc-group">
    <rect x="148" y="42" width="122" height="168" rx="14" transform="rotate(11 148 42)" fill="#2563EB"/>
    <g transform="rotate(-7 188 134)">
      <path d="M128 60C128 52.268 134.268 46 142 46H214L246 78V200C246 207.732 239.732 214 232 214H142C134.268 214 128 207.732 128 200V60Z" fill="#FFFFFF" stroke="#DBEAFE" stroke-width="1.6"/>
      <!-- Folded corner -->
      <path d="M214 46V70C214 74.4183 217.582 78 222 78H246L214 46Z" fill="#EFF6FF" stroke="#DBEAFE" stroke-width="1.2" stroke-linejoin="round"/>
      <!-- Small PDF label -->
      <rect x="146" y="70" width="38" height="18" rx="5" fill="#EFF6FF"/>
      <text x="155" y="83" fill="#2563EB" font-size="9.5" font-weight="800" font-family="Plus Jakarta Sans, sans-serif">PDF</text>
      <!-- Document lines -->
      <rect x="146" y="104" width="76" height="8" rx="4" fill="#93C5FD"/>
      <rect x="146" y="120" width="64" height="7" rx="3.5" fill="#DBEAFE"/>
      <rect x="146" y="135" width="72" height="7" rx="3.5" fill="#DBEAFE"/>
      <rect x="146" y="150" width="52" height="7" rx="3.5" fill="#E2E8F0"/>
      <!-- Mini line chart graphic -->
      <rect x="146" y="168" width="82" height="30" rx="7" fill="#F8FAFC" stroke="#E2E8F0"/>
      <path class="sm-illus-chart-line" d="M155 189L168 182L179 187L193 176L205 181L219 173" stroke="#2563EB" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
      <circle class="sm-illus-chart-dot" cx="219" cy="173" r="2.5" fill="#2563EB"/>
    </g>
  </g>
  <!-- Floating "PDF indexed" status card -->
  <g class="sm-illus-badge-1">
    <g class="sm-illus-badge-1-in">
      <g filter="url(#f1)">
        <rect x="26" y="168" width="110" height="34" rx="17" fill="#FFFFFF" stroke="#E5E7EB"/>
        <circle cx="44" cy="185" r="8.5" fill="#ECFDF5"/>
        <path d="M40.5 185L43 187.5L47.5 183" stroke="#0D9488" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
        <text x="58" y="189" fill="#101828" font-size="10.5" font-weight="700" font-family="Plus Jakarta Sans, sans-serif">PDF indexed</text>
      </g>
    </g>
  </g>
  <!-- Floating "Answer ready" card -->
  <g class="sm-illus-badge-2">
    <g class="sm-illus-badge-2-in">
      <g filter="url(#f1)">
        <rect x="224" y="122" width="142" height="48" rx="12" fill="#FFFFFF" stroke="#DBEAFE"/>
        <rect x="236" y="133" width="26" height="26" rx="7" fill="#2563EB"/>
        <path d="M249 139L250.6 144.4L256 146L250.6 147.6L249 153L247.4 147.6L242 146L247.4 144.4L249 139Z" fill="#FFFFFF"/>
        <text x="270" y="144" fill="#101828" font-size="10.5" font-weight="700" font-family="Plus Jakarta Sans, sans-serif">Answer ready</text>
        <text x="270" y="157" fill="#64748B" font-size="9.2" font-weight="500" font-family="Plus Jakarta Sans, sans-serif">With page citations</text>
      </g>
    </g>
  </g>
  <!-- Decorative blue sparkles -->
  <path class="sm-illus-twinkle sm-tw-1" d="M304 54L306.8 61.2L314 64L306.8 66.8L304 74L301.2 66.8L294 64L301.2 61.2L304 54Z" fill="#93C5FD"/>
  <path class="sm-illus-twinkle sm-tw-2" d="M84 68L85.8 72.2L90 74L85.8 75.8L84 80L82.2 75.8L78 74L82.2 72.2L84 68Z" fill="#BFDBFE"/>
  <circle class="sm-illus-twinkle sm-tw-6" cx="300" cy="212" r="3.5" fill="#93C5FD"/>
  <defs>
    <filter id="f1" x="-12%" y="-12%" width="144%" height="164%">
      <feDropShadow dx="0" dy="6" stdDeviation="7" flood-color="#101828" flood-opacity="0.08"/>
    </filter>
  </defs>
</svg>
"""
