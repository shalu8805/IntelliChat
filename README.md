# IntelliChat – NLP-Powered Conversational Assistant

IntelliChat is an AI-powered conversational assistant developed using Python, Streamlit, NLP techniques, and the Groq API. It provides interactive conversations, intelligent text processing, and personalized responses through an easy-to-use dashboard.

## Key Features

- **AI Chatbot:** Generates intelligent responses using the Groq API.
- **Chat History:** Stores and retrieves previous conversations using SQLite.
- **Smart Memory:** Saves important user preferences and uses them in future conversations.
- **Adaptive Response Engine:** Supports Beginner, Balanced, Advanced, and Concise response styles.
- **Sentiment Analysis:** Identifies the emotional tone of user messages.
- **Keyword Extraction:** Extracts important keywords from text.
- **Text Summarization:** Generates concise summaries from longer text.
- **Interactive Dashboard:** Provides a modern interface built with Streamlit.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | User interface |
| Groq API | AI-powered response generation |
| SQLite | Conversation and memory storage |
| NLTK | Text preprocessing |
| TextBlob | Sentiment analysis |
| Regex | Text processing |

## Project Structure

```text
INTELLICHAT/
│
├── app.py
├── chatbot.py
├── nlp_processor.py
├── database.py
├── adaptive_engine.py
├── requirements.txt
├── .env
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project folder:

```bash
cd INTELLICHAT
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the environment:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Create a `.env` file and add your Groq API key:

```env
GROQ_API_KEY=your_api_key_here
```

7. Run the application:


streamlit run app.py


## Future Enhancements

- Voice-based interaction.
- Multilingual conversational support improvements.
- Advanced NLP capabilities.
- Exporting conversations and summaries.
- Enhanced personalization.

## Author
Shalu Patel
Developed as a 5th Semester B.Tech Artificial Intelligence and Machine Learning project.