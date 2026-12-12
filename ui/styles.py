import streamlit as st


def load_css():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&display=swap');
        :root {
            --navy: #172638;
            --navy-soft: #26384d;
            --cream: #f8f5ef;
            --paper: #fffdfa;
            --beige: #e8c69d;
            --brown: #9b744b;
            --ink: #172638;
            --muted: #7d8490;
            --line: #e7dfd4;
        }
        html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
        .stApp { background: var(--cream); color: var(--ink); }
        [data-testid="stHeader"] { background: transparent; }
        .block-container { max-width: 100%; padding: 1.15rem 2rem 6rem 2rem; }
        h1, h2, h3, p { color: var(--ink); }
        [data-testid="stSidebar"] { background: var(--navy); }
        [data-testid="stSidebar"] * { color: #f8f5ef; }
        [data-testid="stSidebarContent"] { padding: 1.2rem 1rem; }
        .brand { display:flex; align-items:center; gap:12px; margin: 4px 0 30px; }
        .brand-mark { width:48px; height:48px; border:2px solid var(--beige); border-radius:50%; display:flex; align-items:center; justify-content:center; color:var(--beige); font-size:27px; }
        .brand-name { font-size:23px; font-weight:700; line-height:1.1; color:#fff; }
        .brand-sub { font-size:12px; color:#e8c69d; margin-top:5px; letter-spacing:.2px; }
        .side-label { color:#d8c7b2; font-size:11px; font-weight:700; letter-spacing:1.4px; text-transform:uppercase; margin:22px 0 9px; }
        .doc-card { background:rgba(255,255,255,.08); border:1px solid rgba(232,198,157,.2); border-radius:15px; padding:14px; margin:12px 0 20px; }
        .doc-name { font-size:14px; font-weight:600; color:#fff; overflow-wrap:anywhere; }
        .doc-status { color:#a9e5c7; font-size:12px; margin-top:7px; }
        .sidebar-note { color:#e8c69d; text-align:center; font-size:13px; font-style:italic; margin-top:7px; }
        .hero { text-align:center; padding:42px 10px 24px; }
        .hero-icon { font-size:48px; line-height:1; color:var(--brown); margin-bottom:14px; }
        .hero h1 { font-size:36px; font-weight:700; margin:0 0 9px; letter-spacing:-1px; }
        .hero p { font-size:17px; color:#4c5664; margin:0; }
        .hero-rule { width:190px; height:2px; background:var(--beige); margin:27px auto 10px; }
        .top-status { display:flex; justify-content:flex-end; align-items:center; gap:8px; color:#315c4c; font-size:13px; margin:0 2px 4px; }
        .status-dot { display:inline-block; width:8px; height:8px; border-radius:50%; background:#55b88a; margin-right:6px; }
        [data-testid="stChatMessage"] { background:transparent; border:0; padding: .35rem 0; }
        [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] { font-size:15px; line-height:1.6; }
        .answer-card { background:var(--paper); border:1px solid var(--line); border-radius:18px; padding:17px 20px; box-shadow:0 5px 18px rgba(23,38,56,.035); margin:4px 0 10px; }
        .answer-label { color:var(--brown); font-size:10px; font-weight:700; letter-spacing:1.2px; margin-bottom:7px; }
        .evidence { background:#f0e1cf; border-radius:11px; padding:10px 13px; color:#3b342d; font-size:13px; margin-top:13px; }
        .welcome-wrap { max-width:760px; margin:0 auto; }
        [data-testid="stChatInput"] { max-width:100%; padding-bottom:10px; }
        [data-testid="stChatInput"] > div { border:1px solid #dfcdb8; border-radius:18px; background:#fffdfa; box-shadow:0 5px 20px rgba(23,38,56,.05); }
        [data-testid="stChatInput"] textarea { min-height:52px; }
        .stButton > button { border-radius:12px; border:1px solid rgba(232,198,157,.4); transition:all .15s ease; }
        [data-testid="stSidebar"] .stButton > button { background:#e8c69d; color:#172638; border:0; font-weight:700; }
        [data-testid="stSidebar"] .stButton > button:hover { background:#f0d5b3; color:#172638; }
        .stFileUploader section { background:rgba(255,255,255,.06); border:1px dashed rgba(232,198,157,.45); border-radius:12px; }
        .stFileUploader small { color:#d8c7b2 !important; }
        div[data-testid="stExpander"] { border:1px solid rgba(232,198,157,.22); border-radius:12px; }
        .footer { text-align:center; color:#9a8b7b; font-size:10px; letter-spacing:1.6px; padding:25px 0 8px; }
        @media (max-width: 900px) { .block-container { padding:1rem 1rem 5rem; } .hero h1 {font-size:29px;} }
        </style>
        """,
        unsafe_allow_html=True,
    )
