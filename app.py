# app.py
import streamlit as st
import pandas as pd
from data import devotees, temple_slots
from matcher import match_darshan

st.set_page_config(page_title="Darshan AI – Demo", layout="wide")
st.title("🙏 Darshan AI — Smart Slot Recommendation (Crowd Simulator)")

st.markdown("## 👥 Devotee Pool")
df_dev = pd.DataFrame(devotees)
st.dataframe(df_dev[["id", "name", "preferences"]])

st.markdown("## ⏰ Temple Slots (adjust crowd using sidebar sliders)")
# copy slots locally so slider updates won't mutate original outside this run
slots = [dict(s) for s in temple_slots]

# Sidebar crowd sliders
st.sidebar.header("⚡ Crowd Simulator (Adjust %)")
for s in slots:
    s["Crowd"] = st.sidebar.slider(label=f"{s['slot']} Crowd %", min_value=0, max_value=100, value=int(s.get("Crowd", 0)), step=5)

# Show updated slots table
df_slots = pd.DataFrame(slots)
st.dataframe(df_slots[["id", "slot", "features", "Crowd"]])

st.markdown("---")
st.info("Click **Recommend Best Slots** to compute recommendations adjusted by crowd level.")

if st.button("✨ Recommend Best Slots"):
    results = match_darshan(devotees, slots)

    for devotee_name, ranked in results.items():
        st.subheader(f"Devotee: {devotee_name}")

        # Build DataFrame for display
        df = pd.DataFrame(ranked, columns=["Slot", "Similarity %", "Crowd %", "Adjusted Fit %"])
        df["Similarity %"] = df["Similarity %"].astype(float)
        df["Crowd %"] = df["Crowd %"].astype(float)
        df["Adjusted Fit %"] = df["Adjusted Fit %"].astype(float)

        # Colorize Adjusted Fit column
        def color_fit(v):
            if v >= 70:
                return "background-color: lightgreen"
            if v >= 40:
                return "background-color: khaki"
            return "background-color: lightcoral"

        styled = df.style.format({
            "Similarity %": "{:.1f}",
            "Crowd %": "{:.0f}",
            "Adjusted Fit %": "{:.1f}"
        }).applymap(color_fit, subset=["Adjusted Fit %"])

        st.dataframe(styled, height=200)

        # Top recommendation callout
        top = df.iloc[0]
        st.success(f"✅ Best Slot: {top['Slot']} — Adjusted Fit {top['Adjusted Fit %']:.1f}% (Crowd: {top['Crowd %']:.0f}%)")
        st.markdown("---")
