import streamlit as st
from textblob import TextBlob
import matplotlib.pyplot as plt
import numpy as np
from wordcloud import WordCloud

# --- PAGE CONFIG ---
st.set_page_config(page_title="Sentiment Analyzer", page_icon="🧠", layout="wide")

# --- DARK MODE TOGGLE ---
mode = st.sidebar.radio("🌗 Select Mode", ["Light Mode", "Dark Mode"], key="mode_toggle")

if mode == "Dark Mode":
    st.markdown("""
        <style>
        body, .main, .stApp {
            background-color: #121212;
            color: #f0f0f0;
        }
        .stTextInput > div > div > input,
        .stTextArea textarea,
        .stMarkdown,
        .stButton > button {
            background-color: #222 !important;
            color: #f0f0f0 !important;
        }
        </style>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
        <style>
        .stButton>button {
            background-color: #f63366;
            color: white;
            border-radius: 6px;
        }
        </style>
    """, unsafe_allow_html=True)

# --- HEADER ---
st.markdown("""
    <div style="text-align: center;">
        <h1 style="font-size: 3em;">Sentiment Analyzer 🧠</h1>
        <div id="sentiment-emoji" style="font-size: 48px; animation: floatUp 2s infinite alternate;">🙂</div>
    </div>
    <style>
    @keyframes floatUp {
        0% { transform: translateY(0px); }
        100% { transform: translateY(-10px); }
    }
    </style>
""", unsafe_allow_html=True)

# --- TEXT INPUT ---
text = st.text_area("### ✍️ Enter your text below:", height=200)
sentiment, polarity, subjectivity = "", 0, 0
emoji_html = "🙂"

# --- ANALYZE BUTTON ---
if st.button("🔍 Analyze Sentiment"):
    if text:
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity

        if polarity > 0.2:
            sentiment = "Positive 😊"
            emoji_html = "😊"
        elif polarity < -0.2:
            sentiment = "Negative 😞"
            emoji_html = "😞"
        else:
            sentiment = "Neutral 😐"
            emoji_html = "😐"

# --- MAIN DISPLAY ---
if sentiment:
    st.markdown(f"""
    <div style="padding: 16px; border-left: 6px solid #27ae60; margin-top:10px;
                background-color: {'#1e1e1e' if mode == 'Dark Mode' else '#eaffea'};
                color: {'#f0f0f0' if mode == 'Dark Mode' else '#000'};
                border-radius: 10px;">
        <strong>Sentiment:</strong> {sentiment}<br>
        <small>Polarity: {polarity:.2f} | Subjectivity: {subjectivity:.2f}</small>
    </div>
    <script>document.getElementById("sentiment-emoji").innerHTML = `{emoji_html}`;</script>
    """, unsafe_allow_html=True)

    if subjectivity >= 0.5:
        st.info("💡 The text seems **subjective** (opinion-based).")
    else:
        st.info("💡 The text seems **objective** (fact-based).")

    # --- WORD CLOUD ---
    st.markdown("### ☁️ Word Cloud:")
    wc = WordCloud(width=900, height=200, background_color="white", max_font_size=30).generate(text)
    fig_wc, ax_wc = plt.subplots(figsize=(4, 4))
    ax_wc.imshow(wc, interpolation='bilinear')
    ax_wc.axis("off")
    st.pyplot(fig_wc)

elif text:
    st.warning("🚨 Please enter some text above to analyze.")

# --- SENTIMENT METER IN SIDEBAR ---
if sentiment:
    st.sidebar.markdown("### 📊 Sentiment Meter")

    def draw_semi_gauge(polarity_val):
        fig, ax = plt.subplots(figsize=(3.5, 2.2), subplot_kw={'projection': 'polar'})
        ax.set_theta_offset(np.pi)  # Rotate to make semi-circle
        ax.set_theta_direction(-1)

        # Segments: Red, Yellow, Green
        angles = np.linspace(0, np.pi, 4)
        colors = ['#e74c3c', '#f1c40f', '#2ecc71']
        for i in range(3):
            ax.barh(1, width=angles[i+1] - angles[i], left=angles[i], height=0.4, color=colors[i])

        # ✅ FIXED NEEDLE DIRECTION
        needle_angle = ((polarity_val + 1) / 2) * np.pi
        ax.arrow(needle_angle, 0, 0, 0.6, width=0.02, head_width=0.06, head_length=0.1, fc='black', ec='black')

        # Emojis on scale
        ax.text(np.pi * 0.05, 0.9, "😞", fontsize=18, ha='center')
        ax.text(np.pi / 2, 0.9, "😐", fontsize=18, ha='center')
        ax.text(np.pi * 0.95, 0.9, "😊", fontsize=18, ha='center')

        ax.set_yticklabels([])
        ax.set_xticklabels([])
        ax.set_yticks([])
        ax.set_xticks([])
        ax.spines.clear()

        return fig

    st.sidebar.pyplot(draw_semi_gauge(polarity))
