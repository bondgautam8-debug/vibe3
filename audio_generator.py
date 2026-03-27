"""
Audio Generator Module — Global Frequency Therapy Research Explorer
Generates sine waves, binaural beats, isochronic tones, and solfeggio tones.
"""

import io
import wave
import numpy as np
from scipy.ndimage import gaussian_filter1d   # moved to top-level import


def generate_sine_wave(frequency: float, duration: float,
                       sample_rate: int = 44100, amplitude: float = 0.5) -> np.ndarray:
    """Generate a pure sine wave."""
    t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)
    return amplitude * np.sin(2 * np.pi * frequency * t)


def generate_binaural_beat(carrier_freq: float, beat_freq: float, duration: float,
                           sample_rate: int = 44100, amplitude: float = 0.4) -> tuple:
    """
    Generate binaural beat audio.
    Left ear: carrier_freq  |  Right ear: carrier_freq + beat_freq
    Returns (left_channel, right_channel) as numpy arrays.
    """
    t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)
    left  = amplitude * np.sin(2 * np.pi * carrier_freq * t)
    right = amplitude * np.sin(2 * np.pi * (carrier_freq + beat_freq) * t)
    return left, right


def generate_isochronic_tone(frequency: float, pulse_rate: float, duration: float,
                              sample_rate: int = 44100, amplitude: float = 0.5) -> np.ndarray:
    """
    Generate isochronic tones — regular pulses of a pure carrier tone.
    frequency  : carrier tone Hz
    pulse_rate : pulses-per-second Hz (should match target brainwave band)
    """
    t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)
    carrier = np.sin(2 * np.pi * frequency * t)
    pulse   = (np.sin(2 * np.pi * pulse_rate * t) > 0).astype(float)
    # Smooth square-wave edges slightly to reduce clicks
    pulse = gaussian_filter1d(pulse, sigma=sample_rate * 0.002)
    return amplitude * carrier * pulse


def generate_solfeggio_tone(solfeggio_freq: float, duration: float,
                             sample_rate: int = 44100, amplitude: float = 0.4) -> np.ndarray:
    """Generate a solfeggio frequency with harmonic overtones for warmth."""
    t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)
    wave_data  = amplitude       * np.sin(2 * np.pi * solfeggio_freq * t)
    wave_data += amplitude * 0.3 * np.sin(2 * np.pi * solfeggio_freq * 2 * t)
    wave_data += amplitude * 0.1 * np.sin(2 * np.pi * solfeggio_freq * 3 * t)
    max_val = np.max(np.abs(wave_data))
    if max_val > 0:
        wave_data = wave_data / max_val * amplitude
    return wave_data


def apply_fade(audio: np.ndarray, sample_rate: int = 44100,
               fade_duration: float = 0.05) -> np.ndarray:
    """Apply fade-in / fade-out to prevent clicks."""
    n = int(sample_rate * fade_duration)
    audio = audio.copy()
    audio[:n]  *= np.linspace(0, 1, n)
    audio[-n:] *= np.linspace(1, 0, n)
    return audio


def audio_to_wav_bytes(audio_data, sample_rate: int = 44100,
                       stereo: bool = False) -> bytes:
    """Convert numpy audio array (or stereo tuple) to WAV bytes."""
    buf = io.BytesIO()
    if stereo and isinstance(audio_data, tuple):
        left, right = audio_data
        interleaved = np.column_stack([left, right])
        audio_int   = (interleaved * 32767).astype(np.int16)
        num_channels = 2
        audio_bytes  = audio_int.tobytes()
    else:
        if isinstance(audio_data, tuple):          # mono fallback
            audio_data = (audio_data[0] + audio_data[1]) / 2
        audio_int    = (audio_data * 32767).astype(np.int16)
        num_channels = 1
        audio_bytes  = audio_int.tobytes()

    with wave.open(buf, "wb") as wf:
        wf.setnchannels(num_channels)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(audio_bytes)
    return buf.getvalue()


# ── Solfeggio frequency definitions ───────────────────────────────────────
SOLFEGGIO_FREQUENCIES = {
    174: {"name": "UT",   "intention": "Pain Reduction / Security",          "color": "#8B0000"},
    285: {"name": "RE♭",  "intention": "Tissue Regeneration / Vitality",     "color": "#FF4500"},
    396: {"name": "UT²",  "intention": "Liberation from Fear / Guilt",       "color": "#FF0000"},
    417: {"name": "RE",   "intention": "Facilitating Change / Trauma",       "color": "#FF8C00"},
    528: {"name": "MI",   "intention": "DNA Repair Hypothesis / Miracle",    "color": "#FFD700"},
    639: {"name": "FA",   "intention": "Connecting Relationships / Heart",   "color": "#00FF7F"},
    741: {"name": "SOL",  "intention": "Expression / Solutions / Detox",     "color": "#00BFFF"},
    852: {"name": "LA",   "intention": "Intuition / Spiritual Order",        "color": "#4169E1"},
    963: {"name": "SI",   "intention": "Crown / Divine Connection",          "color": "#8A2BE2"},
}

# ── Brainwave entrainment reference ───────────────────────────────────────
BRAINWAVE_FREQUENCIES = {
    "Delta": {"range": (0.5,  4),  "optimal":  2, "state": "Deep Sleep / Healing"},
    "Theta": {"range": (4,    8),  "optimal":  6, "state": "Meditation / Creativity"},
    "Alpha": {"range": (8,   12),  "optimal": 10, "state": "Relaxation / Focus"},
    "SMR":   {"range": (12,  15),  "optimal": 14, "state": "Calm Focus / Motor Inhibition"},
    "Beta":  {"range": (15,  30),  "optimal": 20, "state": "Active Thinking / Focus"},
    "Gamma": {"range": (30, 100),  "optimal": 40, "state": "Peak Cognition / Consciousness"},
}
