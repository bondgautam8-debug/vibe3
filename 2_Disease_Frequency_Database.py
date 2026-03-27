"""Page 2 — Disease & Condition Frequency Database"""

import streamlit as st
import pandas as pd
import plotly.express as px

from research_engine import (load_frequencies, search_frequencies,
                              filter_by_evidence, filter_by_frequency_range,
                              EVIDENCE_COLORS, EVIDENCE_ICONS)
from shared_styles import inject_css, render_sidebar_header

st.set_page_config(page_title="Disease Frequency Database", page_icon="🧬", layout="wide")
inject_css()

@st.cache_data
def get_data():
    return load_frequencies()

df = get_data()
render_sidebar_header()

st.title("🧬 Disease & Condition Frequency Database")
st.caption(f"{len(df):,} researched frequency–condition associations with evidence classification.")

st.markdown("""
<div class="disclaimer-box">
⚠️ <b>Scientific Responsibility:</b> All entries are labelled by evidence type.
🔬 Experimental = peer-reviewed. 🔮 Hypothesis = theoretical or traditional.
This database does <b>NOT</b> claim frequencies cure diseases.
</div>""", unsafe_allow_html=True)

# ── Sidebar filters ────────────────────────────────────────────────────────
st.sidebar.markdown('<div class="section-header" style="padding:0 10px;">FILTERS</div>',
                    unsafe_allow_html=True)
search_query = st.sidebar.text_input("Search", placeholder="e.g. anxiety, sleep, PTSD...")

all_evidence = df["evidence_type"].unique().tolist()
selected_evidence = st.sidebar.multiselect("Evidence Type", all_evidence, default=all_evidence)

all_cats = sorted(df["category"].unique().tolist())
selected_cats = st.sidebar.multiselect("Category", all_cats, default=all_cats)

freq_min = float(df["frequency_hz"].min())
freq_max = min(float(df["frequency_hz"].max()), 20000)
freq_range = st.sidebar.slider("Frequency Range (Hz)", freq_min, freq_max, (freq_min, freq_max))

# ── Apply filters ──────────────────────────────────────────────────────────
filtered = df.copy()
if search_query:
    filtered = search_frequencies(filtered, search_query)
if selected_evidence:
    filtered = filter_by_evidence(filtered, selected_evidence)
if selected_cats:
    filtered = filtered[filtered["category"].isin(selected_cats)]
filtered = filter_by_frequency_range(filtered, freq_range[0], freq_range[1])

st.markdown(f"### 📋 Showing **{len(filtered):,}** of **{len(df):,}** entries")

# ── View toggle ────────────────────────────────────────────────────────────
view_mode = st.radio("View", ["📊 Table", "🃏 Cards"], horizontal=True)

if view_mode == "📊 Table":
    display_cols = ["condition","frequency_hz","category","evidence_type",
                    "mechanism_hypothesis","research_summary","citation_source"]
    # FIX: style.applymap() deprecated in pandas ≥2.1 → use style.map()
    def ev_color(val):
        return {
            "Experimental research":             "color:#00FF7F",
            "Brainwave entrainment research":     "color:#00BFFF",
            "Sound therapy hypothesis":           "color:#FFD700",
            "Traditional sound-therapy association":"color:#DEB887",
        }.get(val, "")
    # FIX: apply style and display (previously styled was unused)
    st.dataframe(
        filtered[display_cols].style.map(ev_color, subset=["evidence_type"]),
        use_container_width=True, hide_index=True, height=580,
    )

else:
    for _, row in filtered.head(60).iterrows():
        ev    = row["evidence_type"]
        color = EVIDENCE_COLORS.get(ev, "#AAAAAA")
        icon  = EVIDENCE_ICONS.get(ev, "📎")
        with st.expander(f"{icon} **{row['condition']}** — {row['frequency_hz']:.1f} Hz  ·  {row['category']}"):
            c1, c2 = st.columns([2,1])
            with c1:
                st.markdown(f"**Mechanism:** {row['mechanism_hypothesis']}")
                st.markdown(f"**Research:** {row['research_summary']}")
                st.caption(f"📖 {row['citation_source']}")
            with c2:
                st.markdown(f"""
                <div style="text-align:center;padding:14px;background:#0d0d2b;
                     border-radius:10px;border:1px solid {color}40;">
                  <div style="font-family:'Share Tech Mono',monospace;
                       font-size:1.9rem;color:{color};">{row['frequency_hz']:.1f}</div>
                  <div style="font-size:0.72rem;color:{color};letter-spacing:0.12em;">HERTZ</div>
                  <hr style="border-color:{color}30;margin:7px 0;">
                  <div style="font-size:0.72rem;color:{color};">{icon} {ev}</div>
                </div>""", unsafe_allow_html=True)
    if len(filtered) > 60:
        st.info(f"Showing first 60 of {len(filtered)}. Use filters to narrow down.")

# ── Category chart ─────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("## 📊 Category Breakdown")
cat_counts = filtered.groupby(["category","evidence_type"]).size().reset_index(name="count")
fig = px.bar(cat_counts, x="count", y="category", color="evidence_type",
             orientation="h", barmode="stack",
             color_discrete_map={
                 "Experimental research":              "#00FF7F",
                 "Brainwave entrainment research":      "#00BFFF",
                 "Sound therapy hypothesis":            "#FFD700",
                 "Traditional sound-therapy association":"#DEB887",
             }, template="plotly_dark")
fig.update_layout(
    paper_bgcolor="#050510", plot_bgcolor="#0d0d2b", height=480,
    title=dict(text="Research Entries by Category & Evidence",
               font=dict(color="#FFD700", family="Orbitron")),
    font=dict(color="#E0E0FF", family="Rajdhani"),
    xaxis_title="Count", yaxis_title="", legend_title="Evidence Type",
)
st.plotly_chart(fig, use_container_width=True)

# ── Export ─────────────────────────────────────────────────────────────────
st.markdown("---")
st.download_button("📥 Download Filtered CSV", filtered.to_csv(index=False),
                   file_name="frequency_research_filtered.csv", mime="text/csv")
