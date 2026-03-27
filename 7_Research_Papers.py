"""Page 7 — Research Papers"""

import streamlit as st
import plotly.express as px

from research_engine import load_papers
from shared_styles import inject_css, render_sidebar_header

st.set_page_config(page_title="Research Papers", page_icon="📚", layout="wide")
inject_css()

@st.cache_data
def get_data():
    return load_papers()

df = get_data()
render_sidebar_header()

st.title("📚 Research Papers Database")
st.caption("Curated peer-reviewed and grey literature references for frequency therapy research.")

# ── Filters ────────────────────────────────────────────────────────────────
st.sidebar.markdown('<div class="section-header" style="padding:0 10px;">FILTERS</div>',
                    unsafe_allow_html=True)
search   = st.sidebar.text_input("Search", placeholder="author, journal, condition...")
ev_opts  = df["evidence_level"].unique().tolist()
ev_sel   = st.sidebar.multiselect("Evidence Level", ev_opts, default=ev_opts)
yr_range = st.sidebar.slider("Year", int(df["year"].min()), int(df["year"].max()),
                               (int(df["year"].min()), int(df["year"].max())))

filtered = df.copy()
if search:
    q = search.lower()
    filtered = filtered[
        filtered["title"].str.lower().str.contains(q, na=False) |
        filtered["authors"].str.lower().str.contains(q, na=False) |
        filtered["condition"].str.lower().str.contains(q, na=False) |
        filtered["journal"].str.lower().str.contains(q, na=False)
    ]
if ev_sel:
    filtered = filtered[filtered["evidence_level"].isin(ev_sel)]
filtered = filtered[(filtered["year"] >= yr_range[0]) & (filtered["year"] <= yr_range[1])]

st.markdown(f"### 📋 Showing **{len(filtered)}** of **{len(df)}** papers")

view = st.radio("View", ["📇 Cards","📊 Table","📈 Analytics"], horizontal=True)

ev_colors = {
    "RCT":"#00FF7F","Meta-analysis":"#FFD700","Cochrane Review":"#FFD700",
    "Review":"#00BFFF","fMRI study":"#8B5CF6","Human EEG study":"#8B5CF6",
    "Animal study":"#FF8C00","Open label trial":"#DEB887","Case series":"#DEB887",
    "Observational":"#DEB887","Small RCT":"#90EE90","Pilot studies":"#BBBBBB",
    "Case study":"#BBBBBB","Archaeoacoustic study":"#FF69B4",
}

if view == "📇 Cards":
    for _, row in filtered.iterrows():
        c = ev_colors.get(row["evidence_level"], "#AAAAAA")
        doi = ""
        if row.get("doi_or_url","") and row["doi_or_url"] != "Not indexed":
            doi_val = str(row["doi_or_url"])
            if doi_val.startswith("10."):
                doi = f'<a href="https://doi.org/{doi_val}" target="_blank" style="color:#00BFFF;font-size:0.73rem;">🔗 DOI</a>'
            elif "PMID" in doi_val:
                pmid = doi_val.replace("PMID:","").strip()
                doi = f'<a href="https://pubmed.ncbi.nlm.nih.gov/{pmid}" target="_blank" style="color:#00BFFF;font-size:0.73rem;">🔗 PubMed</a>'
        st.markdown(f"""
        <div class="paper-card">
          <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:10px;flex-wrap:wrap;">
            <div style="flex:1;">
              <div style="font-weight:700;color:#E0E0FF;font-size:0.92rem;margin-bottom:3px;">
                {row['title']}</div>
              <div style="font-size:0.78rem;color:#8888cc;">
                {row['authors']} · <em>{row['journal']}</em> ({row['year']})</div>
            </div>
            <div style="text-align:right;min-width:110px;">
              <div style="background:{c}22;color:{c};border:1px solid {c}44;
                   border-radius:12px;padding:2px 9px;font-size:0.7rem;display:inline-block;">
                {row['evidence_level']}</div>
              <div style="font-family:'Share Tech Mono',monospace;color:#FFD700;
                   font-size:1.05rem;margin-top:3px;">{row['frequency_hz']} Hz</div>
            </div>
          </div>
          <div style="margin-top:9px;font-size:0.83rem;color:#aaaacc;">{row['finding']}</div>
          <div style="margin-top:7px;display:flex;gap:12px;align-items:center;flex-wrap:wrap;">
            <span style="font-size:0.72rem;color:#555577;">Condition: {row['condition']}</span>
            {doi}
          </div>
        </div>""", unsafe_allow_html=True)

elif view == "📊 Table":
    st.dataframe(
        filtered[["title","authors","year","journal","frequency_hz",
                  "condition","evidence_level","finding"]],
        use_container_width=True, hide_index=True, height=580,
    )

else:
    ca, cb = st.columns(2)
    with ca:
        ev_c = df["evidence_level"].value_counts().reset_index()
        fig1 = px.pie(ev_c, values="count", names="evidence_level", hole=0.4,
                      color_discrete_sequence=px.colors.qualitative.Plasma,
                      template="plotly_dark")
        fig1.update_layout(paper_bgcolor="#050510", plot_bgcolor="#0d0d2b", height=380,
                           title=dict(text="Evidence Level Distribution",
                                      font=dict(color="#FFD700", family="Orbitron")),
                           font=dict(color="#E0E0FF"))
        st.plotly_chart(fig1, use_container_width=True)
    with cb:
        yr_c = df.groupby("year").size().reset_index(name="papers")
        fig2 = px.bar(yr_c, x="year", y="papers", color="papers",
                      color_continuous_scale="Plasma", template="plotly_dark")
        fig2.update_layout(paper_bgcolor="#050510", plot_bgcolor="#0d0d2b", height=380,
                           title=dict(text="Papers by Year",
                                      font=dict(color="#FFD700", family="Orbitron")),
                           font=dict(color="#E0E0FF"), coloraxis_showscale=False)
        st.plotly_chart(fig2, use_container_width=True)
    cond_c = df["condition"].value_counts().head(15).reset_index()
    cond_c.columns = ["condition","count"]
    fig3 = px.bar(cond_c, x="count", y="condition", orientation="h",
                  color="count", color_continuous_scale="Viridis", template="plotly_dark")
    fig3.update_layout(paper_bgcolor="#050510", plot_bgcolor="#0d0d2b", height=460,
                       title=dict(text="Most Researched Conditions",
                                  font=dict(color="#FFD700", family="Orbitron")),
                       font=dict(color="#E0E0FF"), coloraxis_showscale=False,
                       xaxis_title="Papers", yaxis_title="")
    st.plotly_chart(fig3, use_container_width=True)

st.markdown("---")
st.download_button("📥 Export Papers CSV", filtered.to_csv(index=False),
                   file_name="research_papers.csv", mime="text/csv")

st.markdown("---")
st.markdown("## 🔗 Further Research Resources")
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown("**📖 PubMed**\n[pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov)\n\nSearch: *brainwave entrainment*, *music therapy RCT*")
with c2:
    st.markdown("**🎓 Google Scholar**\n[scholar.google.com](https://scholar.google.com)\n\nSearch: *sound healing systematic review*")
with c3:
    st.markdown("**🏥 Cochrane Library**\n[cochranelibrary.com](https://www.cochranelibrary.com)\n\nSearch: *music therapy*, *therapeutic ultrasound*")
