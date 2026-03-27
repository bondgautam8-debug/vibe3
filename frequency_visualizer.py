"""
Frequency Visualizer Module — v5
All bugs fixed:
  • go.Scatterpolar textposition="outside" removed (invalid → crash)
  • Solfeggio wheel rebuilt as go.Barpolar + mode="text" labels
  • px.colors.sequential slice removed
  • _layout() xaxis/yaxis not leaked into polar charts
"""

import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd

# ── Palette ────────────────────────────────────────────────────────────────
BG      = "#050510"
PANEL   = "#0d0d2b"
PANEL2  = "#11113a"
GOLD    = "#FFD700"
PURPLE  = "#8B5CF6"
CYAN    = "#00FFFF"
MAGENTA = "#FF00FF"
GREEN   = "#00FF7F"
WHITE   = "#E0E0FF"
GRID    = "#1a1a3e"

SOLFEGGIO_HZ     = [174, 285, 396, 417, 528, 639, 741, 852, 963]
SOLFEGGIO_LABELS = ["174\nSecurity", "285\nVitality", "396\nLiberation",
                    "417\nChange",   "528\nMiracle",  "639\nHeart",
                    "741\nExpression","852\nIntuition","963\nCrown"]
SOLFEGGIO_NAMES  = ["UT", "RE♭", "UT²", "RE", "MI", "FA", "SOL", "LA", "SI"]
SOLFEGGIO_INTENT = ["Security","Vitality","Liberation","Change","Miracle",
                    "Heart","Expression","Intuition","Crown"]
SOLFEGGIO_COLORS = ["#cc2200","#FF4500","#FF3300","#FF8C00","#FFD700",
                    "#00DD66","#00BFFF","#4169E1","#8A2BE2"]

CATEGORY_COLORS = {
    "Brainwave Entrainment":                 "#8B5CF6",
    "Solfeggio":                             "#FFD700",
    "Organ resonance":                       "#00FF7F",
    "Pain research":                         "#FF4500",
    "Sleep research":                        "#4169E1",
    "Meditation research":                   "#00BFFF",
    "Music therapy":                         "#FF69B4",
    "Anxiety research":                      "#FF8C00",
    "Depression research":                   "#9370DB",
    "Alternative tuning":                    "#20B2AA",
    "Environmental Resonance":               "#7CFC00",
    "Ultrasound therapy":                    "#FF1493",
    "Traditional sound-therapy association": "#DEB887",
    "Sound therapy hypothesis":              "#87CEEB",
    "Experimental research":                 "#90EE90",
}


def _layout(title="", height=500):
    """Base layout for non-polar charts."""
    return dict(
        title=dict(text=title,
                   font=dict(color=GOLD, size=17, family="Orbitron, sans-serif")),
        paper_bgcolor=BG, plot_bgcolor=PANEL,
        font=dict(color=WHITE, family="Rajdhani, sans-serif"),
        height=height,
        margin=dict(l=50, r=30, t=60, b=50),
        xaxis=dict(gridcolor=GRID, zerolinecolor=GRID),
        yaxis=dict(gridcolor=GRID, zerolinecolor=GRID),
    )


# ── Waveform ───────────────────────────────────────────────────────────────
def plot_waveform(frequency: float, duration: float = 0.05,
                  waveform: str = "sine") -> go.Figure:
    sr = 44100
    t  = np.linspace(0, duration, int(sr * duration))
    if waveform == "sine":
        y = np.sin(2 * np.pi * frequency * t)
    elif waveform == "square":
        y = np.sign(np.sin(2 * np.pi * frequency * t))
    elif waveform == "sawtooth":
        y = 2 * (t * frequency - np.floor(t * frequency + 0.5))
    elif waveform == "triangle":
        y = 2 * np.abs(2 * (t * frequency - np.floor(t * frequency + 0.5))) - 1
    else:
        y = np.sin(2 * np.pi * frequency * t)

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=t * 1000, y=y, mode="lines",
        line=dict(color=CYAN, width=2),
        fill="tozeroy", fillcolor="rgba(0,255,255,0.05)",
        name=f"{frequency} Hz {waveform}",
    ))
    fig.update_layout(**_layout(f"{frequency} Hz — {waveform.capitalize()} Wave", height=300))
    fig.update_xaxes(title_text="Time (ms)")
    fig.update_yaxes(title_text="Amplitude", range=[-1.2, 1.2])
    return fig


# ── Brainwave spectrum ─────────────────────────────────────────────────────
def plot_brainwave_spectrum(df: pd.DataFrame) -> go.Figure:
    palette = [PURPLE, "#4169E1", GREEN, "#20B2AA", GOLD, "#FF4500", "#FF1493", "#00CED1"]
    fig = go.Figure()
    for i, row in df[["band","min_hz","max_hz","peak_hz","state"]].iterrows():
        color = palette[i % len(palette)]
        fig.add_trace(go.Bar(
            x=[row["max_hz"] - row["min_hz"]], y=[row["band"]],
            base=[row["min_hz"]], orientation="h",
            marker_color=color, marker_opacity=0.85, name=row["band"],
            hovertemplate=(f"<b>{row['band']}</b><br>"
                           f"Range: {row['min_hz']}–{row['max_hz']} Hz<br>"
                           f"Peak: {row['peak_hz']} Hz<br>"
                           f"State: {row['state']}<extra></extra>"),
        ))
    fig.update_layout(**_layout("Brainwave Frequency Spectrum", height=420))
    fig.update_xaxes(title_text="Frequency (Hz)", type="log")
    fig.update_yaxes(title_text="")
    fig.update_layout(showlegend=False, barmode="overlay")
    return fig


# ── Frequency scatter ──────────────────────────────────────────────────────
def plot_frequency_scatter(df: pd.DataFrame) -> go.Figure:
    fig = go.Figure()
    for cat in df["category"].unique():
        sub   = df[df["category"] == cat]
        color = CATEGORY_COLORS.get(cat, "#AAAAAA")
        fig.add_trace(go.Scatter(
            x=sub["frequency_hz"], y=[cat] * len(sub),
            mode="markers",
            marker=dict(size=10, color=color, opacity=0.8,
                        line=dict(width=1, color="rgba(255,255,255,0.3)")),
            name=cat,
            hovertemplate="<b>%{customdata[0]}</b><br>%{x} Hz<br>%{customdata[1]}<extra></extra>",
            customdata=sub[["condition","evidence_type"]].values,
        ))
    fig.update_layout(**_layout("Frequency Distribution by Research Category", height=650))
    fig.update_xaxes(title_text="Frequency (Hz)", type="log")
    fig.update_yaxes(title_text="")
    return fig


# ── Evidence pie ───────────────────────────────────────────────────────────
def plot_evidence_pie(df: pd.DataFrame) -> go.Figure:
    counts = df["evidence_type"].value_counts().reset_index()
    counts.columns = ["evidence_type", "count"]
    fig = px.pie(counts, values="count", names="evidence_type", hole=0.45,
                 color_discrete_sequence=[PURPLE, GOLD, CYAN, GREEN, MAGENTA])
    fig.update_layout(
        paper_bgcolor=BG, plot_bgcolor=PANEL,
        font=dict(color=WHITE, family="Rajdhani, sans-serif"),
        title=dict(text="Evidence Type Distribution",
                   font=dict(color=GOLD, size=17, family="Orbitron, sans-serif")),
        height=420, margin=dict(l=20, r=20, t=60, b=20),
    )
    fig.update_traces(textfont_color=WHITE,
                      marker=dict(line=dict(color=BG, width=2)))
    return fig


# ── Binaural waveform ──────────────────────────────────────────────────────
def plot_binaural_beat(carrier: float, beat: float,
                       duration: float = 0.02) -> go.Figure:
    sr = 44100
    t  = np.linspace(0, duration, int(sr * duration))
    fig = make_subplots(rows=2, cols=1,
                        subplot_titles=("Left Ear", "Right Ear"),
                        vertical_spacing=0.12)
    fig.add_trace(go.Scatter(x=t*1000, y=np.sin(2*np.pi*carrier*t),
                             mode="lines", line=dict(color=CYAN, width=1.5),
                             name="Left"),  row=1, col=1)
    fig.add_trace(go.Scatter(x=t*1000, y=np.sin(2*np.pi*(carrier+beat)*t),
                             mode="lines", line=dict(color=MAGENTA, width=1.5),
                             name="Right"), row=2, col=1)
    fig.update_layout(
        **_layout(f"Binaural: {carrier:.0f} Hz / {carrier+beat:.0f} Hz → {beat:.1f} Hz beat",
                  height=420))
    fig.update_xaxes(title_text="Time (ms)", gridcolor=GRID)
    fig.update_yaxes(title_text="Amplitude",  gridcolor=GRID)
    return fig


# ── Solfeggio wheel — FIXED ────────────────────────────────────────────────
def plot_solfeggio_wheel() -> go.Figure:
    """
    Sacred-geometry solfeggio wheel using go.Barpolar.

    CRASH FIX: Previous version used go.Scatterpolar with
    textposition='outside' — this value is INVALID for Scatterpolar
    and raises ValueError. Replaced with go.Barpolar segments
    plus go.Scatterpolar(mode='text') labels — no textposition arg.
    """
    n     = len(SOLFEGGIO_HZ)
    step  = 360 / n
    theta = [i * step for i in range(n)]

    fig = go.Figure()

    # Glow halo ring
    fig.add_trace(go.Barpolar(
        r=[1.05] * n, theta=theta, width=[step * 0.94] * n,
        marker_color=SOLFEGGIO_COLORS, marker_opacity=0.15,
        marker_line_width=0, showlegend=False, hoverinfo="skip",
    ))

    # Main coloured segments
    fig.add_trace(go.Barpolar(
        r=[0.75] * n, theta=theta, width=[step * 0.88] * n,
        marker_color=SOLFEGGIO_COLORS, marker_opacity=0.72,
        marker_line_color=SOLFEGGIO_COLORS, marker_line_width=1.5,
        customdata=list(zip(SOLFEGGIO_HZ, SOLFEGGIO_INTENT, SOLFEGGIO_NAMES)),
        hovertemplate=("<b>%{customdata[0]} Hz</b><br>"
                       "Note: %{customdata[2]}<br>"
                       "Intention: %{customdata[1]}<extra></extra>"),
        showlegend=False,
    ))

    # Inner bright accent ring
    fig.add_trace(go.Barpolar(
        r=[0.20] * n, theta=theta, width=[step * 0.88] * n,
        marker_color=SOLFEGGIO_COLORS, marker_opacity=0.95,
        marker_line_width=0, showlegend=False, hoverinfo="skip",
    ))

    # Hz numbers inside each segment — mode="text", NO textposition arg
    for hz, color, th in zip(SOLFEGGIO_HZ, SOLFEGGIO_COLORS, theta):
        fig.add_trace(go.Scatterpolar(
            r=[0.46], theta=[th],
            mode="text",
            text=[f"<b>{hz}</b>"],
            textfont=dict(color="#ffffff", size=11,
                          family="Share Tech Mono, monospace"),
            showlegend=False, hoverinfo="skip",
        ))

    # Intention labels outside ring — mode="text", NO textposition arg
    for intent, color, th in zip(SOLFEGGIO_INTENT, SOLFEGGIO_COLORS, theta):
        fig.add_trace(go.Scatterpolar(
            r=[1.26], theta=[th],
            mode="text",
            text=[intent],
            textfont=dict(color=color, size=10, family="Rajdhani, sans-serif"),
            showlegend=False, hoverinfo="skip",
        ))

    # Centre dot
    fig.add_trace(go.Scatterpolar(
        r=[0], theta=[0], mode="markers",
        marker=dict(size=14, color=GOLD,
                    line=dict(color="#ffffff", width=2)),
        showlegend=False, hoverinfo="skip",
    ))

    # Polar-specific layout (no xaxis/yaxis bleed)
    fig.update_layout(
        title=dict(text="Solfeggio Frequency Wheel",
                   font=dict(color=GOLD, size=17, family="Orbitron, sans-serif"),
                   x=0.5),
        paper_bgcolor=BG,
        font=dict(color=WHITE, family="Rajdhani, sans-serif"),
        height=560,
        margin=dict(l=70, r=70, t=70, b=70),
        polar=dict(
            bgcolor=PANEL,
            radialaxis=dict(visible=False, range=[0, 1.55]),
            angularaxis=dict(visible=False),
        ),
        showlegend=False,
    )
    return fig


# ── Organ resonance bar ────────────────────────────────────────────────────
def plot_organ_frequencies() -> go.Figure:
    organs = {
        "Bones / Spine": 174, "Muscles / Tissue": 285,
        "Colon": 176,         "Liver": 317,
        "Kidneys": 319,       "Pancreas": 329,
        "Lungs": 220,         "Heart": 639,
        "Stomach": 237,       "Spleen": 281,
        "Bladder": 352,       "Thyroid": 442,
        "Adrenals": 492,      "Pituitary": 483,
        "Pineal": 963,
    }
    freqs = list(organs.values())
    fig = go.Figure(go.Bar(
        x=freqs, y=list(organs.keys()),
        orientation="h",
        marker=dict(color=freqs, colorscale="Plasma",
                    colorbar=dict(title="Hz",
                                  tickfont=dict(color=WHITE)),
                    line=dict(width=0)),
        hovertemplate="<b>%{y}</b><br>Proposed: %{x} Hz<extra></extra>",
    ))
    fig.update_layout(
        **_layout("Proposed Organ Resonance Frequencies (Sound Therapy Hypothesis)", 500))
    fig.update_xaxes(title_text="Frequency (Hz)")
    fig.update_yaxes(title_text="")
    return fig
