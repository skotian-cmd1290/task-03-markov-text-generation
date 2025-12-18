import streamlit as st
import random
import re

st.set_page_config(
    page_title="Markov Text Generator",
    page_icon="🧠",
    layout="centered"
)

st.markdown("""
<style>
body {
    background-color: #f6f9ff;
}
.title {
    font-size: 40px;
    font-weight: 700;
    color: #0a2540;
}
.subtitle {
    color: #425466;
    margin-bottom: 20px;
}
.card {
    background: white;
    padding: 24px;
    border-radius: 14px;
    box-shadow: 0 8px 24px rgba(0,0,0,0.08);
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">🧠 Text Generation with Markov Chains</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Generate text using statistical language modeling</div>', unsafe_allow_html=True)

# -------- MARKOV LOGIC (2-WORD) --------

def build_markov_chain(text):
    words = re.findall(r"\b\w+\b", text.lower())
    chain = {}

    for i in range(len(words) - 2):
        key = (words[i], words[i + 1])
        next_word = words[i + 2]
        chain.setdefault(key, []).append(next_word)

    return chain

def generate_text(chain, start_words, length):
    w1, w2 = start_words
    output = [w1, w2]

    for _ in range(length):
        next_words = chain.get((w1, w2))
        if not next_words:
            break
        w3 = random.choice(next_words)
        output.append(w3)
        w1, w2 = w2, w3

    return " ".join(output)

# -------- UI --------

st.markdown('<div class="card">', unsafe_allow_html=True)

training_text = st.text_area(
    "📘 Training Text",
    value="Artificial intelligence is changing the world. Machine learning allows systems to learn from data and improve automatically.",
    height=140
)

start_words = st.text_input("🔤 Start Words (two words)", value="artificial intelligence")
length = st.slider("✏️ Number of Words", 10, 100, 40)

if st.button("✨ Generate Text"):
    words = start_words.lower().split()

    if len(words) != 2:
        st.error("Please enter exactly two start words.")
    else:
        model = build_markov_chain(training_text)
        result = generate_text(model, (words[0], words[1]), length)
        st.success("Generated Text")
        st.write(result)

st.markdown('</div>', unsafe_allow_html=True)
