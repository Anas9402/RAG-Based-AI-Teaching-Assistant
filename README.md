# RAG-Based-AI-Teaching-Assistant

An AI-powered teaching assistant that helps users find relevant videos and timestamps from the Sigma Web Development Course by asking questions in natural language.

The project currently uses **10 course videos** to demonstrate video-based information retrieval using embeddings, semantic similarity, and an LLM.

## 🚀 Project Overview

Finding a particular topic in a long video course can be time-consuming.

This project aims to solve that problem by allowing users to ask questions and retrieve the most relevant video along with its timestamp.

Instead of manually searching through videos, users can simply ask a question and receive:

- Video Title
- Video Number
- Relevant Timestamp

## ✨ Key Features

- Processes video audio using FFmpeg.
- Converts Hindi speech into English text using OpenAI Whisper Small.
- Extracts transcript segments with timestamps.
- Generates text embeddings using Nomic Embed Text.
- Uses Ollama for local embedding generation.
- Retrieves relevant content using cosine similarity.
- Uses Groq API for LLM-based response generation.
- Returns relevant video titles, numbers, and timestamps.
- Uses only the provided transcript context to generate answers.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| OpenAI Whisper Small | Audio transcription and translation |
| FFmpeg | Video-to-audio conversion |
| Ollama | Local embedding generation |
| Nomic Embed Text | Text embeddings |
| Scikit-learn | Cosine similarity |
| Groq API | LLM integration |
| NumPy | Numerical operations |
| Pandas | Data processing |
| Joblib | Saving and loading embeddings |
| JSON | Transcript storage |
| Requests | API communication |

## 🔄 Project Workflow

1. **Video Processing:** Extract audio from course videos using FFmpeg.
2. **Speech-to-Text:** Use Whisper Small to convert Hindi speech into English text.
3. **Timestamp Extraction:** Store transcript segments with their start and end times.
4. **Data Preprocessing:** Clean and organize transcript data into structured JSON files.
5. **Embedding Generation:** Generate embeddings using Nomic Embed Text through Ollama.
6. **Similarity Search:** Compare the user's question with transcript embeddings using cosine similarity.
7. **LLM Integration:** Provide the most relevant transcript chunks and user question to the Groq API.
8. **Final Response:** Return the relevant video title, video number, and timestamp.

## 📂 Project Structure

```text
RAG-Based-AI-Teaching-Assistant/
│
├── .github/
├── new_jsons/
├── whisper/
│
├── merge_chunks.py
├── mp3_to_json.py
├── preprocess_json.py
├── process_incoming_query.py
├── video_to_mp3.py
│
├── prompt.txt
├── response.txt
├── requirements.txt
├── .gitignore
└── README.md
```

**Note:** Audio files, video files, and generated embedding files are not included in the repository because of their large size.

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd RAG-Based-AI-Teaching-Assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install FFmpeg

Install FFmpeg and make sure it is accessible through your system PATH.

### 5. Install Ollama

Install Ollama and download the embedding model:

```bash
ollama pull nomic-embed-text
```

Make sure the Ollama service is running.

### 6. Configure Groq API

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Never upload your `.env` file to GitHub.

### 7. Add Course Videos

Place your course video files inside the `videos/` directory.

The current implementation was tested using 10 videos from the Sigma Web Development Course.

## 💡 Example

**User Question:**

Where can I learn about HTML forms and input tags?

**Expected Response Format:**

```text
Video Title: Forms and Input Tags in HTML
Video Number: 7
Timestamp: 639.7 - 650.7
```

*The example above illustrates the response format.*

## 📚 Key Learnings

Through this project, I explored:

- Audio and video processing with FFmpeg.
- Speech-to-text using Whisper.
- Working with local embedding models through Ollama.
- Semantic search and cosine similarity.
- Integrating LLMs using the Groq API.
- Building a retrieval-based AI application.
- Structuring transcript data with timestamps.
- Prompt engineering for controlled LLM responses.

## 🔮 Future Improvements

- Support for larger video playlists.
- Improve retrieval accuracy.
- Add a user-friendly web interface.
- Support multiple courses.
- Improve timestamp relevance.
- Add multilingual query support.

## 👨‍💻 Author

**Anas Athar**

MCA Student | Data Science & AI Enthusiast

- GitHub: [Anas9402](https://github.com/Anas9402)
- LinkedIn: [Anas Athar](https://www.linkedin.com/in/anas-athar-aa0a85270/)

---

⭐ If you find this project interesting, consider giving it a star!
