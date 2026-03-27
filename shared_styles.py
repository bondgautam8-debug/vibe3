"""
Shared CSS styles injected into every page for visual consistency.
Import and call inject_css() at the top of each page.
"""
import streamlit as st

COSMIC_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;400;600;700&family=Share+Tech+Mono&display=swap');

/* ── Variables ── */
:root {
  --bg:#050510; --panel:#0d0d2b; --panel2:#11113a;
  --gold:#FFD700; --purple:#8B5CF6; --cyan:#00FFFF;
  --magenta:#FF00FF; --green:#00FF7F; --white:#E0E0FF;
  --border:rgba(139,92,246,0.3); --border2:rgba(0,255,255,0.2);
}

/* ── Global ── */
html,body,[data-testid="stAppViewContainer"] {
  background-color:var(--bg)!important;
  color:var(--white)!important;
  font-family:'Rajdhani',sans-serif!important;
}
[data-testid="stMain"] { background:var(--bg)!important; }
[data-testid="block-container"] { padding-top:1.5rem!important; }

/* ── Sidebar shell ── */
[data-testid="stSidebar"] {
  background:linear-gradient(170deg,#06061a 0%,#0a0a28 60%,#0d0d30 100%)!important;
  border-right:1px solid var(--border)!important;
}
[data-testid="stSidebarContent"] { padding:0!important; }

/* ── Streamlit multipage nav — 7 category tabs ── */
[data-testid="stSidebarNav"] {
  padding:6px 0 14px!important;
  border-bottom:1px solid rgba(139,92,246,0.18)!important;
  margin-bottom:4px!important;
}
[data-testid="stSidebarNav"]::before {
  content:"SECTIONS";
  display:block;
  font-family:'Orbitron',sans-serif;
  font-size:0.58rem;
  letter-spacing:0.28em;
  color:#8B5CF6;
  padding:8px 18px 10px;
}
[data-testid="stSidebarNavLink"] {
  border-radius:9px!important;
  margin:2px 10px!important;
  padding:9px 14px!important;
  border:1px solid rgba(139,92,246,0.14)!important;
  background:rgba(13,13,43,0.55)!important;
  transition:all 0.22s ease!important;
}
[data-testid="stSidebarNavLink"]:hover {
  background:rgba(139,92,246,0.18)!important;
  border-color:rgba(139,92,246,0.45)!important;
  transform:translateX(4px)!important;
  box-shadow:-2px 0 14px rgba(139,92,246,0.18)!important;
}
[data-testid="stSidebarNavLink"][aria-current="page"] {
  background:linear-gradient(135deg,rgba(139,92,246,0.28),rgba(0,255,255,0.1))!important;
  border-color:var(--purple)!important;
  border-left:3px solid var(--gold)!important;
  box-shadow:0 0 18px rgba(139,92,246,0.2)!important;
}
[data-testid="stSidebarNavLink"] p {
  font-family:'Rajdhani',sans-serif!important;
  font-size:0.9rem!important;
  font-weight:600!important;
  color:#c0c0e8!important;
  letter-spacing:0.02em!important;
  margin:0!important;
}
[data-testid="stSidebarNavLink"][aria-current="page"] p {
  color:var(--gold)!important;
  font-weight:700!important;
}

/* ── Headings ── */
h1,h2,h3,h4 { font-family:'Orbitron',sans-serif!important; letter-spacing:0.06em; }
h1 { color:var(--gold)!important; font-size:1.7rem!important; }
h2 { color:var(--cyan)!important; font-size:1.25rem!important; }
h3 { color:var(--purple)!important; font-size:1.05rem!important; }

/* ── Metrics ── */
[data-testid="metric-container"] {
  background:var(--panel2)!important;
  border:1px solid var(--border)!important;
  border-radius:12px!important;
  padding:14px!important;
}
[data-testid="stMetricLabel"] { color:#9999bb!important; font-size:0.78rem!important; }
[data-testid="stMetricValue"] { color:var(--gold)!important; font-family:'Share Tech Mono',monospace!important; }

/* ── Tabs ── */
.stTabs [role="tab"] {
  font-family:'Orbitron',sans-serif!important;
  font-size:0.72rem!important;
  color:#8888bb!important;
  letter-spacing:0.04em!important;
  padding:8px 16px!important;
  border-radius:8px 8px 0 0!important;
}
.stTabs [role="tab"][aria-selected="true"] {
  color:var(--gold)!important;
  border-bottom:2px solid var(--gold)!important;
  background:rgba(255,215,0,0.07)!important;
}

/* ── Buttons ── */
.stButton>button {
  background:linear-gradient(135deg,var(--purple),var(--cyan))!important;
  color:var(--bg)!important;
  font-family:'Orbitron',sans-serif!important;
  font-weight:700!important;
  border:none!important;
  border-radius:8px!important;
  letter-spacing:0.05em!important;
  transition:opacity 0.2s!important;
}
.stButton>button:hover { opacity:0.88!important; }

/* ── Inputs ── */
.stSelectbox [data-baseweb="select"] {
  background:var(--panel2)!important;
  border:1px solid var(--border)!important;
  border-radius:8px!important;
}
.stTextInput input, .stMultiSelect [data-baseweb="input"] {
  background:var(--panel2)!important;
  border:1px solid var(--border)!important;
  color:var(--white)!important;
  border-radius:8px!important;
}
[data-testid="stDataFrame"] {
  border:1px solid var(--border)!important;
  border-radius:10px!important;
}

/* ── Expander ── */
[data-testid="stExpander"] summary {
  background:var(--panel2)!important;
  border:1px solid var(--border)!important;
  border-radius:8px!important;
  color:var(--cyan)!important;
  font-family:'Rajdhani',sans-serif!important;
  font-weight:600!important;
  padding:10px 14px!important;
}

/* ── Radio ── */
[data-testid="stRadio"] label {
  color:var(--white)!important;
  font-family:'Rajdhani',sans-serif!important;
}

/* ── Multiselect tags ── */
[data-baseweb="tag"] {
  background:rgba(139,92,246,0.3)!important;
  border:1px solid var(--purple)!important;
  border-radius:6px!important;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width:5px; background:var(--bg); }
::-webkit-scrollbar-thumb { background:var(--purple); border-radius:3px; }

/* ── Cards ── */
.freq-card {
  background:linear-gradient(135deg,var(--panel) 0%,var(--panel2) 100%);
  border:1px solid var(--border);
  border-radius:14px;
  padding:18px;
  margin:8px 0;
  transition:border-color 0.25s, box-shadow 0.25s;
}
.freq-card:hover {
  border-color:var(--gold);
  box-shadow:0 0 20px rgba(255,215,0,0.08);
}
.paper-card {
  background:linear-gradient(135deg,var(--panel),var(--panel2));
  border:1px solid rgba(0,191,255,0.25);
  border-left:3px solid var(--cyan);
  border-radius:10px;
  padding:16px;
  margin:8px 0;
}
.disclaimer-box {
  background:rgba(139,92,246,0.1);
  border:1px solid rgba(139,92,246,0.45);
  border-left:4px solid var(--purple);
  border-radius:8px;
  padding:12px 16px;
  font-size:0.86rem;
  color:#aaaacc;
  margin-bottom:20px;
}
.section-header {
  font-family:'Orbitron',sans-serif;
  font-size:0.6rem;
  letter-spacing:0.25em;
  color:var(--purple);
  text-transform:uppercase;
  margin:18px 0 6px;
}

/* ── Glow animation ── */
@keyframes glowPulse {
  0%,100%{text-shadow:0 0 18px rgba(255,215,0,0.45),0 0 36px rgba(255,215,0,0.18);}
  50%{text-shadow:0 0 36px rgba(255,215,0,0.85),0 0 72px rgba(255,215,0,0.35);}
}
.glow-title { animation:glowPulse 3.5s ease-in-out infinite; }

@keyframes pulseRing {
  0%{box-shadow:0 0 0 0 rgba(139,92,246,0.4);}
  70%{box-shadow:0 0 0 10px rgba(139,92,246,0);}
  100%{box-shadow:0 0 0 0 rgba(139,92,246,0);}
}
.pulse { animation:pulseRing 2.5s infinite; }
</style>
"""

SIDEBAR_LOGO = """
<div style="padding:20px 16px 14px; border-bottom:1px solid rgba(139,92,246,0.18);">
  <div style="display:flex;align-items:center;gap:10px;">
    <div style="width:36px;height:36px;border-radius:50%;
         background:linear-gradient(135deg,#8B5CF6,#00FFFF);
         display:flex;align-items:center;justify-content:center;
         font-size:1.2rem;flex-shrink:0;" class="pulse">🌀</div>
    <div>
      <div style="font-family:'Orbitron',sans-serif;font-size:0.82rem;
           color:#FFD700;letter-spacing:0.12em;line-height:1.1;">GFTRE</div>
      <div style="font-size:0.62rem;color:#6666aa;letter-spacing:0.18em;
           line-height:1.2;">GLOBAL FREQUENCY<br>RESEARCH EXPLORER</div>
    </div>
  </div>
</div>
"""

SIDEBAR_DISCLAIMER = """
<div style="margin:12px 10px 0;padding:10px 12px;
     background:rgba(139,92,246,0.1);border:1px solid rgba(139,92,246,0.3);
     border-left:3px solid #8B5CF6;border-radius:8px;
     font-size:0.75rem;color:#9999bb;line-height:1.5;">
  ⚕️ <b style="color:#ccccee;">Educational use only.</b><br>
  Not medical treatment or advice.<br>
  Consult a healthcare professional.
</div>
"""

def inject_css():
    """Inject shared cosmic CSS into the current page."""
    st.markdown(COSMIC_CSS, unsafe_allow_html=True)

def render_sidebar_header(stats: dict | None = None):
    """Render the standard sidebar logo, disclaimer, and optional stats."""
    st.sidebar.markdown(SIDEBAR_LOGO, unsafe_allow_html=True)
    st.sidebar.markdown(SIDEBAR_DISCLAIMER, unsafe_allow_html=True)
    if stats:
        st.sidebar.markdown(
            '<div class="section-header" style="padding:0 10px;">DATABASE STATS</div>',
            unsafe_allow_html=True)
        c1, c2 = st.sidebar.columns(2)
        for i, (label, val) in enumerate(stats.items()):
            (c1 if i % 2 == 0 else c2).metric(label, val)
