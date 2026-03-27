"""Page 3 — Nervous System Research"""

import streamlit as st
import numpy as np
import plotly.graph_objects as go

from research_engine import load_frequencies, load_brainwaves
from shared_styles import inject_css, render_sidebar_header

st.set_page_config(page_title="Nervous System Research", page_icon="🧠", layout="wide")
inject_css()

@st.cache_data
def get_data():
    return load_frequencies(), load_brainwaves()

df_freq, df_bw = get_data()
render_sidebar_header()

st.title("🧠 Nervous System & Brainwave Research")
st.caption("Neural oscillations, brainwave entrainment, and neurological frequency research.")

# ── Band reference ─────────────────────────────────────────────────────────
st.markdown("## ⚡ Brainwave Frequency Bands")
band_data = {
    "Delta":  {"range":"0.5–4 Hz","peak":"2 Hz","icon":"😴","color":"#4169E1",
               "state":"Deep Sleep / Restoration",
               "detail":"Slow oscillations dominate NREM sleep. Critical for physical restoration, immune function, and growth hormone. Deficit linked to insomnia and cognitive decline.",
               "research":"Tononi & Cirelli slow wave sleep; Jan Born memory consolidation"},
    "Theta":  {"range":"4–8 Hz","peak":"6 Hz","icon":"🌙","color":"#8B5CF6",
               "state":"Meditation / Dreaming / Creativity",
               "detail":"Hippocampal theta critical for spatial navigation (O'Keefe Nobel) and memory. Associated with creative insight and REM dreaming. Deficit in depression and ADHD.",
               "research":"O'Keefe hippocampal theta; Peniston alpha-theta protocol"},
    "Alpha":  {"range":"8–12 Hz","peak":"10 Hz","icon":"😌","color":"#00BFFF",
               "state":"Relaxed Wakefulness / Calm Focus",
               "detail":"Alpha gates sensory information via inhibitory synchronisation. Increases with relaxation. Deficit in anxiety, chronic pain, and depression.",
               "research":"Klimesch alpha and cognition; Jensen & Mazaheri attention gating"},
    "Beta":   {"range":"12–30 Hz","peak":"20 Hz","icon":"🎯","color":"#00FF7F",
               "state":"Active Cognition / Alert Focus",
               "detail":"Supports active thinking, motor preparation, working memory. Excess beta linked to anxiety. Pathological 13Hz beta in Parkinson's basal ganglia.",
               "research":"Hammond et al. anxiety and beta; Parkinson's DBS research"},
    "Gamma":  {"range":"30–100 Hz","peak":"40 Hz","icon":"⚡","color":"#FFD700",
               "state":"Peak Cognition / Consciousness",
               "detail":"Proposed neural correlate of conscious binding. 40Hz deficit in schizophrenia, autism, Alzheimer's. Iaccarino 2016 Nature showed 40Hz reduced Alzheimer's pathology.",
               "research":"Iaccarino 2016 Nature; Lutz meditator gamma PNAS 2004"},
}

cols = st.columns(5)
for col, (band, d) in zip(cols, band_data.items()):
    with col:
        st.markdown(f"""
        <div class="freq-card" style="text-align:center;border-color:{d['color']}50;min-height:170px;">
          <div style="font-size:1.8rem;">{d['icon']}</div>
          <div style="font-family:'Orbitron',sans-serif;font-size:0.78rem;
               color:{d['color']};margin:6px 0;">{band}</div>
          <div style="font-family:'Share Tech Mono',monospace;font-size:0.82rem;
               color:{d['color']};">{d['range']}</div>
          <div style="font-size:0.72rem;color:#aaaacc;margin-top:6px;">{d['state']}</div>
        </div>""", unsafe_allow_html=True)

# ── Detail explorer ────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("## 🔍 Band Deep Dive")
sel = st.selectbox("Select Brainwave Band", list(band_data.keys()))
d   = band_data[sel]

c_a, c_b = st.columns([2,1])
with c_a:
    st.markdown(f"### {d['icon']} {sel} — {d['range']}")
    st.markdown(f"**State:** {d['state']}")
    st.write(d["detail"])
    st.caption(f"Key Research: {d['research']}")
    row_bw = df_bw[df_bw["band"] == sel]
    if not row_bw.empty:
        r = row_bw.iloc[0]
        c1, c2 = st.columns(2)
        c1.markdown(f"**Benefits:** {r.get('benefits','N/A')}")
        c2.markdown(f"**Deficits:** {r.get('deficits','N/A')}")
        st.caption(f"Neurotransmitters: {r.get('neurotransmitters','N/A')}  |  "
                   f"Brain regions: {r.get('brain_regions','N/A')}")
with c_b:
    peak_hz = df_bw[df_bw["band"] == sel]["peak_hz"].values[0]
    t = np.linspace(0, 1, 1000)
    y = np.sin(2 * np.pi * peak_hz * t)
    fig_w = go.Figure(go.Scatter(x=t, y=y, mode="lines",
                                  line=dict(color=d["color"], width=2),
                                  fill="tozeroy",
                                  fillcolor=f"{d['color']}15"))
    fig_w.update_layout(
        paper_bgcolor="#050510", plot_bgcolor="#0d0d2b",
        title=dict(text=f"{peak_hz} Hz peak",
                   font=dict(color=d["color"], family="Orbitron", size=13)),
        height=200, margin=dict(l=16,r=16,t=40,b=16),
        font=dict(color="#E0E0FF"),
        xaxis=dict(showgrid=False, showticklabels=False),
        yaxis=dict(showgrid=False, showticklabels=False),
        showlegend=False,
    )
    st.plotly_chart(fig_w, use_container_width=True)

# ── Neurological conditions ────────────────────────────────────────────────
st.markdown("---")
st.markdown("## 🔬 Neurological Conditions & Frequency Research")
neuro_cats = ["Epilepsy research","Neurology","PTSD research","Depression research",
              "Anxiety research","Autism research","Neurorehabilitation"]
neuro_df = df_freq[df_freq["category"].isin(neuro_cats)]
if not neuro_df.empty:
    cat_sel = st.selectbox("Condition Category", neuro_cats)
    for _, row in neuro_df[neuro_df["category"] == cat_sel].iterrows():
        with st.expander(f"🔬 **{row['condition']}** — {row['frequency_hz']:.1f} Hz"):
            st.markdown(f"**Mechanism:** {row['mechanism_hypothesis']}")
            st.markdown(f"**Research:** {row['research_summary']}")
            st.caption(f"Evidence: {row['evidence_type']}  |  {row['citation_source']}")

# ── Multi-band waveform illustration ──────────────────────────────────────
st.markdown("---")
st.markdown("## 📡 Neural Oscillation Landscape")
t = np.linspace(0, 2, 5000)
fig = go.Figure()
for (peak, name, color, offset) in [(2,"Delta","#4169E1",0),(6,"Theta","#8B5CF6",2.5),
    (10,"Alpha","#00BFFF",5),(20,"Beta","#00FF7F",7.5),(40,"Gamma","#FFD700",10)]:
    fig.add_trace(go.Scatter(x=t, y=np.sin(2*np.pi*peak*t)*0.6+offset,
                              mode="lines", name=f"{name} ({peak}Hz)",
                              line=dict(color=color, width=1.5)))
fig.update_layout(
    paper_bgcolor="#050510", plot_bgcolor="#0d0d2b",
    title=dict(text="Multi-Band Neural Oscillations (Illustrative)",
               font=dict(color="#FFD700", family="Orbitron")),
    height=420, font=dict(color="#E0E0FF", family="Rajdhani"),
    xaxis=dict(title="Time (s)", gridcolor="#1a1a3e"),
    yaxis=dict(showticklabels=False, gridcolor="#1a1a3e"),
    legend=dict(font=dict(color="#E0E0FF")),
)
st.plotly_chart(fig, use_container_width=True)
st.caption("⚠️ Illustrative only — real EEG shows all bands simultaneously, not stacked.")
