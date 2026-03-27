"""Page 6 — Brainwave Explorer"""

import streamlit as st
import numpy as np
import plotly.graph_objects as go

from research_engine import load_brainwaves, load_frequencies
from shared_styles import inject_css, render_sidebar_header

st.set_page_config(page_title="Brainwave Explorer", page_icon="⚡", layout="wide")
inject_css()

@st.cache_data
def get_data():
    return load_brainwaves(), load_frequencies()

df_bw, df_freq = get_data()
render_sidebar_header()

st.title("⚡ Brainwave Explorer")
st.caption("Interactive EEG band simulation, power spectrum, and neurofeedback applications.")

# ── EEG Simulator ─────────────────────────────────────────────────────────
st.markdown("## 🧠 Simulated EEG Viewer")
c_ctrl, c_vis = st.columns([1,3])

with c_ctrl:
    st.markdown("### 🎛️ Band Power Mix")
    delta = st.slider("Delta  (0.5–4 Hz)",  0.0, 1.0, 0.10, 0.05, key="d")
    theta = st.slider("Theta  (4–8 Hz)",    0.0, 1.0, 0.20, 0.05, key="t")
    alpha = st.slider("Alpha  (8–12 Hz)",   0.0, 1.0, 0.50, 0.05, key="a")
    beta  = st.slider("Beta   (12–30 Hz)",  0.0, 1.0, 0.30, 0.05, key="b")
    gamma = st.slider("Gamma  (30–100 Hz)", 0.0, 1.0, 0.10, 0.05, key="g")

    dominant = max([("Delta",delta),("Theta",theta),("Alpha",alpha),
                    ("Beta",beta),("Gamma",gamma)], key=lambda x:x[1])
    state_map = {
        "Delta": ("😴 Deep Sleep / Healing",    "#4169E1"),
        "Theta": ("🌙 Meditation / Dreaming",   "#8B5CF6"),
        "Alpha": ("😌 Relaxed Focus",           "#00BFFF"),
        "Beta":  ("🎯 Alert / Active Thinking", "#00FF7F"),
        "Gamma": ("⚡ Peak Cognition",           "#FFD700"),
    }
    lbl, col = state_map[dominant[0]]
    st.markdown(f"""
    <div class="freq-card" style="text-align:center;border-color:{col}50;margin-top:14px;">
      <div style="font-size:0.68rem;color:#888899;margin-bottom:4px;">DOMINANT STATE</div>
      <div style="font-size:1rem;color:{col};">{lbl}</div>
    </div>""", unsafe_allow_html=True)

with c_vis:
    t = np.linspace(0, 2, 10000)
    # FIX: seed random for reproducible noise (no jitter on rerun)
    rng  = np.random.default_rng(42)
    eeg  = (delta*np.sin(2*np.pi*2*t) + theta*np.sin(2*np.pi*6*t) +
            alpha*np.sin(2*np.pi*10*t) + beta*np.sin(2*np.pi*20*t) +
            gamma*np.sin(2*np.pi*40*t) + 0.04*rng.standard_normal(len(t)))

    fig_eeg = go.Figure(go.Scatter(x=t, y=eeg, mode="lines",
                                    line=dict(color="#00FFFF", width=1.2),
                                    fill="tozeroy", fillcolor="rgba(0,255,255,0.04)"))
    fig_eeg.update_layout(
        paper_bgcolor="#050510", plot_bgcolor="#0d0d2b",
        title=dict(text="Simulated EEG Signal (Illustrative)",
                   font=dict(color="#FFD700", family="Orbitron")),
        height=290, font=dict(color="#E0E0FF", family="Rajdhani"),
        xaxis=dict(title="Time (s)", gridcolor="#1a1a3e"),
        yaxis=dict(title="Amplitude (μV)", gridcolor="#1a1a3e"),
        showlegend=False,
    )
    st.plotly_chart(fig_eeg, use_container_width=True)
    st.caption("⚠️ Educational simulation only — not real EEG data.")

# ── Power spectrum ─────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("## 📊 Power Spectral Density")
freqs_fft = np.fft.rfftfreq(len(eeg), d=1/5000)
power     = np.abs(np.fft.rfft(eeg))**2
mask      = freqs_fft <= 100

fig_psd = go.Figure()
fig_psd.add_trace(go.Scatter(x=freqs_fft[mask], y=power[mask], mode="lines",
                              line=dict(color="#8B5CF6", width=1.5),
                              fill="tozeroy", fillcolor="rgba(139,92,246,0.1)"))
for lo, hi, color, label in [(0.5,4,"#4169E1","δ"),(4,8,"#8B5CF6","θ"),
    (8,12,"#00BFFF","α"),(12,30,"#00FF7F","β"),(30,100,"#FFD700","γ")]:
    fig_psd.add_vrect(x0=lo, x1=hi, fillcolor=color, opacity=0.07, line_width=0)
    fig_psd.add_annotation(x=(lo+hi)/2, y=0.92, yref="paper", text=label,
                            showarrow=False, font=dict(color=color, size=14, family="Orbitron"))
fig_psd.update_layout(
    paper_bgcolor="#050510", plot_bgcolor="#0d0d2b",
    title=dict(text="Simulated Power Spectral Density",
               font=dict(color="#FFD700", family="Orbitron")),
    height=270, font=dict(color="#E0E0FF", family="Rajdhani"),
    xaxis=dict(title="Frequency (Hz)", gridcolor="#1a1a3e", range=[0,100]),
    yaxis=dict(title="Power", gridcolor="#1a1a3e"),
    showlegend=False,
)
st.plotly_chart(fig_psd, use_container_width=True)

# ── Band reference table ───────────────────────────────────────────────────
st.markdown("---")
st.markdown("## 📋 Complete Brainwave Reference")
colors_bw = {"Delta":"#4169E1","Theta":"#8B5CF6","Alpha":"#00BFFF","SMR":"#20B2AA",
             "Beta":"#00FF7F","Gamma":"#FFD700","High Gamma":"#FF8C00","Infraslow":"#9370DB"}
for _, row in df_bw.iterrows():
    c = colors_bw.get(row["band"], "#AAAAAA")
    with st.expander(f"**{row['band']}** — {row['min_hz']}–{row['max_hz']} Hz — {row['state']}"):
        ca, cb, cc = st.columns(3)
        with ca:
            st.markdown("**✅ Benefits:**")
            st.write(row["benefits"])
        with cb:
            st.markdown("**⚠️ Deficits:**")
            st.write(row["deficits"])
        with cc:
            st.markdown(f"**Neurotransmitters:** {row['neurotransmitters']}")
            st.markdown(f"**Brain regions:** {row['brain_regions']}")
        st.caption(f"Research: {row['research_notes']}")

# ── Neurofeedback ──────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("## 🔬 Neurofeedback Applications")
nf = {
    "ADHD":           {"target":"↑ SMR + ↓ Theta",  "evidence":"Multiple RCTs",  "color":"#00BFFF"},
    "Anxiety":        {"target":"↑ Alpha + ↓ Beta",  "evidence":"RCTs + Series",  "color":"#00FF7F"},
    "Depression":     {"target":"↑ Left Alpha / θα", "evidence":"Small RCTs",     "color":"#8B5CF6"},
    "Insomnia":       {"target":"↑ Delta + Spindles","evidence":"Pilot studies",  "color":"#4169E1"},
    "PTSD":           {"target":"↑ Alpha + ↓ Beta",  "evidence":"Case studies",   "color":"#FFD700"},
    "Epilepsy":       {"target":"↑ SMR (12-15Hz)",   "evidence":"Clinical trials","color":"#FF4500"},
    "Alzheimer's":    {"target":"↑ Gamma (40Hz)",    "evidence":"Phase 1 trials", "color":"#FF1493"},
    "Chronic Pain":   {"target":"↑ Alpha (10Hz)",    "evidence":"Small RCTs",     "color":"#DEB887"},
}
cols = st.columns(4)
for i, (cond, d) in enumerate(nf.items()):
    with cols[i % 4]:
        st.markdown(f"""
        <div class="freq-card" style="text-align:center;border-color:{d['color']}40;min-height:130px;">
          <div style="font-family:'Orbitron',sans-serif;font-size:0.8rem;
               color:{d['color']};margin-bottom:7px;">{cond}</div>
          <div style="font-size:0.78rem;color:#ccccdd;margin-bottom:7px;">{d['target']}</div>
          <div style="font-size:0.7rem;color:#888899;">Evidence: {d['evidence']}</div>
        </div>""", unsafe_allow_html=True)
