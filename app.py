"""
Global Frequency Therapy Research Explorer — Home Dashboard
⚠️ Educational and research purposes only. Not medical advice.
"""

import streamlit as st
import plotly.express as px

from research_engine import load_frequencies, load_brainwaves, load_papers, search_frequencies
from frequency_visualizer import (
    plot_frequency_scatter, plot_evidence_pie,
    plot_brainwave_spectrum, plot_solfeggio_wheel,
)
from shared_styles import inject_css, render_sidebar_header

# ── Page config ───────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Global Frequency Research Explorer",
    page_icon="🌀",
    layout="wide",
    initial_sidebar_state="expanded",
)
inject_css()

# ── Cached data ────────────────────────────────────────────────────────────
@st.cache_data
def get_data():
    return load_frequencies(), load_brainwaves(), load_papers()

df_freq, df_brainwave, df_papers = get_data()

# ── Sidebar ────────────────────────────────────────────────────────────────
render_sidebar_header({
    "Frequencies": len(df_freq),
    "Papers":      len(df_papers),
    "Categories":  df_freq["category"].nunique(),
    "Conditions":  df_freq["condition"].nunique(),
})

# ── Hero ───────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center;padding:32px 0 18px;">
  <div class="glow-title" style="font-family:'Orbitron',sans-serif;font-size:2.4rem;
       font-weight:900;line-height:1.2;
       background:linear-gradient(135deg,#FFD700 0%,#8B5CF6 50%,#00FFFF 100%);
       -webkit-background-clip:text;-webkit-text-fill-color:transparent;">
    🌀 GLOBAL FREQUENCY THERAPY<br>RESEARCH EXPLORER
  </div>
  <div style="font-family:'Rajdhani',sans-serif;font-size:1.05rem;color:#7777aa;
       margin-top:12px;letter-spacing:0.14em;">
    WHERE NEUROSCIENCE MEETS ANCIENT VIBRATIONAL WISDOM
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="disclaimer-box" style="max-width:860px;margin:0 auto 28px;">
⚠️ <b>Educational Platform:</b> For research and educational purposes only.
Does not provide medical treatment, diagnosis, or advice.
All associations are clearly labelled by evidence type.
</div>
""", unsafe_allow_html=True)

# ── Metrics ────────────────────────────────────────────────────────────────
c1,c2,c3,c4,c5 = st.columns(5)
c1.metric("🔬 Research Entries", f"{len(df_freq):,}")
c2.metric("📚 Cited Papers",     f"{len(df_papers):,}")
c3.metric("🧠 Brainwave Bands",  len(df_brainwave))
c4.metric("🏷️ Categories",       df_freq["category"].nunique())
c5.metric("⚗️ Conditions",        df_freq["condition"].nunique())

st.markdown("---")

# ── Charts ─────────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs([
    "📡 Frequency Map", "📊 Evidence Overview",
    "🧠 Brainwave Spectrum", "🔮 Solfeggio Wheel",
])

with tab1:
    st.plotly_chart(plot_frequency_scatter(df_freq), use_container_width=True)

with tab2:
    ca, cb = st.columns(2)
    with ca:
        st.plotly_chart(plot_evidence_pie(df_freq), use_container_width=True)
    with cb:
        cat_stats = (df_freq.groupby("category").size()
                     .reset_index(name="count")
                     .sort_values("count", ascending=True).tail(12))
        fig_cat = px.bar(cat_stats, x="count", y="category", orientation="h",
                         color="count", color_continuous_scale="Plasma",
                         template="plotly_dark")
        fig_cat.update_layout(
            paper_bgcolor="#050510", plot_bgcolor="#0d0d2b",
            title=dict(text="Top Research Categories",
                       font=dict(color="#FFD700", family="Orbitron")),
            height=420, coloraxis_showscale=False,
            yaxis_title="", xaxis_title="Entries",
            font=dict(color="#E0E0FF", family="Rajdhani"),
        )
        st.plotly_chart(fig_cat, use_container_width=True)

with tab3:
    st.plotly_chart(plot_brainwave_spectrum(df_brainwave), use_container_width=True)
    st.dataframe(
        df_brainwave[["band","min_hz","max_hz","peak_hz","state","benefits"]],
        use_container_width=True, hide_index=True,
    )

with tab4:
    st.plotly_chart(plot_solfeggio_wheel(), use_container_width=True)
    st.info("🔮 Solfeggio frequencies are part of traditional sound therapy practice. "
            "Evidence levels vary — see the Disease Database for details.")

# ── Research highlights ────────────────────────────────────────────────────
st.markdown("---")
st.markdown("## 🌟 Featured Research Highlights")

highlights = [
    ("🧬 40 Hz — Alzheimer's",  "40",    "#8B5CF6",
     "Iaccarino et al. (2016) Nature showed 40Hz gamma flickering reduced amyloid-beta in mouse model."),
    ("😴 0.75 Hz — Sleep Memory","0.75", "#4169E1",
     "Marshall et al. (2006) Nature: slow oscillation tDCS during sleep enhanced memory consolidation."),
    ("🎵 528 Hz — Cortisol",    "528",   "#FFD700",
     "Akimoto et al. (2018): 528Hz music associated with reduced salivary cortisol. Needs replication."),
    ("🥁 ~60 BPM — Immunity",   "60",    "#00FF7F",
     "Bittman et al. (2001) RCT: group drumming enhanced NK cell activity and DHEA/cortisol ratio."),
]
cols = st.columns(4)
for col, (title, freq, color, desc) in zip(cols, highlights):
    with col:
        st.markdown(f"""
        <div class="freq-card">
          <div style="font-family:'Orbitron',sans-serif;font-size:0.8rem;
               color:{color};margin-bottom:6px;">{title}</div>
          <div style="font-family:'Share Tech Mono',monospace;font-size:1.9rem;
               color:{color};margin-bottom:8px;">{freq} Hz</div>
          <div style="font-size:0.82rem;color:#aaaacc;line-height:1.55;">{desc}</div>
          <div style="margin-top:10px;font-size:0.7rem;color:#00FF7F;">🔬 Experimental research</div>
        </div>""", unsafe_allow_html=True)

# ── Quick search ───────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("## 🔍 Quick Research Search")
query = st.text_input("Search conditions, frequencies, or mechanisms...",
                      placeholder="e.g. anxiety, sleep, 40Hz, PTSD...")
if query:
    results = search_frequencies(df_freq, query)
    st.markdown(f"**{len(results)} results** for *'{query}'*")
    if not results.empty:
        st.dataframe(
            results[["condition","frequency_hz","category","evidence_type","research_summary"]].head(20),
            use_container_width=True, hide_index=True,
        )
    else:
        st.info("No results found. Try different keywords.")

# ── Footer ─────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("""
<div style="text-align:center;color:#333355;font-size:0.78rem;padding:18px;
     font-family:'Rajdhani',sans-serif;">
  Global Frequency Therapy Research Explorer · Open Source · Educational Use Only<br>
  Built with Python · Streamlit · Plotly · NumPy · SciPy<br>
  <span style="color:#8B5CF6;">⚕️ Not medical advice. Always consult a healthcare professional.</span>
</div>""", unsafe_allow_html=True)
