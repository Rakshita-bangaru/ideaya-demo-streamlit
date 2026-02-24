import streamlit as st
from snowflake.snowpark.context import get_active_session
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import textwrap

# ──────────────────────────────────────────────────────────────
#  SESSION & CONFIG
# ──────────────────────────────────────────────────────────────
session = get_active_session()
st.set_page_config(page_title="Health Care Dashboard", layout="wide")
DB = "IDEAYA.IDEAYA"

# ──────────────────────────────────────────────────────────────
#  LIQUID GLASS THEME  (iOS 26 inspired)
# ──────────────────────────────────────────────────────────────
T = {
    "bg_primary": "#1A1A2E", "bg_secondary": "#232340", "bg_card": "rgba(255,255,255,0.08)",
    "text_primary": "#FFFFFF", "text_secondary": "#C8C8E0",
    "accent_primary": "#00D4FF", "accent_secondary": "#7B61FF",
    "border": "rgba(255,255,255,0.12)", "shadow": "rgba(0,0,0,0.3)",
    "chart_colors": ["#00D4FF", "#FF6B6B", "#FFD93D", "#6BCB77", "#7B61FF", "#FF9A56"],
    "button_bg": "rgba(255,255,255,0.10)", "button_text": "#FFFFFF",
    "hover_effect": "rgba(0,212,255,0.15)",
    "shape_colors": ["#00D4FF", "#7B61FF", "#FF6B6B", "#FFD93D", "#6BCB77", "#FF9A56"],
}

# ──────────────────────────────────────────────────────────────
#  LIQUID GLASS HEADER
# ──────────────────────────────────────────────────────────────
st.markdown(f"""
<style>
@keyframes orb-drift-1 {{
    0%, 100% {{ transform: translate(0, 0) scale(1); }}
    33% {{ transform: translate(30px, -20px) scale(1.1); }}
    66% {{ transform: translate(-20px, 15px) scale(0.95); }}
}}
@keyframes orb-drift-2 {{
    0%, 100% {{ transform: translate(0, 0) scale(1); }}
    33% {{ transform: translate(-25px, 25px) scale(1.15); }}
    66% {{ transform: translate(15px, -30px) scale(0.9); }}
}}
@keyframes orb-drift-3 {{
    0%, 100% {{ transform: translate(0, 0) scale(1); }}
    50% {{ transform: translate(20px, 20px) scale(1.08); }}
}}
@keyframes title-glow {{
    0%, 100% {{ filter: drop-shadow(0 0 12px rgba(0,212,255,0.4)); }}
    50% {{ filter: drop-shadow(0 0 24px rgba(123,97,255,0.6)); }}
}}
.glass-header {{
    position: relative; padding: 3rem 2rem; border-radius: 24px; margin-bottom: 2rem;
    background: rgba(255,255,255,0.04);
    backdrop-filter: blur(40px) saturate(150%); -webkit-backdrop-filter: blur(40px) saturate(150%);
    box-shadow: 0 8px 32px rgba(0,0,0,0.5), inset 0 1px 0 rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.08); overflow: hidden; min-height: 140px;
}}
.glass-orb {{
    position: absolute; border-radius: 50%; filter: blur(40px); opacity: 0.45;
}}
.orb-1 {{
    width: 180px; height: 180px;
    background: radial-gradient(circle, {T['accent_primary']}, transparent 70%);
    top: -40px; left: 10%; animation: orb-drift-1 12s ease-in-out infinite;
}}
.orb-2 {{
    width: 140px; height: 140px;
    background: radial-gradient(circle, {T['accent_secondary']}, transparent 70%);
    bottom: -30px; right: 15%; animation: orb-drift-2 15s ease-in-out infinite;
}}
.orb-3 {{
    width: 100px; height: 100px;
    background: radial-gradient(circle, #FF6B6B, transparent 70%);
    top: 20%; right: 35%; animation: orb-drift-3 18s ease-in-out infinite;
}}
.orb-4 {{
    width: 120px; height: 120px;
    background: radial-gradient(circle, #6BCB77, transparent 70%);
    bottom: 10%; left: 30%; animation: orb-drift-2 20s ease-in-out infinite 2s;
}}
.aurora-title {{
    position: relative; z-index: 10; text-align: center;
    font-family: 'Inter', system-ui, -apple-system, sans-serif;
    font-weight: 800; font-size: 3rem; margin: 0; letter-spacing: -0.03em;
    background: linear-gradient(135deg, {T['accent_primary']} 0%, #FFFFFF 40%, {T['accent_secondary']} 70%, {T['accent_primary']} 100%);
    background-size: 200% 200%;
    -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
    animation: title-glow 4s ease-in-out infinite;
}}
</style>
<div class="glass-header">
    <div class="glass-orb orb-1"></div>
    <div class="glass-orb orb-2"></div>
    <div class="glass-orb orb-3"></div>
    <div class="glass-orb orb-4"></div>
    <h1 class="aurora-title">HEALTH CARE DASHBOARD</h1>
</div>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────
#  LIQUID GLASS CSS
# ──────────────────────────────────────────────────────────────
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
:root {{
    --bg-primary: {T['bg_primary']}; --bg-secondary: {T['bg_secondary']}; --bg-card: {T['bg_card']};
    --text-primary: {T['text_primary']}; --text-secondary: {T['text_secondary']};
    --accent-primary: {T['accent_primary']}; --accent-secondary: {T['accent_secondary']};
    --border-color: {T['border']}; --shadow: {T['shadow']};
    --hover-effect: {T['hover_effect']}; --button-bg: {T['button_bg']}; --button-text: {T['button_text']};
    --glass-bg: rgba(255,255,255,0.07); --glass-border: rgba(255,255,255,0.14);
    --glass-hover: rgba(255,255,255,0.14); --glow-cyan: rgba(0,212,255,0.30); --glow-purple: rgba(123,97,255,0.30);
}}
body, .stApp, .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5, .stApp h6,
.stApp p, .stApp label, .stApp input, .stApp textarea, .stApp button, .stApp select,
.stApp td, .stApp th, .stApp li, .stApp a {{
    font-family: 'Inter', system-ui, -apple-system, sans-serif !important;
}}
.stApp {{ background-color: var(--bg-primary) !important; color: var(--text-primary) !important; }}
h1,h2,h3,h4,h5,h6 {{ color: var(--text-primary) !important; }}
p,span,div,label {{ color: var(--text-primary) !important; }}

/* ── Hide broken Material Icon text in expanders ── */
[data-testid="stExpander"] summary {{
    text-indent: -9999px !important;
    overflow: hidden !important;
}}
[data-testid="stExpander"] summary > * {{
    text-indent: -9999px !important;
    overflow: hidden !important;
}}

/* ── Sidebar ── */
[data-testid="stSidebar"] {{
    background: linear-gradient(180deg, {T['bg_secondary']} 0%, #1E1E35 100%) !important;
    border-right: 1px solid var(--glass-border) !important;
}}

/* ── Buttons - Liquid Glass ── */
button:not([class*="modebar"]),[data-testid="stBaseButton-secondary"],[data-testid="stBaseButton-primary"] {{
    background: var(--glass-bg) !important; color: var(--text-primary) !important;
    border: 1px solid var(--glass-border) !important; border-radius: 12px !important;
    backdrop-filter: blur(12px) !important; -webkit-backdrop-filter: blur(12px) !important;
    transition: all 0.25s cubic-bezier(.4,0,.2,1) !important;
    box-shadow: 0 2px 8px rgba(0,0,0,0.3), inset 0 1px 0 rgba(255,255,255,0.05) !important;
}}
button:not([class*="modebar"]):hover,[data-testid="stBaseButton-secondary"]:hover,[data-testid="stBaseButton-primary"]:hover {{
    background: var(--glass-hover) !important;
    transform: translateY(-2px) !important;
    border-color: rgba(0,212,255,0.3) !important;
    box-shadow: 0 4px 20px rgba(0,0,0,0.4), 0 0 15px var(--glow-cyan) !important;
}}
button:not([class*="modebar"]):active,[data-testid="stBaseButton-secondary"]:active,[data-testid="stBaseButton-primary"]:active {{
    transform: translateY(1px) scale(0.97) !important;
    box-shadow: 0 1px 4px rgba(0,0,0,0.5), inset 0 2px 4px rgba(0,0,0,0.2) !important;
    transition: all 0.08s ease !important;
}}

/* ── Select / Input ── */
[data-baseweb="select"] > div,[data-baseweb="base-input"] {{
    background: var(--glass-bg) !important; border: 1px solid var(--glass-border) !important;
    border-radius: 10px !important; backdrop-filter: blur(8px) !important;
    color: var(--text-primary) !important;
}}
[data-baseweb="select"] > div:hover,[data-baseweb="base-input"]:hover {{
    border-color: rgba(0,212,255,0.25) !important;
}}
[data-baseweb="popover"],[data-baseweb="menu"] {{
    background: rgba(35,35,64,0.97) !important; border: 1px solid var(--glass-border) !important;
    border-radius: 12px !important; box-shadow: 0 12px 40px rgba(0,0,0,0.5) !important;
    backdrop-filter: blur(20px) !important;
}}

/* ── Metric Cards ── */
[data-testid="stMetric"] {{
    background: var(--glass-bg) !important; padding: 20px !important; border-radius: 16px !important;
    border: 1px solid var(--glass-border) !important;
    box-shadow: 0 4px 16px rgba(0,0,0,0.3), inset 0 1px 0 rgba(255,255,255,0.04) !important;
    backdrop-filter: blur(12px) !important; transition: all 0.3s cubic-bezier(.4,0,.2,1) !important;
}}
[data-testid="stMetric"]:hover {{
    transform: translateY(-4px) scale(1.03) !important;
    box-shadow: 0 12px 32px rgba(0,0,0,0.5), 0 0 20px var(--glow-cyan) !important;
    border-color: rgba(0,212,255,0.2) !important;
}}
[data-testid="stMetricLabel"] {{ color: var(--text-secondary) !important; font-weight: 600 !important; }}
[data-testid="stMetricValue"] {{ color: var(--accent-primary) !important; font-weight: 700 !important; }}

/* ── Charts ── */
@keyframes slideInChart {{
    from {{ opacity: 0; transform: translateY(20px); }}
    to {{ opacity: 1; transform: translateY(0); }}
}}
[data-testid="stPlotlyChart"] {{
    background: var(--glass-bg) !important; padding: 12px !important; border-radius: 18px !important;
    border: 1px solid var(--glass-border) !important;
    box-shadow: 0 4px 16px rgba(0,0,0,0.3), inset 0 1px 0 rgba(255,255,255,0.03) !important;
    backdrop-filter: blur(12px) !important; transition: all 0.3s cubic-bezier(.4,0,.2,1) !important;
    overflow: hidden !important; animation: slideInChart 0.6s ease-out forwards;
}}
[data-testid="stPlotlyChart"] > div {{ border-radius: 18px !important; }}
[data-testid="stPlotlyChart"]:hover {{
    transform: scale(1.01) !important;
    box-shadow: 0 8px 32px rgba(0,0,0,0.5), 0 0 20px var(--glow-purple) !important;
    border-color: rgba(123,97,255,0.2) !important;
}}

/* ── Data Frames / Expanders ── */
[data-testid="stDataFrame"] {{
    background: var(--glass-bg) !important; border-radius: 12px !important;
    border: 1px solid var(--glass-border) !important;
}}
hr {{ border-color: var(--glass-border) !important; opacity: 0.3 !important; }}

/* ── Tags ── */
[data-baseweb="tag"] {{
    background: rgba(0,212,255,0.15) !important; color: {T['accent_primary']} !important;
    border-radius: 8px !important; border: 1px solid rgba(0,212,255,0.2) !important;
    box-shadow: 0 0 6px rgba(0,212,255,0.1) !important; transition: all 0.2s ease !important;
}}
[data-baseweb="tag"]:hover {{ background: rgba(0,212,255,0.25) !important; transform: translateY(-1px) !important; }}
[data-baseweb="tag"] svg {{ fill: {T['accent_primary']} !important; }}

/* ── Menus ── */
[data-baseweb="menu"] li {{ color: var(--text-primary) !important; background: transparent !important; }}
[data-baseweb="menu"] li:hover {{ background: var(--hover-effect) !important; color: var(--accent-primary) !important; }}
[data-baseweb="select"] svg {{ fill: var(--accent-primary) !important; }}

/* ── Radio / Toggle ── */
[data-testid="stRadio"] label {{ color: var(--text-primary) !important; }}

/* ── Section Headers ── */
.sec-hdr {{
    color: {T['text_primary']}; font-size:1.15rem; font-weight:700;
    margin:16px 0 8px; padding-bottom:6px;
    border-bottom:1px solid rgba(255,255,255,0.08);
}}

/* ── KPI Cards ── */
.kpi-card {{
    background: rgba(255,255,255,0.07); border:1px solid rgba(255,255,255,0.12); border-radius:18px;
    padding:22px 24px; text-align:center;
    box-shadow: 0 4px 16px rgba(0,0,0,0.2), inset 0 1px 0 rgba(255,255,255,0.06);
    backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px);
    transition: all .3s cubic-bezier(.4,0,.2,1);
}}
.kpi-card:hover {{
    transform: translateY(-6px) scale(1.03);
    box-shadow: 0 12px 40px rgba(0,0,0,0.4), 0 0 20px rgba(0,212,255,0.25);
    border-color: rgba(0,212,255,0.25);
}}
.kpi-value {{ font-size:2.2rem; font-weight:700; color:{T['accent_primary']}; margin:6px 0; }}
.kpi-label {{ font-size:.85rem; color:{T['text_secondary']}; text-transform:uppercase; letter-spacing:1.5px; font-weight:600; }}

/* ── Home / Info Cards ── */
.home-card {{
    background: rgba(255,255,255,0.07); border:1px solid rgba(255,255,255,0.12); border-radius:18px;
    padding:30px; color:{T['text_primary']}; font-size:1rem; line-height:1.8;
    box-shadow: 0 4px 16px rgba(0,0,0,0.2), inset 0 1px 0 rgba(255,255,255,0.06);
    backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px);
}}

footer, #MainMenu {{ visibility:hidden; }}

/* ── Remove scroll bars ── */
[data-testid="stPlotlyChart"] > div {{ overflow: hidden !important; }}
[data-testid="stPlotlyChart"] iframe {{ overflow: hidden !important; scrollbar-width: none !important; }}
[data-testid="stPlotlyChart"] iframe::-webkit-scrollbar {{ display: none !important; width: 0 !important; height: 0 !important; }}
.element-container .stPlotlyChart {{ overflow: hidden !important; }}

/* ── Scrollbar ── */
::-webkit-scrollbar {{ width: 6px; }}
::-webkit-scrollbar-track {{ background: transparent; }}
::-webkit-scrollbar-thumb {{ background: rgba(255,255,255,0.15); border-radius: 3px; }}
::-webkit-scrollbar-thumb:hover {{ background: rgba(255,255,255,0.25); }}
</style>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────
#  PLOTLY LAYOUT HELPER
# ──────────────────────────────────────────────────────────────
CHART_COLORS = T['chart_colors']

def _layout(**overrides):
    base = dict(
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(255,255,255,0.02)',
        font=dict(color=T['text_primary'], family='Inter, sans-serif', size=12),
        margin=dict(l=60, r=30, t=50, b=60),
        hoverlabel=dict(bgcolor='rgba(35,35,64,0.95)', font_color=T['text_primary'], font_size=13, bordercolor=T['accent_primary']),
    )
    bx = dict(gridcolor='rgba(255,255,255,0.06)', zeroline=False, linecolor='rgba(255,255,255,0.08)')
    by = dict(gridcolor='rgba(255,255,255,0.06)', zeroline=False, linecolor='rgba(255,255,255,0.08)')
    ox = overrides.pop('xaxis', {})
    oy = overrides.pop('yaxis', {})
    base['xaxis'] = {**bx, **ox}
    base['yaxis'] = {**by, **oy}
    base.update(overrides)
    return base

# ──────────────────────────────────────────────────────────────
#  SESSION STATE
# ──────────────────────────────────────────────────────────────
if '_f' not in st.session_state:
    st.session_state._f = dict(
        op_study='All', op_country=[], op_site=[], op_date=[], op_subject=[], op_topn=20,
        cl_country=[], cl_subject=[], cl_study=[]
    )
F = st.session_state._f
if '_tab' not in st.session_state:
    st.session_state._tab = 'Home'
if '_cust_charts' not in st.session_state:
    st.session_state._cust_charts = []
if '_cust_kpis' not in st.session_state:
    st.session_state._cust_kpis = []
if '_cust_next_id' not in st.session_state:
    st.session_state._cust_next_id = 0
if '_cust_show_plot' not in st.session_state:
    st.session_state._cust_show_plot = False
if '_cust_show_kpi' not in st.session_state:
    st.session_state._cust_show_kpi = False

# ──────────────────────────────────────────────────────────────
#  TAB NAVIGATION
# ──────────────────────────────────────────────────────────────
t1, t2, t3, t4 = st.columns(4)
for col, label in [(t1,"Home"),(t2,"Operational"),(t3,"Clinical"),(t4,"Custom")]:
    btn_type = "primary" if st.session_state._tab == label else "secondary"
    if col.button(label, key=f"tab_{label}", use_container_width=True, type=btn_type):
        st.session_state._tab = label
        st.rerun()
active_tab = st.session_state._tab

# ──────────────────────────────────────────────────────────────
#  SIDEBAR FILTERS
# ──────────────────────────────────────────────────────────────
def _sq(vals):
    return ",".join([f"'{v}'" for v in vals])

with st.sidebar:
    st.image("IDEAYA.png", use_container_width=True)
    st.markdown(f"### Filters -- {active_tab}")
    st.markdown("---")
    if active_tab == "Operational":
        @st.cache_data(ttl=600)
        def _op_opts():
            s = session.sql(f"SELECT DISTINCT STUDY_ID FROM {DB}.IDE196009_BASICPATIENTSANDSITEDATA_VW WHERE STUDY_ID IS NOT NULL ORDER BY 1").to_pandas()
            c = session.sql(f"SELECT DISTINCT COUNTRY FROM {DB}.IDE196009_BASICPATIENTSANDSITEDATA_VW WHERE COUNTRY IS NOT NULL ORDER BY 1").to_pandas()
            si = session.sql(f"SELECT DISTINCT CAST(SITE_NO AS VARCHAR) AS SN FROM {DB}.IDE196009_CENTRAL_PROTOCOL_DEVIATION_TRACKER_VW WHERE SITE_NO IS NOT NULL ORDER BY 1").to_pandas()
            sb = session.sql(f"SELECT DISTINCT SUBJECT_NUMBER FROM {DB}.IDE196009_BASICPATIENTSANDSITEDATA_VW WHERE SUBJECT_NUMBER IS NOT NULL ORDER BY 1").to_pandas()
            return s['STUDY_ID'].tolist(), c['COUNTRY'].tolist(), si['SN'].tolist(), sb['SUBJECT_NUMBER'].tolist()
        so, co, sio, sbo = _op_opts()
        F['op_study'] = st.selectbox("Study ID", ["All"]+so, index=(["All"]+so).index(F['op_study']) if F['op_study'] in ["All"]+so else 0)
        F['op_country'] = st.multiselect("Country", co, default=[v for v in F['op_country'] if v in co])
        F['op_site'] = st.multiselect("Site Name", sio, default=[v for v in F['op_site'] if v in sio])
        F['op_date'] = st.date_input("Standard Date", value=F['op_date'] if F['op_date'] else [])
        F['op_subject'] = st.multiselect("Subject Number", sbo, default=[v for v in F['op_subject'] if v in sbo])
        F['op_topn'] = st.number_input("Top N", min_value=1, max_value=100, value=int(F['op_topn']))
    elif active_tab == "Clinical":
        @st.cache_data(ttl=600)
        def _cl_opts():
            c = session.sql(f"SELECT DISTINCT COUNTRY FROM {DB}.OCULAR_ULTRASOUND_B_AND_A_SCANS WHERE COUNTRY IS NOT NULL ORDER BY 1").to_pandas()
            s = session.sql(f"SELECT DISTINCT SUBJECT FROM {DB}.OCULAR_ULTRASOUND_B_AND_A_SCANS WHERE SUBJECT IS NOT NULL ORDER BY 1").to_pandas()
            t = session.sql(f"SELECT DISTINCT STUDY FROM {DB}.OCULAR_ULTRASOUND_B_AND_A_SCANS WHERE STUDY IS NOT NULL ORDER BY 1").to_pandas()
            return c['COUNTRY'].tolist(), s['SUBJECT'].tolist(), t['STUDY'].tolist()
        cc, cs, cst = _cl_opts()
        F['cl_country'] = st.multiselect("Country", cc, default=[v for v in F['cl_country'] if v in cc])
        F['cl_subject'] = st.multiselect("Subject", cs, default=[v for v in F['cl_subject'] if v in cs])
        F['cl_study'] = st.multiselect("Study", cst, default=[v for v in F['cl_study'] if v in cst])
    elif active_tab == "Custom":
        st.markdown("Use the **Add Plot** or **Add KPI** buttons in the Custom tab to build your own visualizations.")
    else:
        st.markdown("Select a tab to see filters.")

# ──────────────────────────────────────────────────────────────
#  SQL WHERE BUILDERS
# ──────────────────────────────────────────────────────────────
def wp_bp():
    w = []
    if F['op_study']!='All': w.append(f"STUDY_ID='{F['op_study']}'")
    if F['op_country']: w.append(f"COUNTRY IN ({_sq(F['op_country'])})")
    if F['op_subject']: w.append(f"SUBJECT_NUMBER IN ({_sq(F['op_subject'])})")
    return (" AND "+" AND ".join(w)) if w else ""

def wp_pd():
    w = []
    if F['op_study']!='All': w.append(f"STUDY_ID='{F['op_study']}'")
    if F['op_country']: w.append(f"COUNTRY IN ({_sq(F['op_country'])})")
    if F['op_site']: w.append(f"CAST(SITE_NO AS VARCHAR) IN ({_sq(F['op_site'])})")
    if F['op_subject']: w.append(f"SUBJECT_NO IN ({_sq(F['op_subject'])})")
    dt = F['op_date']
    if dt and len(dt)==2: w.append(f"DATE_OF_ISSUE BETWEEN '{dt[0]}' AND '{dt[1]}'")
    return (" AND "+" AND ".join(w)) if w else ""

def wp_sq():
    w = []
    if F['op_study']!='All': w.append(f"STUDYID='{F['op_study']}'")
    if F['op_country']: w.append(f"COUNTRY IN ({_sq(F['op_country'])})")
    if F['op_subject']: w.append(f"SUBJID IN ({_sq(F['op_subject'])})")
    return (" AND "+" AND ".join(w)) if w else ""

def wc(ccol='COUNTRY', scol='SUBJECT', stcol='STUDY'):
    w = []
    if F['cl_country']: w.append(f"{ccol} IN ({_sq(F['cl_country'])})")
    if F['cl_subject']: w.append(f"{scol} IN ({_sq(F['cl_subject'])})")
    if F['cl_study']: w.append(f"{stcol} IN ({_sq(F['cl_study'])})")
    return (" AND "+" AND ".join(w)) if w else ""

# ═══════════════════════════════════════════════════════════════
#                         HOME
# ═══════════════════════════════════════════════════════════════
if active_tab == "Home":
    st.markdown(f"""
    <div class="home-card">
        <h3 style="color:{T['accent_primary']};margin-bottom:14px;">Welcome to the IDEAYA Health Care Dashboard</h3>
        <p>This dashboard provides comprehensive insights into the <strong>IDE196-009</strong> clinical trial data,
        covering both operational metrics and clinical outcomes for uveal melanoma treatment.</p>
        <h4 style="color:{T['accent_primary']};margin-top:18px;">Data Overview</h4>
        <p>The dashboard draws from specialized views within the IDEAYA database, providing real-time
        visibility into trial operations and patient outcomes.</p>
        <h4 style="color:{T['accent_primary']};margin-top:18px;">Operational Tab</h4>
        <p>Track site activation, patient enrollment, protocol deviations and query management.</p>
        <ul style="color:{T['text_secondary']};"><li>KPIs: Active Sites, Enrolled Count, Total Query Count</li>
        <li>Issue/PD analysis by site, category, status and open duration</li>
        <li>Trend analysis of issue categories over time</li></ul>
        <h4 style="color:{T['accent_primary']};margin-top:18px;">Clinical Tab</h4>
        <p>Analyze clinical outcomes including tumor measurements, vital signs and patient study timelines.</p>
        <ul style="color:{T['text_secondary']};"><li>Spider plots: Tumor diameter and % change from baseline</li>
        <li>Waterfall chart: Best change from baseline per subject</li>
        <li>Data listing: Ocular Ultrasound B and A Scans</li>
        <li>Box plot: Systolic BP by Event Group and Event with statistics</li>
        <li>Swimmer plot: Time on study events by subject</li></ul>
    </div>
    """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════
#                       OPERATIONAL
# ═══════════════════════════════════════════════════════════════
elif active_tab == "Operational":
    wbp = wp_bp(); wpd = wp_pd(); wsq = wp_sq()

    a = session.sql(f"SELECT COUNT(DISTINCT SITE_ID) AS V FROM {DB}.IDE196009_BASICPATIENTSANDSITEDATA_VW WHERE INITIAL_ACTIVATION_DATE IS NOT NULL {wbp}").to_pandas()['V'].iloc[0]
    e = session.sql(f"SELECT COUNT(DISTINCT SUBJECT_NUMBER) AS V FROM {DB}.IDE196009_BASICPATIENTSANDSITEDATA_VW WHERE ENROLLMENT_DATE IS NOT NULL {wbp}").to_pandas()['V'].iloc[0]
    q = session.sql(f"SELECT COUNT(DISTINCT QUERYID) AS V FROM {DB}.IDE196009_SYS_Q_SIL_VW WHERE EGROUP NOT IN ('Adverse Events','Logs') {wsq}").to_pandas()['V'].iloc[0]

    k1,k2,k3 = st.columns(3)
    for col,val,lbl in [(k1,int(a),"Active Sites"),(k2,int(e),"Enrolled Count"),(k3,int(q),"Total Query Count")]:
        col.markdown(f'<div class="kpi-card"><div class="kpi-value">{val:,}</div><div class="kpi-label">{lbl}</div></div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    @st.fragment
    def op_c1():
        st.markdown('<div class="sec-hdr">Frequency of Issue/PD Categories Over Time</div>', unsafe_allow_html=True)
        d = session.sql(f"""SELECT DATE_TRUNC('MONTH',DATE_OF_ISSUE) AS MONTH, ISSUE_CATEGORY, COUNT(*) AS COUNT
            FROM {DB}.IDE196009_CENTRAL_PROTOCOL_DEVIATION_TRACKER_VW
            WHERE DATE_OF_ISSUE IS NOT NULL AND ISSUE_CATEGORY IS NOT NULL {wpd}
            GROUP BY 1,2 ORDER BY 1""").to_pandas()
        fig = px.line(d, x='MONTH', y='COUNT', color='ISSUE_CATEGORY', markers=True, text='COUNT',
                      color_discrete_sequence=CHART_COLORS)
        fig.update_traces(textposition='top center', textfont_size=9)
        fig.update_layout(**_layout(xaxis_title='Date of Issue', yaxis_title='Issue Category Count',
                          legend=dict(orientation='h',yanchor='bottom',y=-0.35,font=dict(size=9)), height=420))
        st.plotly_chart(fig, use_container_width=True, config={'scrollZoom': False, 'displayModeBar': False})
        with st.expander("View Data"): st.dataframe(d, use_container_width=True)
    op_c1()

    c1,c2 = st.columns([3,2])
    with c1:
        @st.fragment
        def op_c2():
            st.markdown('<div class="sec-hdr">Issue/PD Counts By Site</div>', unsafe_allow_html=True)
            d = session.sql(f"""SELECT 'Site-' || CAST(SITE_NO AS VARCHAR) AS SITE_NO, COUNT(*) AS COUNT
                FROM {DB}.IDE196009_CENTRAL_PROTOCOL_DEVIATION_TRACKER_VW WHERE 1=1 {wpd}
                GROUP BY SITE_NO ORDER BY COUNT DESC LIMIT {int(F['op_topn'])}""").to_pandas()
            # SITE_NO is now a string so Plotly treats it as categorical text, not numeric
            fig = px.bar(d, x='SITE_NO', y='COUNT', text='COUNT', color_discrete_sequence=[T['accent_primary']])
            fig.update_traces(textposition='outside', textfont_size=9, marker=dict(cornerradius=5))
            fig.update_layout(**_layout(xaxis_title='Site No', yaxis_title='Issue Count', height=420,
                              xaxis=dict(tickangle=-45, tickfont=dict(size=8), type='category')))
            st.plotly_chart(fig, use_container_width=True, config={'scrollZoom': False, 'displayModeBar': False})
            with st.expander("View Data"): st.dataframe(d, use_container_width=True)
        op_c2()
    with c2:
        @st.fragment
        def op_c3():
            st.markdown('<div class="sec-hdr">Issue/PD Counts By Duration Open</div>', unsafe_allow_html=True)
            d = session.sql(f"""SELECT CASE
                    WHEN DATE_OF_ISSUE IS NULL THEN 'date not found'
                    WHEN DATEDIFF('day',DATE_OF_ISSUE,CURRENT_DATE)<=30 THEN '0-30'
                    WHEN DATEDIFF('day',DATE_OF_ISSUE,CURRENT_DATE)<=60 THEN '31-60'
                    WHEN DATEDIFF('day',DATE_OF_ISSUE,CURRENT_DATE)<=90 THEN '61-90'
                    ELSE '>90' END AS BUCKET, COUNT(*) AS COUNT
                FROM {DB}.IDE196009_CENTRAL_PROTOCOL_DEVIATION_TRACKER_VW
                WHERE DATE_RESOLVED IS NULL AND DATE_CLOSED IS NULL {wpd} GROUP BY 1""").to_pandas()
            fig = px.pie(d, values='COUNT', names='BUCKET', hole=.5, color_discrete_sequence=CHART_COLORS)
            fig.update_traces(textinfo='label+value', textfont_size=11)
            fig.update_layout(**_layout(height=400, showlegend=True, legend=dict(orientation='h',yanchor='bottom',y=-0.25)))
            st.plotly_chart(fig, use_container_width=True, config={'scrollZoom': False, 'displayModeBar': False})
            with st.expander("View Data"): st.dataframe(d, use_container_width=True)
        op_c3()

    c3,c4 = st.columns([3,2])
    with c3:
        @st.fragment
        def op_c4():
            st.markdown('<div class="sec-hdr">Issue/PD Counts By Category</div>', unsafe_allow_html=True)
            d = session.sql(f"""SELECT ISSUE_CATEGORY, COUNT(*) AS COUNT
                FROM {DB}.IDE196009_CENTRAL_PROTOCOL_DEVIATION_TRACKER_VW WHERE 1=1 {wpd}
                GROUP BY ISSUE_CATEGORY ORDER BY COUNT ASC""").to_pandas()
            fig = px.bar(d, y='ISSUE_CATEGORY', x='COUNT', orientation='h', text='COUNT',
                         color_discrete_sequence=[T['accent_primary']])
            fig.update_traces(textposition='outside', textfont_size=9, marker=dict(cornerradius=5))
            fig.update_layout(**_layout(xaxis_title='Count', yaxis_title='Issue Category', height=420))
            st.plotly_chart(fig, use_container_width=True, config={'scrollZoom': False, 'displayModeBar': False})
            with st.expander("View Data"): st.dataframe(d, use_container_width=True)
        op_c4()
    with c4:
        @st.fragment
        def op_c5():
            st.markdown('<div class="sec-hdr">Issue/PD Counts By Status</div>', unsafe_allow_html=True)
            d = session.sql(f"""SELECT CASE
                    WHEN DATE_CLOSED IS NULL AND DATE_RESOLVED IS NOT NULL THEN 'RESOLVED'
                    WHEN DATE_CLOSED IS NOT NULL AND DATE_RESOLVED IS NULL THEN 'CLOSED'
                    WHEN DATE_CLOSED IS NULL AND DATE_RESOLVED IS NULL THEN 'OPEN'
                    ELSE 'CLOSED' END AS STATUS, COUNT(*) AS COUNT
                FROM {DB}.IDE196009_CENTRAL_PROTOCOL_DEVIATION_TRACKER_VW WHERE 1=1 {wpd} GROUP BY 1""").to_pandas()
            d['PCT'] = (d['COUNT']/d['COUNT'].sum()*100).round(2)
            cmap = {'CLOSED':CHART_COLORS[0],'OPEN':CHART_COLORS[1],'RESOLVED':CHART_COLORS[4]}
            fig = px.pie(d, values='COUNT', names='STATUS', hole=.5, color='STATUS', color_discrete_map=cmap)
            fig.update_traces(textinfo='label+value+percent', textfont_size=11)
            fig.update_layout(**_layout(height=420, showlegend=True, legend=dict(orientation='h',yanchor='bottom',y=-0.25)))
            st.plotly_chart(fig, use_container_width=True, config={'scrollZoom': False, 'displayModeBar': False})
            with st.expander("View Data"): st.dataframe(d[['STATUS','COUNT','PCT']], use_container_width=True)
        op_c5()

# ═══════════════════════════════════════════════════════════════
#                        CLINICAL
# ═══════════════════════════════════════════════════════════════
elif active_tab == "Clinical":
    wcl = wc()
    COHORT_CLR = {'Enucleation': CHART_COLORS[2], 'Plaque': CHART_COLORS[0], 'null': '#A0AEC0', '': '#A0AEC0'}

    # ── 1. Spider Plot: Absolute Tumor LBD vs Days Since First Dose ──
    @st.fragment
    def cl_c1():
        st.markdown('<div class="sec-hdr">Absolute Tumor Largest Basal Diameter - Eye vs. Days Since First Dose</div>', unsafe_allow_html=True)
        d = session.sql(f"""SELECT SUBJECT, DAYS_SINCE_FIRST_DOSE,
                TUMOR_LARGEST_BASAL_DIAMETER_EYE,
                COALESCE(PLAQUE_OR_ENUCLEATION_COHORT,'null') AS COHORT
            FROM {DB}.OCULAR_ULTRASOUND_B_AND_A_SCANS
            WHERE DAYS_SINCE_FIRST_DOSE IS NOT NULL AND TUMOR_LARGEST_BASAL_DIAMETER_EYE IS NOT NULL {wcl}
            ORDER BY SUBJECT, DAYS_SINCE_FIRST_DOSE""").to_pandas()
        fig = go.Figure()
        legend_added = set()
        for subj in d['SUBJECT'].unique():
            sd = d[d['SUBJECT']==subj].sort_values('DAYS_SINCE_FIRST_DOSE')
            cohort = sd['COHORT'].iloc[0]
            clr = COHORT_CLR.get(cohort, '#A0AEC0')
            show = cohort not in legend_added
            legend_added.add(cohort)
            fig.add_trace(go.Scatter(
                x=sd['DAYS_SINCE_FIRST_DOSE'], y=sd['TUMOR_LARGEST_BASAL_DIAMETER_EYE'],
                mode='lines+markers', marker=dict(size=3, color=clr), line=dict(width=1.2, color=clr),
                name=cohort, legendgroup=cohort, showlegend=show,
                hovertemplate=f"Subject: {subj}<br>Day: %{{x}}<br>LBD: %{{y}}<extra></extra>"
            ))
        fig.update_layout(**_layout(height=500,
                          xaxis_title='Days Since First Dose', yaxis_title='Tumor Largest Basal Diameter - Eye',
                          legend=dict(orientation='h', yanchor='bottom', y=1.02, title_text='')))
        st.plotly_chart(fig, use_container_width=True, config={'scrollZoom': False, 'displayModeBar': False})
        with st.expander("View Data"): st.dataframe(d, use_container_width=True)
    cl_c1()

    # ── 2. Spider Plot: % Change From Baseline vs Days Since First Dose ──
    @st.fragment
    def cl_c2():
        st.markdown('<div class="sec-hdr">% Change from Baseline - Tumor Largest Basal Diameter vs. Days Since First Dose</div>', unsafe_allow_html=True)
        d = session.sql(f"""SELECT SUBJECT, DAYS_SINCE_FIRST_DOSE,
                PERCENTAGE_CHANGE_FROM_BASELINE_TUMOR_LARGEST_BASAL_DIAMETER AS PCT_CHG,
                COALESCE(PLAQUE_OR_ENUCLEATION_COHORT,'null') AS COHORT
            FROM {DB}.OCULAR_ULTRASOUND_B_AND_A_SCANS
            WHERE DAYS_SINCE_FIRST_DOSE IS NOT NULL
              AND PERCENTAGE_CHANGE_FROM_BASELINE_TUMOR_LARGEST_BASAL_DIAMETER IS NOT NULL {wcl}
            ORDER BY SUBJECT, DAYS_SINCE_FIRST_DOSE""").to_pandas()
        fig = go.Figure()
        legend_added = set()
        for subj in d['SUBJECT'].unique():
            sd = d[d['SUBJECT']==subj].sort_values('DAYS_SINCE_FIRST_DOSE')
            cohort = sd['COHORT'].iloc[0]
            clr = COHORT_CLR.get(cohort, '#A0AEC0')
            show = cohort not in legend_added
            legend_added.add(cohort)
            fig.add_trace(go.Scatter(
                x=sd['DAYS_SINCE_FIRST_DOSE'], y=sd['PCT_CHG'],
                mode='lines+markers', marker=dict(size=3, color=clr), line=dict(width=1.2, color=clr),
                name=cohort, legendgroup=cohort, showlegend=show,
                hovertemplate=f"Subject: {subj}<br>Day: %{{x}}<br>%Change: %{{y}}<extra></extra>"
            ))
        fig.add_hline(y=0, line_dash="dash", line_color=T['text_secondary'], line_width=1, opacity=0.5)
        fig.update_layout(**_layout(height=500,
                          xaxis_title='Days Since First Dose',
                          yaxis_title='% Change from Baseline - Tumor Largest Basal Diameter',
                          legend=dict(orientation='h', yanchor='bottom', y=1.02, title_text='')))
        st.plotly_chart(fig, use_container_width=True, config={'scrollZoom': False, 'displayModeBar': False})
        with st.expander("View Data"): st.dataframe(d, use_container_width=True)
    cl_c2()

    # ── 3. Waterfall: % Best Change From Baseline ──
    @st.fragment
    def cl_c3():
        st.markdown('<div class="sec-hdr">% Best Change from Baseline Tumor Largest Basal Diameter</div>', unsafe_allow_html=True)
        wca = wc(scol='SUBJECT', stcol='STUDY')
        d = session.sql(f"""SELECT
                SUBJECT,
                COALESCE(PLAQUE_OR_ENUCLEATION_COHORT,'null') AS COHORT,
                MAX(DOCUMENTED_MONTHS_ON_TREATMENT) AS DOC_MONTHS,
                MAX(CASTLE_PRAME_EXPRESSION_AND_RISK_ASSESSMENT) AS PRAME,
                MIN(PERCENTAGE_CHANGE_FROM_BASELINE_TUMOR_LARGEST_BASAL_DIAMETER) AS BEST_PCT
            FROM {DB}.OCULAR_ULTRASOUND_B_AND_A_SCANS
            WHERE PERCENTAGE_CHANGE_FROM_BASELINE_TUMOR_LARGEST_BASAL_DIAMETER IS NOT NULL {wca}
            GROUP BY 1,2 ORDER BY BEST_PCT ASC""").to_pandas()
        # Sort ALL subjects together by BEST_PCT (no cohort grouping separation)
        d = d.sort_values('BEST_PCT', ascending=False).reset_index(drop=True)
        # Build figure manually so bars are all mixed by value order
        fig = go.Figure()
        for cohort, grp_clr in [('Enucleation', COHORT_CLR['Enucleation']),
                                  ('Plaque', COHORT_CLR['Plaque']),
                                  ('null', COHORT_CLR['null'])]:
            mask = d['COHORT'] == cohort
            if mask.sum() == 0:
                continue
            fig.add_trace(go.Bar(
                x=d[mask].index.astype(str), y=d[mask]['BEST_PCT'],
                name=cohort, marker_color=grp_clr,
                customdata=d[mask][['SUBJECT','DOC_MONTHS','PRAME']].values,
                hovertemplate='Subject: %{customdata[0]}<br>Months: %{customdata[1]}<br>PRAME: %{customdata[2]}<br>Best %: %{y:.2f}<extra></extra>'
            ))
        fig.add_hline(y=0, line_color=T['text_primary'], line_width=1)
        fig.update_layout(**_layout(height=520,
                          xaxis_title='Subjects (sorted by % Change)',
                          yaxis_title='Min(% Change from Baseline - Tumor LBD)',
                          xaxis=dict(showticklabels=False),
                          barmode='overlay',
                          legend=dict(orientation='h', yanchor='bottom', y=1.02, title_text='')))
        st.plotly_chart(fig, use_container_width=True, config={'scrollZoom': False, 'displayModeBar': False})
        with st.expander("View Data"): st.dataframe(d[['SUBJECT','COHORT','DOC_MONTHS','PRAME','BEST_PCT']], use_container_width=True)
    cl_c3()

    # ── 4. Data Listing: Ocular Ultrasound (B and A Scans) ──
    @st.fragment
    def cl_c4():
        st.markdown('<div class="sec-hdr">Listing - Ocular Ultrasound (B and A Scans)</div>', unsafe_allow_html=True)
        d = session.sql(f"""SELECT
                SUBJECT, SITE_NAME, EVENT_DATE, DATE_OF_COLLECTION, EVENT_GROUP,
                CASE WHEN TUMOR_LARGEST_BASAL_DIAMETER_EYE IS NOT NULL THEN 'Yes' ELSE 'No' END AS WAS_OCULAR_ULTRASOUND_PERFORMED,
                COALESCE(PLAQUE_OR_ENUCLEATION_COHORT,'') AS PLAQUE_OR_ENUCLEATION_COHORT,
                TUMOR_LARGEST_BASAL_DIAMETER_EYE,
                TUMOR_LARGEST_BASAL_DIAMETER_EYE_AT_BASELINE_OVERALL AS TUMOR_LBD_AT_BASELINE,
                PERCENTAGE_CHANGE_FROM_BASELINE_TUMOR_LARGEST_BASAL_DIAMETER AS PCT_CHG_BASELINE
            FROM {DB}.OCULAR_ULTRASOUND_B_AND_A_SCANS
            WHERE 1=1 {wcl}
            ORDER BY SUBJECT, EVENT_DATE""").to_pandas()
        st.dataframe(d, use_container_width=True, height=450)
    cl_c4()

    # ── 5. Box Plot: Systolic BP by Event Group >> Event ──
    @st.fragment
    def cl_c5():
        st.markdown('<div class="sec-hdr">Systolic BP</div>', unsafe_allow_html=True)
        toggle = st.radio("Group By", ["Event Group >> Event", "Event Group"], horizontal=True, key="bp_grp", label_visibility="collapsed")
        wcv = wc(stcol='STUDY')
        if toggle == "Event Group >> Event":
            d = session.sql(f"""SELECT SUBJECT, EVENT_GROUP, EVENT, SYSTOLIC_BLOOD_PRESSURE_TRANS
                FROM {DB}.VITAL_SIGNS
                WHERE EVENT_GROUP IS NOT NULL AND EVENT IS NOT NULL AND SYSTOLIC_BLOOD_PRESSURE_TRANS IS NOT NULL {wcv}""").to_pandas()
            d['GROUP_EVENT'] = d['EVENT_GROUP'] + ' >> ' + d['EVENT']
            xcol = 'GROUP_EVENT'
        else:
            d = session.sql(f"""SELECT SUBJECT, EVENT_GROUP, SYSTOLIC_BLOOD_PRESSURE_TRANS
                FROM {DB}.VITAL_SIGNS
                WHERE EVENT_GROUP IS NOT NULL AND SYSTOLIC_BLOOD_PRESSURE_TRANS IS NOT NULL {wcv}""").to_pandas()
            xcol = 'EVENT_GROUP'
        # Wrap long x-axis labels to multiple lines
        import textwrap as tw
        unique_labels = d[xcol].unique().tolist()
        label_map = {lbl: '<br>'.join(tw.wrap(str(lbl), 20)) for lbl in unique_labels}
        d['X_DISPLAY'] = d[xcol].map(label_map)
        fig = px.box(d, x='X_DISPLAY', y='SYSTOLIC_BLOOD_PRESSURE_TRANS',
                     color_discrete_sequence=[T['accent_primary']])
        fig.add_hline(y=120, line_dash="dash", line_color='#E53E3E',
                      annotation_text="120.00", annotation_position="right",
                      annotation_font=dict(color='#E53E3E', size=11))
        fig.update_layout(**_layout(height=580, xaxis_title='Event Group >> Event',
                          yaxis_title='Systolic Blood Pressure',
                          xaxis=dict(tickangle=0, tickfont=dict(size=8))))
        st.plotly_chart(fig, use_container_width=True, config={'scrollZoom': False, 'displayModeBar': False})

        # Summary statistics table below box plot
        st.markdown("**Summary Statistics**")
        summary = d.groupby(xcol)['SYSTOLIC_BLOOD_PRESSURE_TRANS'].agg(
            Count='count',
            Median=lambda x: x.median(),
            Min='min',
            Max='max'
        ).reset_index()
        q1 = d.groupby(xcol)['SYSTOLIC_BLOOD_PRESSURE_TRANS'].quantile(0.25).reset_index()
        q3 = d.groupby(xcol)['SYSTOLIC_BLOOD_PRESSURE_TRANS'].quantile(0.75).reset_index()
        q1.columns = [xcol, 'Q1']
        q3.columns = [xcol, 'Q3']
        summary = summary.merge(q1, on=xcol).merge(q3, on=xcol)
        summary['IQR'] = summary['Q3'] - summary['Q1']
        summary['Lower'] = summary['Q1'] - 1.5 * summary['IQR']
        summary['Upper'] = summary['Q3'] + 1.5 * summary['IQR']
        outlier_counts = []
        for _, row in summary.iterrows():
            grp_data = d[d[xcol]==row[xcol]]['SYSTOLIC_BLOOD_PRESSURE_TRANS']
            outlier_counts.append(int(((grp_data < row['Lower']) | (grp_data > row['Upper'])).sum()))
        summary['Outliers'] = outlier_counts
        st.dataframe(summary[[xcol, 'Count', 'Median', 'Outliers']], use_container_width=True, height=300)
    cl_c5()

    # ── 6. Swimmer Plot: Time on Study Events – split Plaque / Enucleation ──
    @st.fragment
    def cl_c6():
        st.markdown('<div class="sec-hdr">Plaque or Enucleation Cohort, Max Study Days, Subject vs. Study Day</div>', unsafe_allow_html=True)
        wct = wc(ccol='STUDY_COUNTRY', stcol='STUDY')
        d = session.sql(f"""SELECT SUBJECT, STUDY_DAY, MAX_DAYS_ON_STUDY,
                COALESCE(PLAQUE_OR_ENUCLEATION_COHORT,'Unknown') AS COHORT,
                EVENT_GROUP, EVENT_DATE
            FROM {DB}.TIME_ON_STUDY_EVENTS_DEMO
            WHERE SUBJECT IS NOT NULL AND STUDY_DAY IS NOT NULL AND MAX_DAYS_ON_STUDY IS NOT NULL {wct}
            ORDER BY SUBJECT, STUDY_DAY""").to_pandas()

        # Map event groups to marker symbols
        eg_list = sorted(d['EVENT_GROUP'].dropna().unique().tolist())
        symbols = ['square','circle','diamond','triangle-up','triangle-down','cross','x',
                    'star','hexagram','pentagon','hourglass','bowtie','circle-open','square-open',
                    'diamond-open','triangle-up-open']
        eg_sym = {eg: symbols[i % len(symbols)] for i, eg in enumerate(eg_list)}

        def _make_swimmer(subset_df, title_suffix):
            sm = subset_df.groupby('SUBJECT')['MAX_DAYS_ON_STUDY'].max().reset_index()
            sm = sm.sort_values('MAX_DAYS_ON_STUDY', ascending=False).head(15)
            top_subjects = sm['SUBJECT'].tolist()
            sd = subset_df[subset_df['SUBJECT'].isin(top_subjects)].copy()
            sorder = sm.sort_values('MAX_DAYS_ON_STUDY', ascending=True)['SUBJECT'].tolist()
            fig = go.Figure()
            for subj in sorder:
                ds = sd[sd['SUBJECT']==subj]
                max_day = ds['MAX_DAYS_ON_STUDY'].max()
                fig.add_trace(go.Scatter(
                    x=[0, max_day], y=[subj, subj], mode='lines',
                    line=dict(color='rgba(255,255,255,0.12)', width=8), showlegend=False, hoverinfo='skip'))
            drawn_eg = set()
            for _, row in sd.iterrows():
                eg = row['EVENT_GROUP'] if pd.notna(row['EVENT_GROUP']) else 'Unknown'
                cohort = row['COHORT']
                show_eg = eg not in drawn_eg
                drawn_eg.add(eg)
                fig.add_trace(go.Scatter(
                    x=[row['STUDY_DAY']], y=[row['SUBJECT']], mode='markers',
                    marker=dict(size=9, color=COHORT_CLR.get(cohort, '#A0AEC0'),
                                symbol=eg_sym.get(eg, 'circle'),
                                line=dict(width=0.5, color=T['text_primary'])),
                    name=eg, legendgroup=eg, showlegend=show_eg,
                    hovertemplate=f"Subject: {row['SUBJECT']}<br>Day: {row['STUDY_DAY']}<br>Event: {eg}<extra></extra>"
                ))
            fig.update_layout(**_layout(
                height=max(500, len(sorder)*28),
                title_text=f'<b>{title_suffix}</b> – Top 15 by Study Duration',
                title_font=dict(size=13, color=T['text_primary']),
                xaxis_title='Study Day', yaxis_title='Subject',
                yaxis=dict(categoryorder='array', categoryarray=sorder, tickfont=dict(size=8)),
                legend=dict(orientation='v', x=1.01, y=1, font=dict(size=8), title_text='Event Group')
            ))
            return fig

        plaque_df = d[d['COHORT'] == 'Plaque']
        enuc_df = d[d['COHORT'] == 'Enucleation']
        sw_col1, sw_col2 = st.columns(2)
        with sw_col1:
            if not plaque_df.empty:
                st.plotly_chart(_make_swimmer(plaque_df, 'Plaque'), use_container_width=True,
                                config={'scrollZoom': False, 'displayModeBar': False})
            else:
                st.info('No Plaque data available.')
        with sw_col2:
            if not enuc_df.empty:
                st.plotly_chart(_make_swimmer(enuc_df, 'Enucleation'), use_container_width=True,
                                config={'scrollZoom': False, 'displayModeBar': False})
            else:
                st.info('No Enucleation data available.')
        with st.expander("View Data"): st.dataframe(d, use_container_width=True)
    cl_c6()

# ═══════════════════════════════════════════════════════════════
#                        CUSTOM
# ═══════════════════════════════════════════════════════════════
elif active_tab == "Custom":
    # ── Schema: table → [(column, dtype)] ──
    _SCHEMA = {
        'IDE196009_BASICPATIENTSANDSITEDATA_VW': [
            ('COUNTRY','TEXT'),('SITE_ID','NUMBER'),('STUDY_ID','TEXT'),
            ('ENROLLMENT_DATE','DATE'),('INITIAL_ACTIVATION_DATE','DATE'),
            ('SUBJECT_NUMBER','TEXT'),
        ],
        'IDE196009_CENTRAL_PROTOCOL_DEVIATION_TRACKER_VW': [
            ('DATE_CLOSED','DATE'),('DATE_RESOLVED','DATE'),('SITE_NO','NUMBER'),
            ('STUDY_ID','TEXT'),('PD','TEXT'),('DATE_OF_ISSUE','DATE'),
            ('ISSUE','TEXT'),('COUNTRY','TEXT'),('SUBJECT_NO','TEXT'),
            ('ISSUE_CATEGORY','TEXT'),
        ],
        'IDE196009_SYS_Q_SIL_VW': [
            ('STUDYID','TEXT'),('SITENUM','NUMBER'),('EGROUP','TEXT'),
            ('CREATED','TIMESTAMP_NTZ'),('COUNTRY','TEXT'),('SUBJID','TEXT'),
            ('QUERYID','TEXT'),
        ],
        'OCULAR_ULTRASOUND_B_AND_A_SCANS': [
            ('SUBJECT','TEXT'),('SITE_NAME','TEXT'),('EVENT_DATE','DATE'),
            ('EVENT_GROUP','TEXT'),('COUNTRY','TEXT'),('STUDY','TEXT'),
            ('PLAQUE_OR_ENUCLEATION_COHORT','TEXT'),
            ('TUMOR_LARGEST_BASAL_DIAMETER_EYE','NUMBER'),
            ('TUMOR_LARGEST_BASAL_DIAMETER_EYE_AT_BASELINE_OVERALL','NUMBER'),
            ('PERCENTAGE_CHANGE_FROM_BASELINE_TUMOR_LARGEST_BASAL_DIAMETER','NUMBER'),
            ('DAYS_SINCE_FIRST_DOSE','NUMBER'),
            ('DOCUMENTED_MONTHS_ON_TREATMENT','NUMBER'),
            ('TUMOR_LARGEST_BASAL_DIAMETER','NUMBER'),
            ('TUMOR_PERPENDICULAR_BASAL_DIAMETER','NUMBER'),
            ('CASTLE_PRAME_EXPRESSION_AND_RISK_ASSESSMENT','TEXT'),
            ('BASELINE_FLAG','TEXT'),
        ],
        'OCULAR_ULTRASOUND_B_AND_A_SCANS_AGGREGATED': [
            ('SUBJECT','TEXT'),('SITE_NAME','TEXT'),('EVENT_GROUP','TEXT'),
            ('EVENT','TEXT'),('EVENT_DATE','DATE'),
            ('PLAQUE_OR_ENUCLEATION_COHORT','TEXT'),
            ('TUMOR_LARGEST_BASAL_DIAMETER','NUMBER'),
            ('TUMOR_THICKNESS_APEX_HEIGHT','NUMBER'),
            ('TUMOR_LARGEST_BASAL_DIAMETER_EYE_AT_BASELINE_OVERALL','NUMBER'),
            ('PERCENT_CHANGE_FROM_BASELINE_TUMOR_LARGEST_BASAL_DIAMETER','NUMBER'),
            ('TUMOR_CIRCUMFERENTIAL_DIAMETER','NUMBER'),
            ('TUMOR_DISTANCE_TO_FOVEA','NUMBER'),
            ('TUMOR_DISTANCE_TO_OPTIC_NERVE','NUMBER'),
            ('TUMOR_RADIAL_DIAMETER','NUMBER'),
        ],
        'VITAL_SIGNS': [
            ('SUBJECT','TEXT'),('SITE_NAME','TEXT'),('EVENT_GROUP','TEXT'),
            ('EVENT','TEXT'),('EVENT_DATE','DATE'),('COUNTRY','TEXT'),
            ('STUDY','TEXT'),('PLAQUE_OR_ENUCLEATION_COHORT','TEXT'),
            ('GENDER','TEXT'),('RACE','TEXT'),('AGE_CATEGORY','TEXT'),
            ('SYSTOLIC_BLOOD_PRESSURE_TRANS','NUMBER'),
            ('DIASTOLIC_BLOOD_PRESSURE_TRANS','NUMBER'),
            ('HEART_RATE_TRANS','NUMBER'),('RESPIRATORY_RATE_TRANS','NUMBER'),
            ('TEMPERATURE_TRANS','NUMBER'),
            ('SYSTOLIC_BLOOD_PRESSURE','NUMBER'),
            ('DIASTOLIC_BLOOD_PRESSURE','NUMBER'),
            ('HEART_RATE','NUMBER'),('RESPIRATORY_RATE','NUMBER'),
            ('TEMPERATURE','NUMBER'),('DAYS_ON_STUDY','NUMBER'),
            ('DOCUMENTED_MONTHS_ON_TREATMENT','NUMBER'),
        ],
        'TIME_ON_STUDY_EVENTS_DEMO': [
            ('SUBJECT','TEXT'),('STUDY','TEXT'),('EVENT_GROUP','TEXT'),
            ('EVENT','TEXT'),('STUDY_DAY','NUMBER'),
            ('MAX_DAYS_ON_STUDY','NUMBER'),
            ('PLAQUE_OR_ENUCLEATION_COHORT','TEXT'),
            ('STUDY_COUNTRY','TEXT'),('STUDY_SITE_NUMBER','NUMBER'),
            ('EVENT_GROUP_SEQUENCE','NUMBER'),
        ],
        'SITE_AND_ENROLL_COUNT_VW': [
            ('COUNTRY','TEXT'),('SITE_ID','NUMBER'),
            ('CALENDAR_MONTH','DATE'),
            ('ENROLL_COUNT','NUMBER'),('SITE_COUNT','NUMBER'),
        ],
    }

    def _cols_num(t): return [c for c,d in _SCHEMA.get(t,[]) if d=='NUMBER']
    def _cols_cat(t): return [c for c,d in _SCHEMA.get(t,[]) if d=='TEXT']
    def _cols_date(t): return [c for c,d in _SCHEMA.get(t,[]) if d in ('DATE','TIMESTAMP_NTZ')]
    def _cols_all(t): return [c for c,_ in _SCHEMA.get(t,[])]

    # ── Domain-based joined data sources ──
    # (sql_expr, dtype, display_label)
    _DOMAINS = {
        'Operational (Joined)': {
            'from': f"""{DB}.IDE196009_BASICPATIENTSANDSITEDATA_VW bp
 LEFT JOIN {DB}.IDE196009_CENTRAL_PROTOCOL_DEVIATION_TRACKER_VW pd
   ON bp.STUDY_ID = pd.STUDY_ID AND bp.COUNTRY = pd.COUNTRY
 LEFT JOIN {DB}.IDE196009_SYS_Q_SIL_VW sq
   ON bp.STUDY_ID = sq.STUDYID AND bp.COUNTRY = sq.COUNTRY
 LEFT JOIN {DB}.SITE_AND_ENROLL_COUNT_VW se
   ON bp.COUNTRY = se.COUNTRY AND bp.SITE_ID = se.SITE_ID""",
            'columns': [
                ('bp.COUNTRY','TEXT','Country'),
                ('bp.SITE_ID','NUMBER','Site ID'),
                ('bp.STUDY_ID','TEXT','Study ID'),
                ('bp.ENROLLMENT_DATE','DATE','Enrollment Date'),
                ('bp.INITIAL_ACTIVATION_DATE','DATE','Activation Date'),
                ('bp.SUBJECT_NUMBER','TEXT','Subject Number'),
                ('pd.ISSUE_CATEGORY','TEXT','Issue Category'),
                ('pd.DATE_OF_ISSUE','DATE','Date of Issue'),
                ('pd.DATE_CLOSED','DATE','Date Closed'),
                ('pd.DATE_RESOLVED','DATE','Date Resolved'),
                ('pd.SITE_NO','NUMBER','Site No (PD)'),
                ('pd.ISSUE','TEXT','Issue'),
                ('pd.PD','TEXT','PD'),
                ('pd.SUBJECT_NO','TEXT','Subject No (PD)'),
                ('sq.EGROUP','TEXT','Event Group (Query)'),
                ('sq.QUERYID','TEXT','Query ID'),
                ('sq.SITENUM','NUMBER','Site Num (Query)'),
                ('se.CALENDAR_MONTH','DATE','Calendar Month'),
                ('se.ENROLL_COUNT','NUMBER','Enroll Count'),
                ('se.SITE_COUNT','NUMBER','Site Count'),
                # ── Derived metrics ──
                ('1','NUMBER','Record Count'),
                ("CASE WHEN pd.DATE_RESOLVED IS NULL AND pd.DATE_CLOSED IS NULL THEN 1 ELSE 0 END",'NUMBER','Open Issue Flag'),
                ("CASE WHEN pd.DATE_CLOSED IS NOT NULL THEN 1 ELSE 0 END",'NUMBER','Closed Issue Flag'),
                ("CASE WHEN pd.DATE_RESOLVED IS NOT NULL AND pd.DATE_CLOSED IS NULL THEN 1 ELSE 0 END",'NUMBER','Resolved Issue Flag'),
                ("DATEDIFF('day', pd.DATE_OF_ISSUE, COALESCE(pd.DATE_RESOLVED, CURRENT_DATE()))",'NUMBER','Days to Resolution'),
                ("CASE WHEN pd.DATE_RESOLVED IS NULL AND pd.DATE_CLOSED IS NULL AND DATEDIFF('day', pd.DATE_OF_ISSUE, CURRENT_DATE()) <= 30 THEN 1 ELSE 0 END",'NUMBER','Duration 0-30 Days Flag'),
                ("CASE WHEN pd.DATE_RESOLVED IS NULL AND pd.DATE_CLOSED IS NULL AND DATEDIFF('day', pd.DATE_OF_ISSUE, CURRENT_DATE()) BETWEEN 31 AND 60 THEN 1 ELSE 0 END",'NUMBER','Duration 31-60 Days Flag'),
                ("CASE WHEN pd.DATE_RESOLVED IS NULL AND pd.DATE_CLOSED IS NULL AND DATEDIFF('day', pd.DATE_OF_ISSUE, CURRENT_DATE()) BETWEEN 61 AND 90 THEN 1 ELSE 0 END",'NUMBER','Duration 61-90 Days Flag'),
                ("CASE WHEN pd.DATE_RESOLVED IS NULL AND pd.DATE_CLOSED IS NULL AND DATEDIFF('day', pd.DATE_OF_ISSUE, CURRENT_DATE()) > 90 THEN 1 ELSE 0 END",'NUMBER','Duration >90 Days Flag'),
            ],
        },
        'Clinical (Joined)': {
            'from': f"""{DB}.OCULAR_ULTRASOUND_B_AND_A_SCANS ou
 LEFT JOIN {DB}.VITAL_SIGNS vs
   ON ou.SUBJECT = vs.SUBJECT AND ou.STUDY = vs.STUDY
 LEFT JOIN {DB}.TIME_ON_STUDY_EVENTS_DEMO ts
   ON ou.SUBJECT = ts.SUBJECT AND ou.STUDY = ts.STUDY
 LEFT JOIN {DB}.OCULAR_ULTRASOUND_B_AND_A_SCANS_AGGREGATED oua
   ON ou.SUBJECT = oua.SUBJECT AND ou.EVENT_GROUP = oua.EVENT_GROUP""",
            'columns': [
                ('ou.SUBJECT','TEXT','Subject'),
                ('ou.SITE_NAME','TEXT','Site Name'),
                ('ou.EVENT_GROUP','TEXT','Event Group (Ocular)'),
                ('ou.COUNTRY','TEXT','Country'),
                ('ou.STUDY','TEXT','Study'),
                ('ou.PLAQUE_OR_ENUCLEATION_COHORT','TEXT','Cohort'),
                ('ou.TUMOR_LARGEST_BASAL_DIAMETER_EYE','NUMBER','Tumor LBD Eye'),
                ('ou.TUMOR_LARGEST_BASAL_DIAMETER_EYE_AT_BASELINE_OVERALL','NUMBER','Tumor LBD Baseline'),
                ('ou.PERCENTAGE_CHANGE_FROM_BASELINE_TUMOR_LARGEST_BASAL_DIAMETER','NUMBER','% Change Baseline LBD'),
                ('ou.DAYS_SINCE_FIRST_DOSE','NUMBER','Days Since First Dose'),
                ('ou.DOCUMENTED_MONTHS_ON_TREATMENT','NUMBER','Months on Treatment'),
                ('ou.TUMOR_LARGEST_BASAL_DIAMETER','NUMBER','Tumor LBD'),
                ('ou.TUMOR_PERPENDICULAR_BASAL_DIAMETER','NUMBER','Tumor Perp Diameter'),
                ('ou.CASTLE_PRAME_EXPRESSION_AND_RISK_ASSESSMENT','TEXT','PRAME Risk'),
                ('ou.BASELINE_FLAG','TEXT','Baseline Flag'),
                # ── Derived metrics ──
                ('1','NUMBER','Record Count'),
                ('vs.SYSTOLIC_BLOOD_PRESSURE_TRANS','NUMBER','Systolic BP'),
                ('vs.DIASTOLIC_BLOOD_PRESSURE_TRANS','NUMBER','Diastolic BP'),
                ('vs.HEART_RATE_TRANS','NUMBER','Heart Rate'),
                ('vs.RESPIRATORY_RATE_TRANS','NUMBER','Respiratory Rate'),
                ('vs.TEMPERATURE_TRANS','NUMBER','Temperature'),
                ('vs.GENDER','TEXT','Gender'),
                ('vs.RACE','TEXT','Race'),
                ('vs.AGE_CATEGORY','TEXT','Age Category'),
                ('vs.DAYS_ON_STUDY','NUMBER','Days on Study (Vitals)'),
                ('ts.STUDY_DAY','NUMBER','Study Day'),
                ('ts.MAX_DAYS_ON_STUDY','NUMBER','Max Days on Study'),
                ('ts.EVENT_GROUP','TEXT','Event Group (TimeStudy)'),
                ('ts.STUDY_COUNTRY','TEXT','Study Country'),
                ('oua.TUMOR_THICKNESS_APEX_HEIGHT','NUMBER','Tumor Thickness'),
                ('oua.TUMOR_CIRCUMFERENTIAL_DIAMETER','NUMBER','Tumor Circumferential Diam'),
                ('oua.TUMOR_DISTANCE_TO_FOVEA','NUMBER','Tumor Dist to Fovea'),
                ('oua.TUMOR_DISTANCE_TO_OPTIC_NERVE','NUMBER','Tumor Dist to Optic Nerve'),
                ('oua.TUMOR_RADIAL_DIAMETER','NUMBER','Tumor Radial Diameter'),
            ],
        },
    }

    def _dom_num(d): return [(s,l) for s,t,l in _DOMAINS[d]['columns'] if t=='NUMBER']
    def _dom_cat(d): return [(s,l) for s,t,l in _DOMAINS[d]['columns'] if t=='TEXT']
    def _dom_date(d): return [(s,l) for s,t,l in _DOMAINS[d]['columns'] if t in ('DATE','TIMESTAMP_NTZ')]
    def _dom_all(d): return [(s,l) for s,_,l in _DOMAINS[d]['columns']]

    _PLOT_TYPES = [
        'Bar (Vertical)', 'Bar (Horizontal)', 'Line', 'Area', 'Scatter',
        'Pie', 'Donut', 'Box', 'Violin', 'Histogram',
        'Heatmap', 'Waterfall', 'Radar / Spider', 'Funnel', 'Swimmer',
    ]

    # ── Predefined KPI queries ──
    _KPI_DEFS = {
        'Site Activation Count': f"SELECT COUNT(DISTINCT SITE_ID) AS V FROM {DB}.IDE196009_BASICPATIENTSANDSITEDATA_VW WHERE INITIAL_ACTIVATION_DATE IS NOT NULL",
        'Enrolled Count': f"SELECT COUNT(DISTINCT SUBJECT_NUMBER) AS V FROM {DB}.IDE196009_BASICPATIENTSANDSITEDATA_VW WHERE ENROLLMENT_DATE IS NOT NULL",
        'Query Count': f"SELECT COUNT(DISTINCT QUERYID) AS V FROM {DB}.IDE196009_SYS_Q_SIL_VW WHERE EGROUP NOT IN ('Adverse Events','Logs')",
        'Total Issues / PDs': f"SELECT COUNT(*) AS V FROM {DB}.IDE196009_CENTRAL_PROTOCOL_DEVIATION_TRACKER_VW",
        'Open Issues': f"SELECT COUNT(*) AS V FROM {DB}.IDE196009_CENTRAL_PROTOCOL_DEVIATION_TRACKER_VW WHERE DATE_RESOLVED IS NULL AND DATE_CLOSED IS NULL",
        'Closed Issues': f"SELECT COUNT(*) AS V FROM {DB}.IDE196009_CENTRAL_PROTOCOL_DEVIATION_TRACKER_VW WHERE DATE_CLOSED IS NOT NULL",
        'Resolved Issues': f"SELECT COUNT(*) AS V FROM {DB}.IDE196009_CENTRAL_PROTOCOL_DEVIATION_TRACKER_VW WHERE DATE_RESOLVED IS NOT NULL AND DATE_CLOSED IS NULL",
        'Issue Categories Count': f"SELECT COUNT(DISTINCT ISSUE_CATEGORY) AS V FROM {DB}.IDE196009_CENTRAL_PROTOCOL_DEVIATION_TRACKER_VW WHERE ISSUE_CATEGORY IS NOT NULL",
        'Sites with Issues': f"SELECT COUNT(DISTINCT SITE_NO) AS V FROM {DB}.IDE196009_CENTRAL_PROTOCOL_DEVIATION_TRACKER_VW WHERE SITE_NO IS NOT NULL",
        'Avg Days to Resolution': f"SELECT ROUND(AVG(DATEDIFF('day',DATE_OF_ISSUE,DATE_RESOLVED)),1) AS V FROM {DB}.IDE196009_CENTRAL_PROTOCOL_DEVIATION_TRACKER_VW WHERE DATE_OF_ISSUE IS NOT NULL AND DATE_RESOLVED IS NOT NULL",
        'Total Clinical Subjects': f"SELECT COUNT(DISTINCT SUBJECT) AS V FROM {DB}.OCULAR_ULTRASOUND_B_AND_A_SCANS WHERE SUBJECT IS NOT NULL",
        'Avg Tumor LBD': f"SELECT ROUND(AVG(TUMOR_LARGEST_BASAL_DIAMETER_EYE),2) AS V FROM {DB}.OCULAR_ULTRASOUND_B_AND_A_SCANS WHERE TUMOR_LARGEST_BASAL_DIAMETER_EYE IS NOT NULL",
        'Avg % Change from Baseline': f"SELECT ROUND(AVG(PERCENTAGE_CHANGE_FROM_BASELINE_TUMOR_LARGEST_BASAL_DIAMETER),2) AS V FROM {DB}.OCULAR_ULTRASOUND_B_AND_A_SCANS WHERE PERCENTAGE_CHANGE_FROM_BASELINE_TUMOR_LARGEST_BASAL_DIAMETER IS NOT NULL",
        'Plaque Cohort Count': f"SELECT COUNT(DISTINCT SUBJECT) AS V FROM {DB}.OCULAR_ULTRASOUND_B_AND_A_SCANS WHERE PLAQUE_OR_ENUCLEATION_COHORT='Plaque'",
        'Enucleation Cohort Count': f"SELECT COUNT(DISTINCT SUBJECT) AS V FROM {DB}.OCULAR_ULTRASOUND_B_AND_A_SCANS WHERE PLAQUE_OR_ENUCLEATION_COHORT='Enucleation'",
        'Avg Systolic BP': f"SELECT ROUND(AVG(SYSTOLIC_BLOOD_PRESSURE_TRANS),2) AS V FROM {DB}.VITAL_SIGNS WHERE SYSTOLIC_BLOOD_PRESSURE_TRANS IS NOT NULL",
        'Avg Diastolic BP': f"SELECT ROUND(AVG(DIASTOLIC_BLOOD_PRESSURE_TRANS),2) AS V FROM {DB}.VITAL_SIGNS WHERE DIASTOLIC_BLOOD_PRESSURE_TRANS IS NOT NULL",
        'Avg Heart Rate': f"SELECT ROUND(AVG(HEART_RATE_TRANS),2) AS V FROM {DB}.VITAL_SIGNS WHERE HEART_RATE_TRANS IS NOT NULL",
        'Avg Max Days on Study': f"SELECT ROUND(AVG(MAX_DAYS_ON_STUDY),1) AS V FROM {DB}.TIME_ON_STUDY_EVENTS_DEMO WHERE MAX_DAYS_ON_STUDY IS NOT NULL",
    }

    # ── Add Plot dialog ──
    @st.dialog("Add Custom Plot", width="large")
    def _cust_add_plot_dlg():
        src_options = list(_SCHEMA.keys()) + list(_DOMAINS.keys())
        src = st.selectbox("Data Source", src_options, key='_cp_src',
                           help="Pick a single table OR a joined domain for cross-table columns")
        is_joined = src in _DOMAINS
        pt = st.selectbox("Plot Type", _PLOT_TYPES, key='_cp_pt')

        # Build column lists depending on mode
        if is_joined:
            # labels shown in UI, sql_exprs stored in config
            _all = _dom_all(src);  _num = _dom_num(src)
            _cat = _dom_cat(src);  _date = _dom_date(src)
            all_labels = [l for _,l in _all];   all_map = {l:s for s,l in _all}
            num_labels = [l for _,l in _num];   num_map = {l:s for s,l in _num}
            cat_labels = [l for _,l in _cat];   cat_map = {l:s for s,l in _cat}
            date_labels = [l for _,l in _date]; date_map = {l:s for s,l in _date}
        else:
            all_labels = _cols_all(src);  all_map = {c:c for c in all_labels}
            num_labels = _cols_num(src);  num_map = {c:c for c in num_labels}
            cat_labels = _cols_cat(src);  cat_map = {c:c for c in cat_labels}
            date_labels = _cols_date(src); date_map = {c:c for c in date_labels}

        cfg = {'table': src, 'plot_type': pt}
        if is_joined:
            cfg['joined'] = True
            cfg['from_clause'] = _DOMAINS[src]['from']

        # Helper: pick column, store sql + label
        def _pick(label, opts_labels, opts_map, key):
            if not opts_labels:
                st.warning(f"No suitable columns for {label}"); return None, None
            lbl = st.selectbox(label, opts_labels, key=key)
            return opts_map[lbl], lbl

        if pt in ('Bar (Vertical)','Bar (Horizontal)','Line','Area','Waterfall','Funnel'):
            cfg['x'], cfg['x_label'] = _pick("X Axis", all_labels, all_map, '_cp_x')
            cfg['y'], cfg['y_label'] = _pick("Y Axis (numeric)", num_labels, num_map, '_cp_y')
            cfg['agg'] = st.selectbox("Aggregation", ['SUM','AVG','COUNT','MIN','MAX'], key='_cp_agg')
            if pt in ('Line','Bar (Vertical)','Bar (Horizontal)','Area'):
                clbl = st.selectbox("Color / Group By (optional)", ['None']+cat_labels, key='_cp_clr')
                if clbl != 'None':
                    cfg['color'] = cat_map[clbl]; cfg['color_label'] = clbl
                else:
                    cfg['color'] = None

        elif pt == 'Scatter':
            cfg['x'], cfg['x_label'] = _pick("X Axis (numeric)", num_labels, num_map, '_cp_sx')
            y_opts = [l for l in num_labels if l != cfg.get('x_label')] or num_labels
            y_map = {l: num_map[l] for l in y_opts}
            cfg['y'], cfg['y_label'] = _pick("Y Axis (numeric)", y_opts, y_map, '_cp_sy')
            clbl = st.selectbox("Color / Group By (optional)", ['None']+cat_labels, key='_cp_sclr')
            cfg['color'] = cat_map[clbl] if clbl != 'None' else None
            if clbl != 'None': cfg['color_label'] = clbl
            cfg['agg'] = None

        elif pt in ('Pie','Donut'):
            name_labels = cat_labels + date_labels
            name_map = {**cat_map, **date_map}
            cfg['x'], cfg['x_label'] = _pick("Names (categories)", name_labels, name_map, '_cp_pn')
            cfg['y'], cfg['y_label'] = _pick("Values (numeric)", num_labels, num_map, '_cp_pv')
            cfg['agg'] = st.selectbox("Aggregation", ['SUM','AVG','COUNT','MIN','MAX'], key='_cp_pagg')

        elif pt in ('Box','Violin'):
            cfg['x'], cfg['x_label'] = _pick("Category column", cat_labels, cat_map, '_cp_bc')
            cfg['y'], cfg['y_label'] = _pick("Value column (numeric)", num_labels, num_map, '_cp_bv')
            cfg['agg'] = None

        elif pt == 'Histogram':
            cfg['y'], cfg['y_label'] = _pick("Value column (numeric)", num_labels, num_map, '_cp_hv')
            cfg['x'] = None; cfg['agg'] = None
            cfg['nbins'] = st.slider("Number of bins", 5, 100, 30, key='_cp_hb')

        elif pt == 'Heatmap':
            cfg['x'], cfg['x_label'] = _pick("X Axis", all_labels, all_map, '_cp_hx')
            y_opts = [l for l in all_labels if l != cfg.get('x_label')] or all_labels
            y_map2 = {l: all_map[l] for l in y_opts}
            cfg['y_cat'], cfg['y_cat_label'] = _pick("Y Axis", y_opts, y_map2, '_cp_hy')
            cfg['z'], cfg['z_label'] = _pick("Color Value (numeric)", num_labels, num_map, '_cp_hz')
            cfg['agg'] = st.selectbox("Aggregation", ['AVG','SUM','COUNT','MIN','MAX'], key='_cp_hagg')

        elif pt == 'Radar / Spider':
            cfg['x'], cfg['x_label'] = _pick("Category axis", cat_labels, cat_map, '_cp_rx')
            cfg['y'], cfg['y_label'] = _pick("Value (numeric)", num_labels, num_map, '_cp_ry')
            cfg['agg'] = st.selectbox("Aggregation", ['AVG','SUM','COUNT','MIN','MAX'], key='_cp_ragg')
            grp_opts = ['None'] + [l for l in cat_labels if l != cfg.get('x_label')]
            sel = st.selectbox("Group By (multi-trace)", grp_opts, key='_cp_rg')
            if sel != 'None':
                cfg['color'] = cat_map[sel]; cfg['color_label'] = sel
            else:
                cfg['color'] = None

        elif pt == 'Swimmer':
            cfg['x'], cfg['x_label'] = _pick("Subject column", cat_labels, cat_map, '_cp_swsub')
            cfg['y'], cfg['y_label'] = _pick("Day / Time column (numeric)", num_labels, num_map, '_cp_swday')
            sel = st.selectbox("Event Group / Color (optional)", ['None']+cat_labels, key='_cp_swclr')
            if sel != 'None':
                cfg['color'] = cat_map[sel]; cfg['color_label'] = sel
            else:
                cfg['color'] = None
            cfg['agg'] = None

        c1, c2 = st.columns(2)
        with c1:
            if st.button("Add", type="primary", use_container_width=True, key='_cp_add'):
                cfg['id'] = st.session_state._cust_next_id
                st.session_state._cust_next_id += 1
                st.session_state._cust_charts.append(cfg)
                st.session_state._cust_show_plot = False
                st.rerun()
        with c2:
            if st.button("Cancel", use_container_width=True, key='_cp_cancel'):
                st.session_state._cust_show_plot = False
                st.rerun()

    # ── Add KPI dialog ──
    @st.dialog("Add Custom KPI", width="large")
    def _cust_add_kpi_dlg():
        mode = st.radio("Mode", ['Predefined','Custom'], horizontal=True, key='_ck_mode')
        if mode == 'Predefined':
            kname = st.selectbox("KPI", list(_KPI_DEFS.keys()), key='_ck_kname')
            cfg = {'name': kname, 'sql': _KPI_DEFS[kname]}
        else:
            tbl = st.selectbox("Table", list(_SCHEMA.keys()), key='_ck_tbl')
            agg = st.selectbox("Aggregation", ['COUNT','SUM','AVG','MIN','MAX','COUNT DISTINCT'], key='_ck_agg')
            if agg == 'COUNT DISTINCT':
                col = st.selectbox("Column", _cols_all(tbl), key='_ck_col_any')
                sql = f"SELECT COUNT(DISTINCT {col}) AS V FROM {DB}.{tbl} WHERE {col} IS NOT NULL"
                default_lbl = f"Distinct {col}"
            else:
                nc = _cols_num(tbl)
                col = st.selectbox("Column (numeric)", nc, key='_ck_col_num') if nc else None
                sql = f"SELECT ROUND({agg}({col}),2) AS V FROM {DB}.{tbl} WHERE {col} IS NOT NULL" if col else "SELECT 0 AS V"
                default_lbl = f"{agg}({col or '?'})"
            kname = st.text_input("KPI Label", value=default_lbl, key='_ck_label')
            cfg = {'name': kname, 'sql': sql}

        c1, c2 = st.columns(2)
        with c1:
            if st.button("Add", type="primary", use_container_width=True, key='_ck_add'):
                st.session_state._cust_kpis.append(cfg)
                st.session_state._cust_show_kpi = False
                st.rerun()
        with c2:
            if st.button("Cancel", use_container_width=True, key='_ck_cancel'):
                st.session_state._cust_show_kpi = False
                st.rerun()

    # Show dialogs
    if st.session_state._cust_show_plot:
        _cust_add_plot_dlg()
    if st.session_state._cust_show_kpi:
        _cust_add_kpi_dlg()

    # ── Action buttons ──
    ab1, ab2, ab3 = st.columns(3)
    with ab1:
        if st.button("Add Plot", type="primary", use_container_width=True, key='cust_add_plot_btn'):
            st.session_state._cust_show_plot = True
            st.session_state._cust_show_kpi = False
            st.rerun()
    with ab2:
        if st.button("Add KPI", type="primary", use_container_width=True, key='cust_add_kpi_btn'):
            st.session_state._cust_show_kpi = True
            st.session_state._cust_show_plot = False
            st.rerun()
    with ab3:
        if st.button("Clear All", type="secondary", use_container_width=True, key='cust_clear_btn'):
            st.session_state._cust_charts = []
            st.session_state._cust_kpis = []
            st.rerun()

    # ── Render KPIs ──
    if st.session_state._cust_kpis:
        st.markdown('<div class="sec-hdr">Custom KPIs</div>', unsafe_allow_html=True)
        n_kpi = len(st.session_state._cust_kpis)
        kpi_cols = st.columns(min(n_kpi, 4))
        for idx, kpi in enumerate(st.session_state._cust_kpis):
            with kpi_cols[idx % len(kpi_cols)]:
                try:
                    val = session.sql(kpi['sql']).to_pandas()['V'].iloc[0]
                    if isinstance(val, float):
                        disp = f"{val:,.2f}" if val != int(val) else f"{int(val):,}"
                    else:
                        disp = f"{int(val):,}"
                    st.markdown(f'<div class="kpi-card"><div class="kpi-value">{disp}</div><div class="kpi-label">{kpi["name"]}</div></div>', unsafe_allow_html=True)
                except Exception as e:
                    st.error(f"{kpi['name']}: {e}")
                if st.button("✕", key=f"del_kpi_{idx}", help="Remove this KPI"):
                    st.session_state._cust_kpis.pop(idx)
                    st.rerun()
        st.markdown("<br>", unsafe_allow_html=True)

    # ── Chart renderer helper ──
    def _render_custom_chart(cfg):
        pt = cfg['plot_type']
        x_sql = cfg.get('x'); y_sql = cfg.get('y'); agg = cfg.get('agg')
        color_sql = cfg.get('color')
        # Display labels (fall back to sql expr for single-table mode)
        xd = cfg.get('x_label', x_sql or '')
        yd = cfg.get('y_label', y_sql or '')
        cd = cfg.get('color_label', color_sql)
        # FROM clause
        from_cl = cfg.get('from_clause') if cfg.get('joined') else f"{DB}.{cfg['table']}"

        try:
            # ── Standard aggregated X-Y charts ──
            if pt in ('Bar (Vertical)','Bar (Horizontal)','Line','Area','Waterfall','Funnel'):
                sel = [f"{x_sql} AS XCOL"]
                grp = x_sql
                if color_sql:
                    sel.append(f"{color_sql} AS CCOL")
                    grp = f"{x_sql}, {color_sql}"
                sel.append(f"{agg}({y_sql}) AS YVAL")
                sql = f"SELECT {', '.join(sel)} FROM {from_cl} WHERE {x_sql} IS NOT NULL AND {y_sql} IS NOT NULL GROUP BY {grp} ORDER BY XCOL LIMIT 100"
                d = session.sql(sql).to_pandas()
                c_ref = 'CCOL' if color_sql else None
                if pt == 'Bar (Vertical)':
                    fig = px.bar(d, x='XCOL', y='YVAL', color=c_ref, text='YVAL', color_discrete_sequence=CHART_COLORS)
                    fig.update_traces(textposition='outside', textfont_size=9, marker=dict(cornerradius=5))
                    fig.update_layout(**_layout(height=450, xaxis_title=xd, yaxis_title=f'{agg}({yd})', xaxis=dict(type='category')))
                elif pt == 'Bar (Horizontal)':
                    fig = px.bar(d, y='XCOL', x='YVAL', color=c_ref, text='YVAL', orientation='h', color_discrete_sequence=CHART_COLORS)
                    fig.update_traces(textposition='outside', textfont_size=9, marker=dict(cornerradius=5))
                    fig.update_layout(**_layout(height=450, xaxis_title=f'{agg}({yd})', yaxis_title=xd))
                elif pt == 'Line':
                    fig = px.line(d, x='XCOL', y='YVAL', color=c_ref, markers=True, color_discrete_sequence=CHART_COLORS)
                    fig.update_layout(**_layout(height=450, xaxis_title=xd, yaxis_title=f'{agg}({yd})'))
                elif pt == 'Area':
                    fig = px.area(d, x='XCOL', y='YVAL', color=c_ref, color_discrete_sequence=CHART_COLORS)
                    fig.update_layout(**_layout(height=450, xaxis_title=xd, yaxis_title=f'{agg}({yd})'))
                elif pt == 'Waterfall':
                    fig = go.Figure(go.Waterfall(
                        x=d['XCOL'].astype(str), y=d['YVAL'],
                        connector=dict(line=dict(color=T['accent_secondary'])),
                        increasing=dict(marker=dict(color=CHART_COLORS[0])),
                        decreasing=dict(marker=dict(color=CHART_COLORS[1])),
                        textposition='outside', textfont=dict(size=9),
                    ))
                    fig.update_layout(**_layout(height=450, xaxis_title=xd, yaxis_title=f'{agg}({yd})', xaxis=dict(type='category')))
                elif pt == 'Funnel':
                    fig = px.funnel(d, x='YVAL', y='XCOL', color_discrete_sequence=CHART_COLORS)
                    fig.update_layout(**_layout(height=450))

            # ── Scatter ──
            elif pt == 'Scatter':
                sel = [f"{x_sql} AS XCOL", f"{y_sql} AS YCOL"]
                if color_sql: sel.append(f"{color_sql} AS CCOL")
                sql = f"SELECT {', '.join(sel)} FROM {from_cl} WHERE {x_sql} IS NOT NULL AND {y_sql} IS NOT NULL LIMIT 500"
                d = session.sql(sql).to_pandas()
                fig = px.scatter(d, x='XCOL', y='YCOL', color='CCOL' if color_sql else None, color_discrete_sequence=CHART_COLORS)
                fig.update_layout(**_layout(height=450, xaxis_title=xd, yaxis_title=yd))

            # ── Pie / Donut ──
            elif pt in ('Pie','Donut'):
                sql = f"SELECT {x_sql} AS XCOL, {agg}({y_sql}) AS YVAL FROM {from_cl} WHERE {x_sql} IS NOT NULL AND {y_sql} IS NOT NULL GROUP BY {x_sql} ORDER BY YVAL DESC LIMIT 20"
                d = session.sql(sql).to_pandas()
                hole = 0.5 if pt == 'Donut' else 0
                fig = px.pie(d, names='XCOL', values='YVAL', hole=hole, color_discrete_sequence=CHART_COLORS)
                fig.update_traces(textinfo='label+value+percent', textfont_size=11)
                fig.update_layout(**_layout(height=450, showlegend=True, legend=dict(orientation='h', yanchor='bottom', y=-0.25)))

            # ── Box / Violin ──
            elif pt in ('Box','Violin'):
                sql = f"SELECT {x_sql} AS XCOL, {y_sql} AS YCOL FROM {from_cl} WHERE {x_sql} IS NOT NULL AND {y_sql} IS NOT NULL LIMIT 2000"
                d = session.sql(sql).to_pandas()
                if pt == 'Box':
                    fig = px.box(d, x='XCOL', y='YCOL', color_discrete_sequence=[T['accent_primary']])
                else:
                    fig = px.violin(d, x='XCOL', y='YCOL', color_discrete_sequence=[T['accent_primary']], box=True)
                fig.update_layout(**_layout(height=450, xaxis_title=xd, yaxis_title=yd))

            # ── Histogram ──
            elif pt == 'Histogram':
                sql = f"SELECT {y_sql} AS YCOL FROM {from_cl} WHERE {y_sql} IS NOT NULL LIMIT 5000"
                d = session.sql(sql).to_pandas()
                fig = px.histogram(d, x='YCOL', nbins=cfg.get('nbins',30), color_discrete_sequence=[T['accent_primary']])
                fig.update_layout(**_layout(height=450, xaxis_title=yd, yaxis_title='Count'))

            # ── Heatmap ──
            elif pt == 'Heatmap':
                yc_sql = cfg.get('y_cat'); z_sql = cfg.get('z')
                ycd = cfg.get('y_cat_label', yc_sql); zd = cfg.get('z_label', z_sql)
                sql = f"SELECT {x_sql} AS XCOL, {yc_sql} AS YCOL, {agg}({z_sql}) AS ZVAL FROM {from_cl} WHERE {x_sql} IS NOT NULL AND {yc_sql} IS NOT NULL AND {z_sql} IS NOT NULL GROUP BY {x_sql}, {yc_sql} ORDER BY 1,2"
                d = session.sql(sql).to_pandas()
                pivot = d.pivot_table(index='YCOL', columns='XCOL', values='ZVAL', fill_value=0)
                fig = px.imshow(pivot, color_continuous_scale=['#E8F0DC', T['accent_primary'], T['accent_secondary']], aspect='auto')
                fig.update_layout(**_layout(height=500, xaxis_title=xd, yaxis_title=ycd))

            # ── Radar / Spider ──
            elif pt == 'Radar / Spider':
                if color_sql:
                    sql = f"SELECT {x_sql} AS XCOL, {color_sql} AS CCOL, {agg}({y_sql}) AS YVAL FROM {from_cl} WHERE {x_sql} IS NOT NULL AND {y_sql} IS NOT NULL GROUP BY {x_sql}, {color_sql} ORDER BY XCOL"
                    d = session.sql(sql).to_pandas()
                    fig = go.Figure()
                    for i, grp in enumerate(d['CCOL'].unique()):
                        gd = d[d['CCOL']==grp]
                        fig.add_trace(go.Scatterpolar(
                            r=gd['YVAL'].tolist()+[gd['YVAL'].iloc[0]],
                            theta=gd['XCOL'].tolist()+[gd['XCOL'].iloc[0]],
                            fill='toself', name=str(grp),
                            line=dict(color=CHART_COLORS[i % len(CHART_COLORS)])
                        ))
                else:
                    sql = f"SELECT {x_sql} AS XCOL, {agg}({y_sql}) AS YVAL FROM {from_cl} WHERE {x_sql} IS NOT NULL AND {y_sql} IS NOT NULL GROUP BY {x_sql} ORDER BY XCOL LIMIT 30"
                    d = session.sql(sql).to_pandas()
                    fig = go.Figure()
                    fig.add_trace(go.Scatterpolar(
                        r=d['YVAL'].tolist()+[d['YVAL'].iloc[0]],
                        theta=d['XCOL'].tolist()+[d['XCOL'].iloc[0]],
                        fill='toself', name=f'{agg}({yd})',
                        line=dict(color=CHART_COLORS[0])
                    ))
                fig.update_layout(**_layout(height=500), polar=dict(
                    radialaxis=dict(visible=True, gridcolor='rgba(45,74,52,.15)'),
                    bgcolor='rgba(0,0,0,0)'))

            # ── Swimmer ──
            elif pt == 'Swimmer':
                sel = [f"{x_sql} AS XCOL", f"{y_sql} AS YCOL"]
                if color_sql: sel.append(f"{color_sql} AS CCOL")
                sql = f"SELECT {', '.join(sel)} FROM {from_cl} WHERE {x_sql} IS NOT NULL AND {y_sql} IS NOT NULL ORDER BY XCOL, YCOL LIMIT 1000"
                d = session.sql(sql).to_pandas()
                top = d.groupby('XCOL')['YCOL'].max().nlargest(20).index.tolist()
                d = d[d['XCOL'].isin(top)]
                sorder = d.groupby('XCOL')['YCOL'].max().sort_values(ascending=True).index.tolist()
                fig = go.Figure()
                for s in sorder:
                    ds = d[d['XCOL']==s]
                    fig.add_trace(go.Scatter(
                        x=[0, ds['YCOL'].max()], y=[str(s), str(s)],
                        mode='lines', line=dict(color='#C8D9C4', width=8),
                        showlegend=False, hoverinfo='skip'))
                if color_sql:
                    color_map = {}; cidx = 0
                    syms = ['square','circle','diamond','triangle-up','triangle-down','cross','x','star']
                    drawn = set()
                    for _, row in d.iterrows():
                        eg = str(row['CCOL']) if pd.notna(row.get('CCOL')) else 'Unknown'
                        if eg not in color_map:
                            color_map[eg] = (CHART_COLORS[cidx % len(CHART_COLORS)], syms[cidx % len(syms)])
                            cidx += 1
                        clr, sym = color_map[eg]
                        show = eg not in drawn; drawn.add(eg)
                        fig.add_trace(go.Scatter(
                            x=[row['YCOL']], y=[str(row['XCOL'])], mode='markers',
                            marker=dict(size=9, color=clr, symbol=sym, line=dict(width=0.5, color=T['text_primary'])),
                            name=eg, legendgroup=eg, showlegend=show))
                else:
                    for _, row in d.iterrows():
                        fig.add_trace(go.Scatter(
                            x=[row['YCOL']], y=[str(row['XCOL'])], mode='markers',
                            marker=dict(size=7, color=CHART_COLORS[0]), showlegend=False))
                fig.update_layout(**_layout(
                    height=max(500, len(sorder)*28),
                    xaxis_title=yd, yaxis_title=xd,
                    yaxis=dict(categoryorder='array', categoryarray=sorder, tickfont=dict(size=8)),
                    legend=dict(orientation='v', x=1.01, y=1, font=dict(size=8), title_text='Event Group')))

            st.plotly_chart(fig, use_container_width=True, config={'scrollZoom': False, 'displayModeBar': False})
            with st.expander("View Data"):
                st.dataframe(d, use_container_width=True)
        except Exception as e:
            st.error(f"Error rendering chart: {e}")

    # ── Render all charts ──
    for idx, cfg in enumerate(st.session_state._cust_charts):
        hdr_col, del_col = st.columns([9, 1])
        pt = cfg['plot_type']; src = cfg['table']
        yd = cfg.get('y_label', cfg.get('y', cfg.get('z_label', cfg.get('z', ''))))
        xd = cfg.get('x_label', cfg.get('x', 'value'))
        agg_label = cfg.get('agg', '')
        title = f"{pt}: {agg_label+'(' if agg_label else ''}{yd}{')' if agg_label else ''} by {xd}"
        with hdr_col:
            st.markdown(f'<div class="sec-hdr">{title}  <span style="font-size:.75rem;color:{T["text_secondary"]}">[{src}]</span></div>', unsafe_allow_html=True)
        with del_col:
            if st.button("✕", key=f"del_chart_{cfg['id']}", help="Remove this chart"):
                st.session_state._cust_charts.pop(idx)
                st.rerun()
        _render_custom_chart(cfg)

    if not st.session_state._cust_charts and not st.session_state._cust_kpis:
        st.markdown(f"""
        <div class="home-card">
            <h3 style="color:{T['accent_primary']};margin-bottom:14px;">Custom Visualizations</h3>
            <p>Click <strong>Add Plot</strong> or <strong>Add KPI</strong> above to create your own
            visualizations from any available table in the database.</p>
            <h4 style="color:{T['accent_primary']};margin-top:18px;">Data Sources</h4>
            <ul style="color:{T['text_secondary']};">
                <li><strong>Single Table:</strong> Choose any individual table</li>
                <li><strong>Operational (Joined):</strong> BasicPatients + ProtocolDeviation + SystemQuery + SiteEnroll</li>
                <li><strong>Clinical (Joined):</strong> OcularUltrasound + VitalSigns + TimeOnStudy + OcularAggregated</li>
            </ul>
            <h4 style="color:{T['accent_primary']};margin-top:12px;">Plot Types</h4>
            <ul style="color:{T['text_secondary']};">
                <li><strong>Standard:</strong> Bar (V/H), Line, Area, Scatter</li>
                <li><strong>Distribution:</strong> Pie, Donut, Histogram, Box, Violin</li>
                <li><strong>Advanced:</strong> Heatmap, Waterfall, Radar/Spider, Funnel, Swimmer</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
