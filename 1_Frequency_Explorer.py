"""Page 1 — Frequency Explorer"""

import streamlit as st
import numpy as np

from research_engine import load_frequencies, get_frequency_detail, EVIDENCE_ICONS, EVIDENCE_COLORS
from frequency_visualizer import plot_waveform, plot_organ_frequencies
from audio_generator import (
    generate_sine_wave, generate_solfeggio_tone,
    apply_fade, audio_to_wav_bytes, SOLFEGGIO_FREQUENCIES,
)
from shared_styles import inject_css, render_sidebar_header

st.set_page_config(page_title="Frequency Explorer", page_icon="🔭", layout="wide")
inject_css()

@st.cache_data
def get_freq_data():
    return load_frequencies()

df = get_freq_data()
render_sidebar_header()

st.title("🔭 Frequency Explorer")
st.caption("Explore any frequency with waveform visualisation, research context, and audio generation.")

# ── Controls ───────────────────────────────────────────────────────────────
st.sidebar.markdown('<div class="section-header" style="padding:0 10px;">EXPLORER CONTROLS</div>',
                    unsafe_allow_html=True)
mode = st.sidebar.radio("Explore mode",
    ["Manual Entry", "Solfeggio Tones", "Brainwave Entrainment", "Research Browse"])

if mode == "Manual Entry":
    freq = st.sidebar.slider("Frequency (Hz)", 0.5, 2000.0, 432.0, step=0.5)
    freq_label = f"{freq:.1f} Hz"

elif mode == "Solfeggio Tones":
    sol_choice = st.sidebar.selectbox("Solfeggio Frequency",
        options=list(SOLFEGGIO_FREQUENCIES.keys()),
        format_func=lambda x: f"{x} Hz — {SOLFEGGIO_FREQUENCIES[x]['intention']}")
    freq = float(sol_choice)
    freq_label = f"{freq:.0f} Hz — {SOLFEGGIO_FREQUENCIES[sol_choice]['intention']}"

elif mode == "Brainwave Entrainment":
    bw_map = {"Delta (2 Hz) 😴": 2, "Theta (6 Hz) 🌙": 6, "Alpha (10 Hz) 😌": 10,
               "SMR (14 Hz) 🎯": 14, "Beta (20 Hz) ⚡": 20, "Gamma (40 Hz) 🔥": 40}
    bw_choice = st.sidebar.selectbox("Brainwave Band", list(bw_map.keys()))
    freq = float(bw_map[bw_choice])
    freq_label = bw_choice

else:  # Research Browse
    conditions = sorted(df["condition"].unique())
    condition_choice = st.sidebar.selectbox("Select Condition", conditions)
    row = df[df["condition"] == condition_choice].iloc[0]
    freq = float(row["frequency_hz"])
    freq_label = f"{condition_choice} — {freq:.1f} Hz"

waveform_type = st.sidebar.selectbox("Waveform Type", ["sine","triangle","square","sawtooth"])
duration = st.sidebar.slider("Duration (seconds)", 0.5, 10.0, 3.0, step=0.5)

# ── Main layout ────────────────────────────────────────────────────────────
col_left, col_right = st.columns([3, 2])

with col_left:
    st.markdown(f"""
    <div class="freq-card" style="text-align:center;padding:24px;">
      <div style="font-family:'Orbitron',sans-serif;font-size:0.78rem;
           color:#8B5CF6;letter-spacing:0.2em;margin-bottom:6px;">SELECTED FREQUENCY</div>
      <div style="font-family:'Share Tech Mono',monospace;font-size:4rem;
           color:#FFD700;line-height:1;">{freq:.1f}</div>
      <div style="font-size:0.9rem;color:#aaaacc;letter-spacing:0.08em;margin-top:6px;">
        HERTZ · {freq_label}</div>
    </div>""", unsafe_allow_html=True)

    safe_dur = min(0.08, 3/freq) if freq > 1 else 0.5
    st.plotly_chart(plot_waveform(freq, duration=safe_dur, waveform=waveform_type),
                    use_container_width=True)

    st.markdown("### 🔊 Generate Tone")
    if st.button("▶ Generate & Download Audio"):
        with st.spinner("Synthesising..."):
            try:
                if mode == "Solfeggio Tones":
                    audio = generate_solfeggio_tone(freq, duration)
                else:
                    audio = generate_sine_wave(freq, duration)
                audio = apply_fade(audio)
                wav = audio_to_wav_bytes(audio)
                st.audio(wav, format="audio/wav")
                st.download_button("⬇️ Download WAV", wav,
                    file_name=f"{freq:.0f}hz_{waveform_type}_{duration:.0f}s.wav",
                    mime="audio/wav")
            except Exception as e:
                st.error(f"Audio error: {e}")

with col_right:
    st.markdown("### 🔬 Research Context")
    nearby = get_frequency_detail(df, freq, tolerance=max(10, freq * 0.05))
    if not nearby.empty:
        for _, row in nearby.head(6).iterrows():
            ev    = row["evidence_type"]
            icon  = EVIDENCE_ICONS.get(ev, "📎")
            color = EVIDENCE_COLORS.get(ev, "#AAAAAA")
            st.markdown(f"""
            <div class="freq-card" style="margin:5px 0;border-left:3px solid {color};padding:14px;">
              <div style="font-weight:700;color:{color};font-size:0.9rem;">{icon} {row['condition']}</div>
              <div style="font-size:0.76rem;color:#888899;margin:3px 0;">
                {row['frequency_hz']:.1f} Hz · {ev}</div>
              <div style="font-size:0.82rem;color:#ccccdd;line-height:1.5;">
                {row['mechanism_hypothesis']}</div>
              <div style="font-size:0.72rem;color:#666688;margin-top:5px;">
                📖 {row['citation_source']}</div>
            </div>""", unsafe_allow_html=True)
    else:
        st.info("No entries near this frequency. Try the Disease Database for broader search.")

# ── Solfeggio reference ────────────────────────────────────────────────────
st.markdown("---")
st.markdown("## 🔮 Solfeggio Frequency Reference")
st.caption("⚠️ Traditional / theoretical frequencies. Evidence levels vary greatly.")
cols = st.columns(3)
for i, (hz, data) in enumerate(SOLFEGGIO_FREQUENCIES.items()):
    with cols[i % 3]:
        st.markdown(f"""
        <div class="freq-card" style="text-align:center;border-color:{data['color']}50;">
          <div style="font-family:'Share Tech Mono',monospace;font-size:1.7rem;
               color:{data['color']};font-weight:700;">{hz} Hz</div>
          <div style="font-family:'Orbitron',sans-serif;font-size:0.7rem;
               color:{data['color']};margin:4px 0;">{data['name']}</div>
          <div style="font-size:0.8rem;color:#aaaacc;">{data['intention']}</div>
        </div>""", unsafe_allow_html=True)

# ── Organ frequencies ──────────────────────────────────────────────────────
st.markdown("---")
st.markdown("## 🫀 Proposed Organ Resonance Frequencies")
st.caption("🔮 Sound therapy hypothesis only — not clinically validated.")
st.plotly_chart(plot_organ_frequencies(), use_container_width=True)
