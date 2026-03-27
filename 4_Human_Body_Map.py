"""Page 4 — Human Body Map"""

import streamlit as st
import plotly.graph_objects as go

from research_engine import load_frequencies, EVIDENCE_COLORS, EVIDENCE_ICONS
from shared_styles import inject_css, render_sidebar_header

st.set_page_config(page_title="Human Body Map", page_icon="🫀", layout="wide")
inject_css()

@st.cache_data
def get_data():
    return load_frequencies()

df = get_data()
render_sidebar_header()

st.title("🫀 Interactive Human Body Map")
st.caption("Select a body system to explore associated frequency research.")

ORGAN_MAP = {
    "🧠 Brain":         {"freq":40,  "cat":"Brainwave Entrainment","color":"#8B5CF6",
      "notes":"40Hz gamma studied for consciousness, memory binding, and Alzheimer's. Delta through gamma all relevant.",
      "conditions":["Alzheimer's research","Memory and learning","Delta sleep induction"]},
    "❤️ Heart":         {"freq":0.1, "cat":"Cardiac research","color":"#FF4500",
      "notes":"0.1Hz cardiac coherence (baroreflex resonance) studied via HRV biofeedback. 639Hz Solfeggio traditional association.",
      "conditions":["Heart rate variability","Cardiac coherence"]},
    "🫁 Lungs":         {"freq":1,   "cat":"Respiratory","color":"#00BFFF",
      "notes":"~1Hz breathing rate activates vagal pathways. 220Hz proposed resonance (theoretical only).",
      "conditions":["Lung resonance","Cardiac coherence"]},
    "🟤 Liver":         {"freq":317, "cat":"Organ resonance","color":"#00FF7F",
      "notes":"317Hz proposed resonant frequency in biofield therapy. Theoretical — no peer-reviewed validation.",
      "conditions":["Liver resonance","Liver Function"]},
    "🫘 Kidneys":       {"freq":319, "cat":"Organ resonance","color":"#20B2AA",
      "notes":"319Hz proposed in sound therapy. Lithotripsy uses 150kHz shock waves — entirely different mechanism.",
      "conditions":["Kidney resonance","Kidney Balance"]},
    "🟡 Pancreas":      {"freq":329, "cat":"Organ resonance","color":"#FFD700",
      "notes":"329Hz proposed pancreatic frequency. Theoretical — no clinical diabetes research supports this.",
      "conditions":["Pancreas resonance"]},
    "🟠 Stomach":       {"freq":237, "cat":"Organ resonance","color":"#FF8C00",
      "notes":"237Hz proposed gastric resonant frequency. Gastric acoustics largely unexplored in peer-reviewed research.",
      "conditions":["Stomach resonance","Digestive Issues"]},
    "💜 Spine / Bones": {"freq":174, "cat":"Solfeggio","color":"#DEB887",
      "notes":"174Hz lowest Solfeggio associated with pain relief. LIPUS at 1.5MHz FDA-approved for fractures — different mechanism.",
      "conditions":["Bone healing","Spine resonance","Back Pain"]},
    "💪 Muscles":       {"freq":285, "cat":"Solfeggio","color":"#FF69B4",
      "notes":"285Hz Solfeggio tissue regeneration hypothesis. Therapeutic ultrasound at MHz has clinical evidence.",
      "conditions":["Tissue repair","Muscle Pain","Muscle Recovery"]},
    "🔶 Thyroid":       {"freq":442, "cat":"Organ resonance","color":"#FF4500",
      "notes":"442Hz proposed thyroid resonance. Theoretical — endocrinology focuses on biochemical pathways.",
      "conditions":["Thyroid resonance","Thyroid Balance"]},
    "🔺 Adrenals":      {"freq":492, "cat":"Organ resonance","color":"#FF1493",
      "notes":"492Hz proposed adrenal frequency. HPA axis research focuses on biochemistry not acoustics.",
      "conditions":["Adrenal resonance"]},
    "🔘 Pineal Gland":  {"freq":963, "cat":"Traditional","color":"#8A2BE2",
      "notes":"963Hz crown Solfeggio. Pineal melatonin regulated by light not sound. Traditional/philosophical claim.",
      "conditions":["Pineal resonance","Meditation Enhancement"]},
    "🟢 Gut / Colon":   {"freq":176, "cat":"Organ resonance","color":"#7CFC00",
      "notes":"176Hz proposed colon resonance. Gut-brain axis research is active; acoustic influence is theoretical.",
      "conditions":["Colon resonance","Digestive Issues"]},
}

# ── Layout ─────────────────────────────────────────────────────────────────
col_left, col_right = st.columns([1, 2])

with col_left:
    st.markdown("### Select System")
    selected = st.radio("", list(ORGAN_MAP.keys()), label_visibility="collapsed")

with col_right:
    d = ORGAN_MAP[selected]
    st.markdown(f"## {selected}")
    st.markdown(f"""
    <div class="freq-card" style="border-color:{d['color']}50;">
      <div style="display:flex;align-items:center;gap:20px;">
        <div style="text-align:center;min-width:90px;">
          <div style="font-family:'Share Tech Mono',monospace;font-size:2.4rem;
               color:{d['color']};">{d['freq']}</div>
          <div style="font-size:0.68rem;color:{d['color']};letter-spacing:0.14em;">HZ PRIMARY</div>
        </div>
        <div>
          <div style="font-size:0.75rem;color:#888899;margin-bottom:4px;">{d['cat']}</div>
          <div style="font-size:0.88rem;color:#ccccdd;line-height:1.6;">{d['notes']}</div>
        </div>
      </div>
    </div>""", unsafe_allow_html=True)

    st.markdown("### 🔬 Related Research")
    for cond in d["conditions"]:
        matches = df[df["condition"].str.lower().str.contains(cond.lower(), na=False)]
        for _, row in matches.iterrows():
            ev    = row["evidence_type"]
            color = EVIDENCE_COLORS.get(ev, "#AAAAAA")
            icon  = EVIDENCE_ICONS.get(ev, "📎")
            with st.expander(f"{icon} **{row['condition']}** — {row['frequency_hz']:.1f} Hz"):
                st.markdown(f"**Evidence:** `{ev}`")
                st.markdown(f"**Mechanism:** {row['mechanism_hypothesis']}")
                st.caption(f"📖 {row['citation_source']}")

# ── Frequency chart ────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("## 🗺️ Frequency Map by Organ System")
names  = list(ORGAN_MAP.keys())
freqs  = [ORGAN_MAP[k]["freq"] for k in names]
colors = [ORGAN_MAP[k]["color"] for k in names]
labels = [k.split(" ",1)[1] if " " in k else k for k in names]

fig = go.Figure(go.Bar(
    x=labels, y=freqs,
    marker_color=colors, marker_line_width=0,
    hovertemplate="<b>%{x}</b><br>Primary: %{y} Hz<extra></extra>",
))
fig.update_layout(
    paper_bgcolor="#050510", plot_bgcolor="#0d0d2b",
    title=dict(text="Primary Research Frequencies by System",
               font=dict(color="#FFD700", family="Orbitron")),
    height=380, font=dict(color="#E0E0FF", family="Rajdhani"),
    xaxis=dict(tickangle=-40, gridcolor="#1a1a3e"),
    yaxis=dict(title="Hz (log scale)", type="log", gridcolor="#1a1a3e"),
    bargap=0.25,
)
st.plotly_chart(fig, use_container_width=True)

st.markdown("""
<div class="disclaimer-box">
🔮 Most organ resonance frequencies here are theoretical proposals from sound therapy literature.
Exceptions with peer-reviewed evidence: therapeutic ultrasound, spinal cord stimulation,
lithotripsy, and brainwave entrainment.
</div>""", unsafe_allow_html=True)
