# 📰 Intelligent News Summarization & Sentiment Analysis System

An NLP-powered web application that transforms lengthy news articles into meaningful insights through text summarization, sentiment analysis, keyword extraction, and question answering.

The system helps users understand important information from lengthy news articles without having to read the entire content.

## 🚀 Features

- **News Article Input:** Paste article text or fetch news articles directly from URLs.
- **Text Preprocessing:** Clean and process raw article text using NLP techniques.
- **Text Summarization:** Generate concise summaries using abstractive and extractive summarization techniques.
- **Sentiment Analysis:** Analyze article sentiment using two approaches:
  - DistilBERT (Transformer-based sentiment classification)
  - VADER (Lexicon-based sentiment analysis)
- **Keyword Extraction:** Identify important keywords and phrases using YAKE.
- **Question Answering:** Ask questions about an article and receive context-based answers.
- **Interactive Dashboard:** Explore the analysis through a user-friendly Streamlit interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| NLTK | Text preprocessing |
| Hugging Face Transformers | Transformer-based NLP models |
| DistilBERT | Sentiment analysis and question answering |
| DistilBART | Abstractive text summarization |
| VADER | Lexicon-based sentiment analysis |
| Sumy | Extractive summarization |
| YAKE | Keyword extraction |
| Newspaper3k | Extracting articles from URLs |
| PyTorch | Deep learning model execution |
| Anthropic Claude API | Optional generative question answering |

## 🧠 System Workflow

1. Input a news article through pasted text or a URL.
2. Preprocess the article using NLP techniques.
3. Generate a concise article summary.
4. Perform sentiment analysis using DistilBERT and VADER.
5. Extract important keywords and phrases.
6. Allow users to ask questions based on the article content.
7. Display the results through an interactive dashboard.

## 📂 Project Structure

```text
intelligent-news-summarization-sentiment-analysis/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── preprocessing.py
│   ├── summarizer.py
│   ├── sentiment_analysis.py
│   ├── keyword_extraction.py
│   ├── qa_engine.py
│   └── article_fetcher.py
│
└── screenshots/
    ├── dashboard.png
    └── sentiment-analysis.png
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/intelligent-news-summarization-sentiment-analysis.git
```

### 2. Navigate to the project directory

```bash
cd intelligent-news-summarization-sentiment-analysis
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Download required NLP resources

Download the NLTK resources required by your preprocessing implementation, if they are not downloaded automatically.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🤖 Models Used

| Model / Tool | Application |
|---|---|
| sshleifer/distilbart-cnn-12-6 | Abstractive summarization |
| distilbert-base-uncased-finetuned-sst-2-english | Transformer sentiment analysis |
| distilbert-base-cased-distilled-squad | Extractive question answering |
| VADER | Lexicon-based sentiment analysis |
| YAKE | Keyword extraction |

## ❓ Question Answering Modes

The application supports two question-answering approaches:

- **Extractive Q&A:** Uses a locally loaded transformer model to extract answers from the article.
- **Generative Q&A:** Uses the Anthropic Claude API with prompt engineering to generate answers based on article content.

The generative mode requires an Anthropic API key.

## 📊 Application Preview

### Main Dashboard

![Application Dashboard](screenshots/dashboard.png)

### Sentiment Analysis

![Sentiment Analysis](screenshots/sentiment-analysis.png)

## 🔮 Future Enhancements

- Add support for multiple news sources.
- Improve summarization quality and model performance.
- Add multilingual news summarization.
- Develop a conversational AI assistant for article-based discussions.
- Introduce article history and saved summaries.
- Deploy the application for public access.

## 👨‍💻 Author

**Md Altaph Raza**

B.Tech – Computer Science and Engineering

Interested in Software Development, Artificial Intelligence, Machine Learning, and Natural Language Processing.

---

⭐ If you find this project interesting, consider giving the repository a star!

**Note:** Model downloads may be required during the first execution. Generative question answering requires an API key.