"""
app.py
------
Streamlit web interface for the Intelligent News Summarization and
Sentiment Analysis System.

Run with:
    streamlit run app.py

This file only handles UI / orchestration. All the actual NLP logic
lives in src/ so it stays testable and reusable outside the web app.
"""

import streamlit as st

from config import APP_TITLE
from src.preprocessing import preprocess
from src.summarizer import summarize
from src.sentiment_analysis import analyze_sentiment
from src.keyword_extraction import extract_keywords
from src.qa_engine import extractive_qa, generative_qa

st.set_page_config(page_title=APP_TITLE, page_icon="📰", layout="wide")

st.title("📰 " + APP_TITLE)
st.caption(
    "NLP preprocessing → Summarization → Sentiment Analysis → "
    "Keyword Extraction → Question Answering (prompt engineering)"
)

# -----------------------------------------------------------------
# Sidebar: input controls
# -----------------------------------------------------------------
st.sidebar.header("⚙️ Options")
input_mode = st.sidebar.radio("Article input method", ["Paste text", "From URL"])
summary_method = st.sidebar.selectbox(
    "Summarization method",
    ["abstractive", "extractive"],
    help="Abstractive = transformer-generated paraphrase (needs model download). "
         "Extractive = picks key existing sentences (fast, offline-friendly).",
)
qa_mode = st.sidebar.radio(
    "Q&A mode",
    ["Extractive (local model, no API key)", "Generative (Claude API, prompt engineering)"],
)
api_key = None
if qa_mode.startswith("Generative"):
    api_key = st.sidebar.text_input("Anthropic API key", type="password")
    st.sidebar.caption("Your key is used only for this session and never stored.")

# -----------------------------------------------------------------
# Article input
# -----------------------------------------------------------------
article_text = ""
if input_mode == "Paste text":
    article_text = st.text_area("Paste the news article text here:", height=250)
else:
    url = st.text_input("Enter a news article URL:")
    if url:
        try:
            from src.article_fetcher import fetch_article_from_url
            with st.spinner("Fetching article..."):
                data = fetch_article_from_url(url)
            st.success(f"Fetched: {data['title']}")
            article_text = data["text"]
            with st.expander("Show fetched article text"):
                st.write(article_text)
        except Exception as e:
            st.error(f"Could not fetch article: {e}\nPlease paste the text manually instead.")

run_button = st.button("🚀 Analyze Article", type="primary", disabled=not article_text.strip())

# -----------------------------------------------------------------
# Pipeline execution
# -----------------------------------------------------------------
if run_button and article_text.strip():
    with st.spinner("Running NLP preprocessing..."):
        processed = preprocess(article_text)

    st.subheader("📊 Article Overview")
    c1, c2 = st.columns(2)
    c1.metric("Word count", processed["word_count"])
    c2.metric("Sentence count", len(processed["sentences"]))

    tab1, tab2, tab3, tab4 = st.tabs(
        ["📝 Summary", "😊 Sentiment", "🔑 Keywords", "❓ Ask a Question"]
    )

    with tab1:
        with st.spinner(f"Generating {summary_method} summary..."):
            summary = summarize(processed["clean_text"], method=summary_method)
        st.write(summary)

    with tab2:
        with st.spinner("Analyzing sentiment..."):
            sentiment = analyze_sentiment(processed["clean_text"])
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**Transformer model (DistilBERT/SST-2)**")
            st.write(f"Label: `{sentiment['transformer']['label']}`")
            st.write(f"Confidence: {sentiment['transformer']['score']}")
        with col2:
            st.markdown("**Lexicon model (VADER)**")
            st.write(f"Label: `{sentiment['vader']['label']}`")
            st.write(f"Compound score: {sentiment['vader']['compound']}")

    with tab3:
        with st.spinner("Extracting keywords..."):
            keywords = extract_keywords(processed["clean_text"])
        for kw, score in keywords:
            st.write(f"- **{kw}**  (score: {score})")

    with tab4:
        st.markdown("Ask a question about the article. The answer is grounded in the article text only.")
        question = st.text_input("Your question:")
        if st.button("Get Answer") and question:
            if qa_mode.startswith("Extractive"):
                with st.spinner("Finding answer in article..."):
                    result = extractive_qa(question, processed["clean_text"])
                st.write(f"**Answer:** {result['answer']}")
                st.caption(f"Confidence: {result['score']}")
            else:
                if not api_key:
                    st.error("Please enter your Anthropic API key in the sidebar.")
                else:
                    with st.spinner("Asking Claude..."):
                        try:
                            answer = generative_qa(question, processed["clean_text"], api_key)
                            st.write(f"**Answer:** {answer}")
                        except Exception as e:
                            st.error(f"API error: {e}")

elif not article_text.strip():
    st.info("Paste an article or provide a URL, then click **Analyze Article** to begin.")
