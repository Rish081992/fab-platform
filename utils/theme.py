"""Custom CSS — matches the dark navy aesthetic of the HTML prototype."""
import streamlit as st

def inject_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

    :root {
        --bg:      #06111f;
        --bg2:     #091a30;
        --panel:   #0b1728;
        --panel2:  #0e1c31;
        --line:    #21324d;
        --text:    #e8eef8;
        --muted:   #9fb0c9;
        --green:   #1ecb8b;
        --amber:   #ffb547;
        --slate:   #71839c;
        --danger:  #ff7d7d;
        --radius:  14px;
    }

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif !important;
        background-color: var(--bg) !important;
        color: var(--text) !important;
    }
    .stApp { background: radial-gradient(circle at top, #143764 0%, #091425 34%, #040912 100%) !important; }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: rgba(5,12,22,.92) !important;
        border-right: 1px solid var(--line) !important;
        backdrop-filter: blur(10px);
    }
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] span { color: var(--text) !important; }
    section[data-testid="stSidebar"] .stRadio label {
        padding: 10px 12px !important; border-radius: 12px; cursor: pointer;
        font-size: 14px !important; transition: background .15s;
    }
    section[data-testid="stSidebar"] .stRadio label:hover { background: rgba(18,31,51,.7); }

    /* Headings */
    h1 { font-size: 28px !important; font-weight: 700 !important; color: #fff !important; letter-spacing: -.5px !important; }
    h2 { font-size: 22px !important; font-weight: 600 !important; color: #fff !important; }
    h3 { font-size: 18px !important; font-weight: 600 !important; color: #fff !important; }

    /* Metric cards */
    div[data-testid="stMetric"] {
        background: rgba(9,18,31,.88) !important;
        border: 1px solid var(--line) !important;
        border-radius: 16px !important;
        padding: 16px !important;
    }
    div[data-testid="stMetric"] label { color: var(--muted) !important; font-size: 13px !important; }
    div[data-testid="stMetric"] [data-testid="stMetricValue"] { color: #fff !important; font-size: 28px !important; font-weight: 700 !important; }

    /* Buttons */
    .stButton > button {
        background: #eef3fb !important; color: #0d1521 !important;
        border: none !important; border-radius: 12px !important;
        font-weight: 600 !important; font-size: 13px !important;
        padding: 9px 16px !important; transition: opacity .15s !important;
    }
    .stButton > button:hover { opacity: .85 !important; }
    .stButton > button[kind="secondary"] {
        background: transparent !important; color: var(--text) !important;
        border: 1px solid var(--line) !important;
    }

    /* Inputs / selects */
    .stSelectbox > div > div,
    .stTextInput > div > div,
    .stTextArea > div > div,
    .stMultiSelect > div {
        background: #091421 !important;
        border: 1px solid var(--line) !important;
        border-radius: 12px !important;
        color: var(--text) !important;
    }
    input, select, textarea { color: var(--text) !important; }

    /* Dataframe */
    .stDataFrame { background: rgba(8,18,31,.8) !important; border-radius: 14px !important; border: 1px solid var(--line) !important; }

    /* Download button */
    .stDownloadButton > button {
        background: transparent !important; color: var(--text) !important;
        border: 1px solid var(--line) !important; border-radius: 12px !important;
        font-size: 12px !important;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] { background: transparent !important; border-bottom: 1px solid var(--line); }
    .stTabs [data-baseweb="tab"] { color: var(--muted) !important; font-size: 13px !important; }
    .stTabs [aria-selected="true"] { color: #fff !important; border-bottom: 2px solid var(--green) !important; }

    /* Expander */
    .streamlit-expanderHeader { background: rgba(8,18,31,.6) !important; border: 1px solid var(--line) !important; border-radius: 12px !important; color: var(--text) !important; }

    /* Forms */
    .stForm { background: rgba(8,18,31,.6) !important; border: 1px solid var(--line) !important; border-radius: 14px !important; padding: 16px !important; }

    hr { border-color: var(--line) !important; }

    /* Custom badges */
    .badge-applicable { display:inline-flex;align-items:center;gap:5px;padding:4px 10px;border-radius:999px;background:rgba(30,203,139,.16);color:#9af0cf;border:1px solid rgba(30,203,139,.3);font-size:12px;font-weight:500; }
    .badge-conditional { display:inline-flex;align-items:center;gap:5px;padding:4px 10px;border-radius:999px;background:rgba(255,181,71,.15);color:#ffd28a;border:1px solid rgba(255,181,71,.3);font-size:12px;font-weight:500; }
    .badge-na { display:inline-flex;align-items:center;gap:5px;padding:4px 10px;border-radius:999px;background:rgba(113,131,156,.15);color:#d0d7e2;border:1px solid rgba(113,131,156,.3);font-size:12px;font-weight:500; }
    .badge-danger { display:inline-flex;align-items:center;gap:5px;padding:4px 10px;border-radius:999px;background:rgba(255,125,125,.12);color:#ffd3d3;border:1px solid rgba(255,125,125,.25);font-size:12px;font-weight:500; }

    /* Heatmap table */
    .heatmap-wrap { overflow-x: auto; }
    .htable { width:100%; border-collapse:collapse; font-size:13px; min-width:1000px; }
    .htable thead th { background:rgba(255,255,255,.03); color:#bdd0ea; font-weight:600; font-size:11px; text-transform:uppercase; letter-spacing:.7px; padding:12px 10px; text-align:center; border-bottom:1px solid var(--line); white-space:nowrap; }
    .htable thead th:nth-child(-n+3) { text-align:left; }
    .htable tbody tr { border-bottom:1px solid var(--line); transition:background .1s; }
    .htable tbody tr:hover { background:rgba(255,255,255,.025); }
    .htable td { padding:12px 10px; vertical-align:middle; text-align:center; }
    .htable td:nth-child(-n+3) { text-align:left; }
    .entity-name { font-weight:600; color:#fff; font-size:13px; }
    .entity-sub { font-size:11px; color:var(--muted); margin-top:3px; }

    /* Info / warn boxes */
    .info-box { background:rgba(30,203,139,.08); border:1px solid rgba(30,203,139,.2); border-radius:12px; padding:12px 16px; font-size:13px; color:#9af0cf; margin:10px 0; line-height:1.6; }
    .warn-box { background:rgba(255,181,71,.08); border:1px solid rgba(255,181,71,.2); border-radius:12px; padding:12px 16px; font-size:13px; color:#ffd28a; margin:10px 0; line-height:1.6; }
    .danger-box { background:rgba(255,125,125,.08); border:1px solid rgba(255,125,125,.2); border-radius:12px; padding:12px 16px; font-size:13px; color:#ffd3d3; margin:10px 0; line-height:1.6; }

    /* Card panels */
    .card-panel { background:rgba(8,18,31,.78); border:1px solid var(--line); border-radius:16px; padding:18px; margin-bottom:14px; }
    .card-panel h4 { margin:0 0 8px; font-size:17px; color:#fff; font-weight:600; }
    .kv-label { font-size:11px; text-transform:uppercase; letter-spacing:.12em; color:var(--muted); margin-top:12px; }
    .kv-value { font-size:14px; color:#dce6f4; margin-top:5px; line-height:1.6; }

    /* Sidebar brand */
    .brand-title { font-size:20px; font-weight:700; color:#fff; letter-spacing:-.3px; }
    .brand-sub { font-size:11px; color:var(--muted); margin-top:3px; }
    .role-pill { display:inline-block; padding:3px 10px; border-radius:999px; font-size:11px; font-weight:600; background:rgba(30,203,139,.15); color:#9af0cf; border:1px solid rgba(30,203,139,.25); margin-top:8px; }
    </style>
    """, unsafe_allow_html=True)
