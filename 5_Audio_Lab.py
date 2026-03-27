"""Page 5 — Audio Lab"""

import streamlit as st
import numpy as np
import plotly.graph_objects as go

from audio_generator import (
    generate_sine_wave, generate_binaural_beat, generate_isochronic_tone,
    generate_solfeggio_tone, apply_fade, audio_to_wav_bytes,
    SOLFEGGIO_FREQUENCIES, BRAINWAVE_FREQUENCIES,
)
from frequency_visualizer import plot_waveform, plot_binaural_beat
from shared_styles import inject_css, render_sidebar_header

st.set_page_config(page_title="Audio Lab", page_icon="🎧", layout="wide")
inject_css()
render_sidebar_header()

st.title("🎧 Audio Lab")
st.caption("Generate, preview, and download therapeutic frequency audio.")
st.markdown("""
<div class="disclaimer-box">
⚕️ For research and educational listening only. Use headphones for binaural beats.
Do not use while driving. Consult a doctor if you have epilepsy or photosensitivity.
</div>""", unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs(["🎵 Pure Tone","🎧 Binaural Beat","⚡ Isochronic","🔮 Solfeggio"])

# ── Pure Tone ──────────────────────────────────────────────────────────────
with tab1:
    st.markdown("### 🎵 Pure Tone Generator")
    c1, c2 = st.columns(2)
    with c1:
        freq     = st.slider("Frequency (Hz)", 20.0, 2000.0, 432.0, step=1.0, key="pt_f")
        waveform = st.selectbox("Waveform", ["sine","triangle","square","sawtooth"], key="pt_w")
        duration = st.slider("Duration (s)", 1, 30, 5, key="pt_d")
        amplitude= st.slider("Volume", 0.1, 1.0, 0.5, step=0.05, key="pt_a")
    with c2:
        safe = min(0.05, 2/freq) if freq > 1 else 0.5
        st.plotly_chart(plot_waveform(freq, duration=safe, waveform=waveform),
                        use_container_width=True)

    if st.button("▶ Generate Pure Tone", key="gen_pt"):
        with st.spinner("Synthesising..."):
            try:
                t = np.linspace(0, duration, int(44100*duration))
                if waveform == "sine":
                    audio = amplitude * np.sin(2*np.pi*freq*t)
                elif waveform == "square":
                    audio = amplitude * np.sign(np.sin(2*np.pi*freq*t))
                elif waveform == "sawtooth":
                    audio = amplitude * 2*(t*freq - np.floor(t*freq+0.5))
                else:  # triangle
                    audio = amplitude * 2*np.abs(2*(t*freq - np.floor(t*freq+0.5))) - amplitude
                audio = apply_fade(audio)
                wav = audio_to_wav_bytes(audio)
                st.audio(wav, format="audio/wav")
                st.download_button("⬇️ Download WAV", wav,
                    file_name=f"pure_{freq:.0f}hz_{waveform}_{duration}s.wav",
                    mime="audio/wav", key="dl_pt")
            except Exception as e:
                st.error(f"Error: {e}")

# ── Binaural Beat ──────────────────────────────────────────────────────────
with tab2:
    st.markdown("### 🎧 Binaural Beat Generator")
    st.caption("🎧 Requires stereo headphones — different Hz each ear creates a perceived beat.")
    c1, c2 = st.columns(2)
    with c1:
        carrier = st.slider("Carrier Frequency (Hz)", 100.0, 500.0, 200.0, step=5.0, key="bb_c")
        preset  = st.selectbox("Brainwave Target",
            ["Custom","Delta (2Hz) — Deep Sleep","Theta (6Hz) — Meditation",
             "Alpha (10Hz) — Relaxation","SMR (14Hz) — Focus",
             "Beta (20Hz) — Alert","Gamma (40Hz) — Peak"], key="bb_p")
        preset_map = {"Delta (2Hz) — Deep Sleep":2,"Theta (6Hz) — Meditation":6,
                      "Alpha (10Hz) — Relaxation":10,"SMR (14Hz) — Focus":14,
                      "Beta (20Hz) — Alert":20,"Gamma (40Hz) — Peak":40}
        beat_freq = (st.slider("Beat Frequency (Hz)", 0.5, 100.0, 10.0, step=0.5, key="bb_b")
                     if preset == "Custom" else preset_map[preset])
        if preset != "Custom":
            st.markdown(f"**Beat frequency:** `{beat_freq} Hz`")
        bb_dur = st.slider("Duration (s)", 5, 60, 10, key="bb_d")
    with c2:
        st.plotly_chart(plot_binaural_beat(carrier, beat_freq), use_container_width=True)
        st.markdown(f"""
        <div class="freq-card" style="text-align:center;">
          <div style="font-size:0.75rem;color:#8B5CF6;">LEFT EAR</div>
          <div style="font-family:'Share Tech Mono',monospace;font-size:1.4rem;
               color:#00FFFF;">{carrier:.0f} Hz</div>
          <div style="font-size:0.75rem;color:#8B5CF6;margin-top:6px;">RIGHT EAR</div>
          <div style="font-family:'Share Tech Mono',monospace;font-size:1.4rem;
               color:#FF00FF;">{carrier+beat_freq:.0f} Hz</div>
          <div style="font-size:0.75rem;color:#FFD700;margin-top:6px;">PERCEIVED BEAT</div>
          <div style="font-family:'Share Tech Mono',monospace;font-size:1.4rem;
               color:#FFD700;">{beat_freq:.1f} Hz</div>
        </div>""", unsafe_allow_html=True)

    if st.button("▶ Generate Binaural Beat", key="gen_bb"):
        with st.spinner("Synthesising binaural beat..."):
            try:
                left, right = generate_binaural_beat(carrier, beat_freq, bb_dur)
                wav = audio_to_wav_bytes((apply_fade(left), apply_fade(right)), stereo=True)
                st.audio(wav, format="audio/wav")
                st.download_button("⬇️ Download Stereo WAV", wav,
                    file_name=f"binaural_{beat_freq:.0f}hz_{bb_dur}s.wav",
                    mime="audio/wav", key="dl_bb")
            except Exception as e:
                st.error(f"Error: {e}")

# ── Isochronic ─────────────────────────────────────────────────────────────
with tab3:
    st.markdown("### ⚡ Isochronic Tone Generator")
    st.caption("Pulsed carrier tone — no headphones required.")
    c1, c2 = st.columns(2)
    with c1:
        iso_c = st.slider("Carrier (Hz)", 100.0, 600.0, 200.0, step=5.0, key="iso_c")
        iso_p = st.slider("Pulse Rate / Target (Hz)", 0.5, 40.0, 10.0, step=0.5, key="iso_p")
        iso_d = st.slider("Duration (s)", 5, 60, 10, key="iso_d")
        band  = ("Delta" if iso_p<4 else "Theta" if iso_p<8 else "Alpha" if iso_p<12
                 else "SMR" if iso_p<15 else "Beta" if iso_p<30 else "Gamma")
        st.info(f"🧠 Target band: **{band}**")
    with c2:
        t_iso = np.linspace(0, 0.5, 5000)
        iso_prev = np.sin(2*np.pi*iso_c*t_iso) * (np.sin(2*np.pi*iso_p*t_iso)>0).astype(float)
        fig_iso = go.Figure(go.Scatter(x=t_iso*1000, y=iso_prev, mode="lines",
                                        line=dict(color="#FFD700", width=1.5),
                                        fill="tozeroy", fillcolor="rgba(255,215,0,0.07)"))
        fig_iso.update_layout(
            paper_bgcolor="#050510", plot_bgcolor="#0d0d2b",
            title=dict(text=f"{iso_c:.0f}Hz carrier @ {iso_p:.1f}Hz pulse",
                       font=dict(color="#FFD700", family="Orbitron", size=12)),
            height=220, margin=dict(l=16,r=16,t=36,b=24),
            font=dict(color="#E0E0FF"),
            xaxis=dict(title="ms", gridcolor="#1a1a3e"),
            yaxis=dict(showticklabels=False, gridcolor="#1a1a3e"),
            showlegend=False,
        )
        st.plotly_chart(fig_iso, use_container_width=True)

    if st.button("▶ Generate Isochronic", key="gen_iso"):
        with st.spinner("Synthesising..."):
            try:
                audio = generate_isochronic_tone(iso_c, iso_p, iso_d)
                wav = audio_to_wav_bytes(apply_fade(audio))
                st.audio(wav, format="audio/wav")
                st.download_button("⬇️ Download WAV", wav,
                    file_name=f"isochronic_{iso_p:.0f}hz_{iso_d}s.wav",
                    mime="audio/wav", key="dl_iso")
            except Exception as e:
                st.error(f"Error: {e}")

# ── Solfeggio ──────────────────────────────────────────────────────────────
with tab4:
    st.markdown("### 🔮 Solfeggio Generator")
    st.warning("⚠️ Traditional/theoretical frequencies. See Disease Database for evidence levels.")
    cols = st.columns(3)
    for i, (hz, data) in enumerate(SOLFEGGIO_FREQUENCIES.items()):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="freq-card" style="text-align:center;border-color:{data['color']}50;">
              <div style="font-family:'Share Tech Mono',monospace;font-size:1.9rem;
                   color:{data['color']};">{hz}</div>
              <div style="font-size:0.7rem;color:{data['color']};
                   letter-spacing:0.12em;margin:4px 0;">{data['name']}</div>
              <div style="font-size:0.78rem;color:#aaaacc;margin-bottom:10px;">
                {data['intention']}</div>
            </div>""", unsafe_allow_html=True)
            if st.button(f"▶ {hz} Hz", key=f"sol_{hz}"):
                with st.spinner(f"Generating {hz} Hz..."):
                    try:
                        audio = generate_solfeggio_tone(float(hz), 5.0)
                        wav = audio_to_wav_bytes(apply_fade(audio))
                        st.audio(wav, format="audio/wav")
                        st.download_button(f"⬇️ {hz} Hz WAV", wav,
                            file_name=f"solfeggio_{hz}hz.wav",
                            mime="audio/wav", key=f"dl_sol_{hz}")
                    except Exception as e:
                        st.error(f"Error: {e}")
