import streamlit as st


def render_hero():
    st.markdown(
        """
        <div class="hero">
            <div class="hero-icon">⌕</div>
            <h1>Welcome to BeyondTerms</h1>
            <p>Ask me anything about your document, and I’ll find the answers.</p>
            <div class="hero-rule"></div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_section_heading(icon, title, subtitle=""):
    st.markdown(f"### {icon} {title}")
    if subtitle:
        st.caption(subtitle)


def render_result(answer):
    st.markdown('<div class="answer-label">INVESTIGATION FINDINGS</div>', unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown(answer)
    st.caption("Document analysis only — not professional legal advice.")