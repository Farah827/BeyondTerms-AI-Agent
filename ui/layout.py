
import hashlib
import os
import tempfile

import streamlit as st

from agent.core import run_agent
from ui.styles import load_css
from ui.components import render_hero, render_result


def reset_conversation():
    st.session_state["messages"] = []
    st.session_state.pop("analysis_error", None)


def render_app():
    st.set_page_config(
        page_title="BeyondTerms | AI Document Analysis",
        page_icon="🔎",
        layout="wide",
        initial_sidebar_state="collapsed",
    )

    load_css()

    # Initialize session state
    if "messages" not in st.session_state:
        st.session_state["messages"] = []

    if "document_hash" not in st.session_state:
        st.session_state["document_hash"] = None

    # Custom chat layout styling
    st.markdown(
        """
        <style>
        .block-container {
            max-width: 1050px;
            padding-top: 2rem;
            padding-bottom: 7rem;
        }

        [data-testid="stChatMessage"] {
            padding: 1rem 1.2rem;
            border-radius: 14px;
            margin-bottom: 1rem;
        }

        [data-testid="stChatInput"] {
            max-width: 1050px;
            margin-left: auto;
            margin-right: auto;
        }

        [data-testid="stChatInput"] textarea {
            min-height: 55px;
        }

        .document-status {
            color: #79563F;
            font-size: 13px;
            margin-top: 5px;
        }

        </style>
        """,
        unsafe_allow_html=True,
    )

    # Header
    render_hero()

    st.divider()

    # Top toolbar
    left_col, right_col = st.columns([3, 1])

    with left_col:
        st.markdown("### 💬 Your Investigation")
        st.caption(
            "Ask questions, explore clauses, and uncover what's hidden "
            "in your document."
        )

    with right_col:
        if st.button(
            "＋ New Chat",
            use_container_width=True,
        ):
            reset_conversation()
            st.rerun()

    # Document upload area
    with st.container(border=True):
        upload_col, status_col = st.columns([2, 3])

        with upload_col:
            uploaded_file = st.file_uploader(
                "📎 Upload your document",
                type=["pdf", "txt"],
                help="Supported formats: PDF and TXT",
                label_visibility="visible",
            )

        with status_col:
            if uploaded_file:
                st.success(
                    f"Document ready: {uploaded_file.name}"
                )
                st.caption(
                    f"{uploaded_file.size / 1024:.1f} KB · "
                    "Ready for investigation"
                )
            else:
                st.info(
                    "Upload a PDF or TXT document to start chatting."
                )

    # Detect document changes
    current_file_hash = None

    if uploaded_file:
        current_file_hash = hashlib.sha256(
            uploaded_file.getvalue()
        ).hexdigest()

        if (
            st.session_state["document_hash"]
            != current_file_hash
        ):
            st.session_state["messages"] = []
            st.session_state["document_hash"] = current_file_hash
            st.session_state.pop("analysis_error", None)

    st.divider()

    # Welcome message
    if not st.session_state["messages"]:
        st.markdown(
            """
            <div style="
                text-align:center;
                padding:55px 20px 45px 20px;
            ">
                <div style="font-size:42px;">🔎</div>
                <h2 style="
                    color:#142B4A;
                    font-size:25px;
                    margin-bottom:10px;
                ">
                    What would you like to uncover?
                </h2>
                <p style="
                    color:#79563F;
                    font-size:15px;
                ">
                    Start a conversation with BeyondTerms.
                    <br>
                    Ask about obligations, deadlines, fees, and hidden conditions.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Display chat history
    for message in st.session_state["messages"]:
        with st.chat_message(message["role"]):
            if message["role"] == "assistant":
                render_result(message["content"])
            else:
                st.markdown(message["content"])

    # Chat input - Streamlit places it at the bottom
    question = st.chat_input(
        "Ask BeyondTerms anything about your document...",
        disabled=uploaded_file is None,
    )

    if question and uploaded_file:

        # Save and display user message
        st.session_state["messages"].append({
            "role": "user",
            "content": question,
        })

        with st.chat_message("user"):
            st.markdown(question)

        temp_path = None

        try:
            suffix = os.path.splitext(
                uploaded_file.name
            )[1].lower()

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=suffix,
            ) as temp_file:
                temp_file.write(uploaded_file.getvalue())
                temp_path = temp_file.name

            with st.chat_message("assistant"):
                with st.spinner(
                    "🔎 BeyondTerms is investigating..."
                ):
                    answer = run_agent(
                        question=question,
                        file_path=temp_path,
                        conversation_history=(
                            st.session_state["messages"][:-1]
                        ),
                    )

                render_result(answer)

            st.session_state["messages"].append({
                "role": "assistant",
                "content": answer,
            })

            st.session_state.pop("analysis_error", None)

        except Exception as error:
            error_message = (
                "The investigation could not be completed: "
                + str(error)
            )

            st.session_state["analysis_error"] = str(error)

            with st.chat_message("assistant"):
                st.error(error_message)

            st.session_state["messages"].append({
                "role": "assistant",
                "content": error_message,
            })

        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)

        st.rerun()

    # Footer
    st.markdown(
        """
        <div style="
            text-align:center;
            color:#79563F;
            font-size:10px;
            letter-spacing:2px;
            padding:25px 0 10px 0;
        ">
            BEYONDTERMS · UNDERSTAND BEYOND THE FINE PRINT
        </div>
        """,
        unsafe_allow_html=True,
    )
