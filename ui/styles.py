
import streamlit as st


def load_css():
    st.markdown(
        """
        <style>
        :root {
            --navy: #142B4A;
            --brown: #79563F;
            --beige: #D6B58A;
            --cream: #F5F0E8;
            --white: #FFFFFF;
        }

        .stApp {
            background: var(--cream);
            color: var(--navy);
        }

        [data-testid="stHeader"] {
            background: transparent;
        }

        h1, h2, h3 {
            color: var(--navy) !important;
        }

        p, label, .stCaption {
            color: #665747;
        }

        .hero {
            background: linear-gradient(125deg, #142B4A, #263F5D);
            padding: 38px 40px;
            border-radius: 18px;
            color: white;
            box-shadow: 0 8px 24px rgba(20, 43, 74, 0.18);
            margin-bottom: 28px;
            animation: fadeIn 0.7s ease;
        }

        .hero-label {
            color: #D6B58A;
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 3px;
        }

        .hero h1 {
            color: white !important;
            font-size: 46px;
            margin: 12px 0 4px;
        }

        .hero-subtitle {
            color: #D6B58A !important;
            font-size: 20px;
            font-weight: 600;
        }

        .hero-description {
            color: #F5F0E8 !important;
            font-size: 15px;
        }

        .section-heading {
            margin: 28px 0 18px;
        }

        .section-heading h2 {
            margin-bottom: 4px;
        }

        .section-heading p {
            color: #79563F;
        }

        [data-testid="stVerticalBlockBorderWrapper"] {
            background: white;
            border: 1px solid #E5D8C8;
            border-radius: 15px;
            box-shadow: 0 4px 14px rgba(65, 47, 32, 0.07);
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }

        [data-testid="stVerticalBlockBorderWrapper"]:hover {
            transform: translateY(-3px);
            box-shadow: 0 8px 20px rgba(65, 47, 32, 0.12);
        }

        [data-testid="stFileUploader"] {
            background: #FAF7F2;
            border: 1px dashed #B99A76;
            border-radius: 12px;
            padding: 14px;
        }

        .stTextArea textarea {
            background: #FAF7F2;
            border: 1px solid #D6B58A;
            border-radius: 10px;
            color: #142B4A;
        }

        .stTextArea textarea:focus {
            border-color: #79563F;
            box-shadow: 0 0 0 2px rgba(121, 86, 63, 0.12);
        }

        .stButton button {
            background: #142B4A;
            color: white;
            border: 1px solid #142B4A;
            border-radius: 10px;
            padding: 11px 18px;
            font-weight: 600;
            transition: all 0.2s ease;
        }

        .stButton button:hover {
            background: #79563F;
            color: white;
            border-color: #79563F;
            box-shadow: 0 5px 14px rgba(121, 86, 63, 0.22);
            transform: translateY(-2px);
        }

        .result-label {
            color: #79563F;
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 3px;
            margin-bottom: 8px;
        }

        hr {
            border-color: #D6B58A;
        }

        @keyframes fadeIn {
            from {
                opacity: 0;
                transform: translateY(10px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        @media (prefers-reduced-motion: reduce) {
            *, *::before, *::after {
                animation: none !important;
                transition: none !important;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
