# 🌀 Global Frequency Therapy Research Explorer

> **"NASA scientific interface meets ancient vibrational wisdom"**

A visually stunning, scientifically responsible open-source web application exploring sound frequencies, brainwave entrainment, vibrational resonance, and sound-therapy research related to human physiology, the nervous system, and psychological health.

![Python](https://img.shields.io/badge/Python-3.9+-blue) ![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-red) ![License](https://img.shields.io/badge/License-MIT-green)

---

## ⚕️ Medical Disclaimer

**This platform is for educational and research purposes only and does not provide medical treatment, diagnosis, or advice.** All frequency–condition associations are clearly labelled by evidence type. Always consult a qualified healthcare professional before making any health decisions.

---

## ✨ Features

| Page | Description |
|------|-------------|
| 🏠 **Home Dashboard** | Overview metrics, charts, and quick search across all 200+ entries |
| 🔭 **Frequency Explorer** | Explore any frequency with waveform visualization and audio generation |
| 🧬 **Disease Database** | Full searchable 200+ entry database with evidence classification |
| 🧠 **Nervous System Research** | Brainwave bands, neurological conditions, EEG oscillations |
| 🫀 **Human Body Map** | Interactive organ-by-organ frequency research exploration |
| 🎧 **Audio Lab** | Generate pure tones, binaural beats, isochronic tones, solfeggio |
| ⚡ **Brainwave Explorer** | Simulated EEG viewer, power spectrum, neurofeedback applications |
| 📚 **Research Papers** | 30+ curated citations with PubMed / DOI links |

---

## 🚀 Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/frequency-research-app.git
cd frequency-research-app
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run locally

```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501`

---

## 📦 Deploy on Streamlit Cloud

1. **Fork or push** this repository to your GitHub account
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Click **"New app"**
4. Select your repository, branch (`main`), and set main file to `app.py`
5. Click **Deploy** — it will be live in ~2 minutes!

---

## 🗂️ Project Structure

```
frequency-research-app/
├── app.py                          # Main entry point + Home Dashboard
├── requirements.txt
├── README.md
│
├── data/
│   ├── frequencies_database.csv   # 200+ frequency-condition associations
│   ├── brainwave_database.csv      # Brainwave band reference data
│   └── research_papers.csv         # 30+ cited research papers
│
├── modules/
│   ├── audio_generator.py          # Tone synthesis (sine, binaural, isochronic)
│   ├── frequency_visualizer.py     # Plotly chart functions
│   └── research_engine.py          # Data loading, search, filtering
│
└── pages/
    ├── 1_Frequency_Explorer.py
    ├── 2_Disease_Frequency_Database.py
    ├── 3_Nervous_System_Research.py
    ├── 4_Human_Body_Map.py
    ├── 5_Audio_Lab.py
    ├── 6_Brainwave_Explorer.py
    └── 7_Research_Papers.py
```

---

## 🔬 Scientific Evidence Framework

All database entries are classified by one of four evidence types:

| Label | Icon | Meaning |
|-------|------|---------|
| **Experimental research** | 🔬 | Peer-reviewed studies, RCTs, clinical trials |
| **Brainwave entrainment research** | 🧠 | EEG/neurofeedback studies |
| **Sound therapy hypothesis** | 🔮 | Theoretical claims requiring further validation |
| **Traditional sound-therapy association** | 🕉️ | Historical/cultural tradition, not clinically validated |

---

## 🧬 Database Contents

- **200+ frequency–condition associations** spanning 0.01 Hz to 15 MHz
- **Categories include:** Brainwave Entrainment, Solfeggio, Organ Resonance, Pain Research, Sleep Research, Meditation, Music Therapy, Neurology, Psychiatry, Ultrasound Therapy, and more
- **Conditions covered:** Alzheimer's, PTSD, anxiety, depression, Parkinson's, epilepsy, chronic pain, insomnia, ADHD, stroke, TBI, cancer support, and dozens more

---

## 🎧 Audio Generation

The Audio Lab generates:
- **Pure tones** — sine, square, sawtooth, triangle waves (20–2000 Hz)
- **Binaural beats** — stereo (requires headphones) across all brainwave bands
- **Isochronic tones** — pulsed carrier tones (no headphones required)
- **Solfeggio tones** — 174–963 Hz with harmonic overtones

All audio is downloadable as WAV files.

---

## 🛠️ Tech Stack

- **Python 3.9+**
- **Streamlit** — web interface
- **Plotly** — interactive visualizations
- **NumPy / SciPy** — signal processing and audio synthesis
- **Pandas** — data management

---

## 📖 Key References

- Iaccarino et al. (2016) *Nature* — 40Hz gamma and Alzheimer's
- Lutz et al. (2004) *PNAS* — Meditator gamma oscillations  
- Marshall et al. (2006) *Nature* — Slow oscillation memory consolidation
- Akimoto et al. (2018) *Neuroendocrinology Letters* — 528Hz cortisol
- Puhan et al. (2006) *BMJ* — Didgeridoo and sleep apnea
- Goldsby et al. (2017) *J Evid Based Complement Alt Med* — Sound bath relaxation

Full bibliography available in the Research Papers section of the app.

---

## 📄 License

MIT License — free to use, modify, and distribute with attribution.

---

## 🤝 Contributing

Contributions welcome! Please:
1. Add citations for any new frequency–condition entries
2. Clearly label evidence type
3. Do not add entries claiming frequencies cure diseases

---

*Built with ❤️ for researchers, practitioners, and curious minds.*
