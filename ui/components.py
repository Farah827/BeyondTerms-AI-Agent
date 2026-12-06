
import streamlit as st


def render_hero():
    st.markdown(
        """
        <div class="hero">
            <div class="hero-label">AI DOCUMENT INTELLIGENCE</div>
            <h1>BeyondTerms</h1>
            <p class="hero-subtitle">
                Understand Beyond the Fine Print.
            </p>
            <p class="hero-description">
                Analyze documents, uncover hidden conditions,
                and understand what really matters.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_section_heading(icon, title, subtitle):
    st.markdown(
        f"""
        <div class="section-heading">
            <h2>{icon} {title}</h2>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_result(answer):
    st.markdown(
        """
        <div class="result-label">INVESTIGATION COMPLETE</div>
        """,
        unsafe_allow_html=True,
    )

    with st.container(border=True):
        st.markdown("### 🔎 Investigation Findings")
        st.markdown(answer)

    st.caption(
        "BeyondTerms provides document analysis, not professional legal advice."
    )
