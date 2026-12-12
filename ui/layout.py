import hashlib
import os
import tempfile

import streamlit as st

from agent.core import run_agent
from ui.styles import load_css
from ui.components import render_hero, render_result


def _init_state():
    defaults = {
        "messages": [],
        "document_hash": None,
        "document_name": None,
        "document_sessions": {},
        "analysis_error": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def reset_conversation():
    st.session_state["messages"] = []
    st.session_state.pop("analysis_error", None)
    current_hash = st.session_state.get("document_hash")
    if current_hash:
        st.session_state["document_sessions"][current_hash] = {
            "name": st.session_state.get("document_name"),
            "messages": [],
        }


def _save_current_session():
    current_hash = st.session_state.get("document_hash")
    if current_hash:
        st.session_state["document_sessions"][current_hash] = {
            "name": st.session_state.get("document_name"),
            "messages": st.session_state["messages"].copy(),
        }


def _render_sidebar():
    with st.sidebar:
        st.markdown(
            '<div class="brand"><div class="brand-mark">⌕</div>'
            '<div><div class="brand-name">BeyondTerms</div>'
            '<div class="brand-sub">The Contract Detective</div></div></div>',
            unsafe_allow_html=True,
        )

        if st.button("＋  New Investigation", use_container_width=True):
            reset_conversation()
            st.rerun()

        st.markdown('<div class="side-label">Current document</div>', unsafe_allow_html=True)
        uploaded_file = st.file_uploader(
            "Upload PDF or TXT",
            type=["pdf", "txt"],
            label_visibility="collapsed",
            help="Choose a PDF or TXT document to investigate.",
        )

        if st.session_state.get("document_name"):
            st.markdown(
                '<div class="doc-card"><div class="doc-name">▤ &nbsp;'
                + st.session_state["document_name"]
                + '</div><div class="doc-status">● &nbsp;Document ready</div></div>',
                unsafe_allow_html=True,
            )
        else:
            st.caption("No document selected yet.")

        st.markdown('<div class="side-label"></div>', unsafe_allow_html=True)
        sessions = st.session_state["document_sessions"]
        current_hash = st.session_state.get("document_hash")
        previous = [(h, s) for h, s in sessions.items() if h != current_hash]
        if previous:
            with st.expander("View previous chats"):
                for _, session in previous[-8:]:
                    st.markdown(f"**{session.get('name', 'Untitled document')}**")
                    st.caption(f"{len(session.get('messages', []))} messages")
        else:
            st.caption("")

        image_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets", "detective_sidebar.png")
        if os.path.exists(image_path):
            st.image(image_path, use_container_width=True)
        st.markdown('<div class="sidebar-note">— Every detail matters. —</div>', unsafe_allow_html=True)

    return uploaded_file


def _switch_document(uploaded_file):
    if not uploaded_file:
        return
    file_hash = hashlib.sha256(uploaded_file.getvalue()).hexdigest()
    if file_hash == st.session_state["document_hash"]:
        return

    _save_current_session()
    saved = st.session_state["document_sessions"].get(file_hash)
    st.session_state["document_hash"] = file_hash
    st.session_state["document_name"] = uploaded_file.name
    st.session_state["messages"] = saved["messages"].copy() if saved else []
    st.session_state.pop("analysis_error", None)


def render_app():
    st.set_page_config(
        page_title="BeyondTerms | The Contract Detective",
        page_icon="🔎",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    load_css()
    _init_state()
    uploaded_file = _render_sidebar()
    _switch_document(uploaded_file)

    top_left, top_right = st.columns([5, 1])
    with top_right:
        st.markdown('<div class="top-status"><span class="status-dot"></span> Ready</div>', unsafe_allow_html=True)

    if not st.session_state["messages"]:
        render_hero()
        if not uploaded_file:
            st.markdown('<div class="welcome-wrap">', unsafe_allow_html=True)
            st.info("Upload a PDF or TXT document from the left panel to start an investigation.")
            st.markdown('</div>', unsafe_allow_html=True)

    for message in st.session_state["messages"]:
        with st.chat_message(message["role"]):
            if message["role"] == "assistant":
                render_result(message["content"])
            else:
                st.markdown(message["content"])

    question = st.chat_input(
        "Ask a question about your document...",
        disabled=uploaded_file is None,
    )

    if question and uploaded_file:
        st.session_state["messages"].append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.markdown(question)

        temp_path = None
        try:
            suffix = os.path.splitext(uploaded_file.name)[1].lower()
            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
                temp_file.write(uploaded_file.getvalue())
                temp_path = temp_file.name

            with st.chat_message("assistant"):
                with st.spinner("🔎 Investigating the document..."):
                    answer = run_agent(
                        question=question,
                        file_path=temp_path,
                        conversation_history=st.session_state["messages"][:-1],
                    )
                render_result(answer)

            st.session_state["messages"].append({"role": "assistant", "content": answer})
            st.session_state.pop("analysis_error", None)
        except Exception:
            st.session_state["analysis_error"] = "The investigation could not be completed. Please try again."
            error_message = st.session_state["analysis_error"]
            with st.chat_message("assistant"):
                st.error(error_message)
            st.session_state["messages"].append({"role": "assistant", "content": error_message})
        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)

        _save_current_session()
        st.rerun()

    st.markdown('<div class="footer">BEYONDTERMS · UNDERSTAND BEYOND THE FINE PRINT</div>', unsafe_allow_html=True)