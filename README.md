🎥 AI Video Assistant Using RAG

📌 Project Overview

AI Video Assistant Using Retrieval-Augmented Generation (RAG) is an intelligent application that allows users to interact with video content by asking questions and receiving relevant answers based on the information available in the video.

The system processes video content, converts speech into text using speech recognition, generates embeddings, retrieves relevant information, and uses a Large Language Model (LLM) to generate context-aware answers.

Instead of watching an entire video to find specific information, users can simply ask questions and get relevant responses.

✨ Features

- Video content processing.
- Audio extraction and speech-to-text transcription.
- Support for English and Hinglish transcription.
- Text chunking and processing.
- Text embeddings for semantic understanding.
- Vector-based information retrieval.
- Retrieval-Augmented Generation (RAG).
- AI-generated answers based on video content.
- Context-aware question answering.

🛠️ Technologies Used

- Programming Language: Python
- Speech Recognition: OpenAI Whisper
- Hinglish Transcription: Sarvam AI
- Video Processing: yt-dlp
- AI Architecture: Retrieval-Augmented Generation (RAG)
- Embeddings: Based on the configured embedding model
- LLM: Based on the configured language model

📂 Project Structure

AI-Video-Assistant-Using-RAG/
│
├── core/
│   ├── transcribe.py
│   └── Other project modules
│
├── test.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md

Note: Update this structure to match your actual project files.

💻 Installation and Setup

Step 1: Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL

Navigate to the project folder:

cd AI-Video-Assistant-Using-RAG

Step 2: Create a Virtual Environment

python -m venv .venv

Activate the environment on Windows:

.venv\Scripts\activate

Step 3: Install Dependencies

pip install -r requirements.txt

🔑 API Keys and Configuration

Some services may require API keys depending on the configuration used in the project.

1. Sarvam AI API Key

Sarvam AI is used for Hinglish transcription.

How to get the API key:

1. Visit https://dashboard.sarvam.ai/
2. Create an account or sign in.
3. Open the API Keys section.
4. Generate an API key.
5. Copy the key and keep it secure.

2. LLM API Key

The language model is responsible for generating answers using the retrieved video context.

The API key depends on the LLM provider configured in the project.

For example, if using OpenAI:

1. Visit https://platform.openai.com/api-keys
2. Sign in or create an account.
3. Generate a new secret API key.
4. Copy and securely store it.

Important: OpenAI API usage may require billing or available API credits.

3. Embedding Model Configuration

The embedding model converts text into numerical vectors for semantic search.

If the project uses a local embedding model, a separate API key may not be required.

If it uses a hosted embedding service, configure the API key required by that provider.

4. Create a .env File

Create a file named ".env" in the main project directory.

Example:

SARVAM_API_KEY=your_sarvam_api_key

LLM_API_KEY=your_llm_api_key

EMBEDDING_API_KEY=your_embedding_api_key

Only add the variables required by your actual implementation. Replace the example values with your own API keys.

Security Warning: Never upload your actual ".env" file or API keys to GitHub. Use ".env.example" with placeholder values instead.

▶️ How to Run the Project

1. Activate your virtual environment.
2. Install all dependencies.
3. Configure the required API keys in ".env".
4. Run the project's main Python application.

Example:

python test.py

Use the actual application entry point if it is different.

⚙️ How It Works

The project follows these main steps:

1. Video Input: The system receives video content or a video URL.
2. Audio Processing: Audio is extracted from the video.
3. Transcription: Speech is converted into text using Whisper or Sarvam AI.
4. Text Chunking: Transcribed text is divided into smaller chunks.
5. Embeddings: Text chunks are converted into vector representations.
6. Vector Retrieval: Relevant information is retrieved based on the user's question.
7. LLM Processing: The retrieved context is provided to the language model.
8. Answer Generation: The system generates a relevant answer based on the video content.

🧠 What is RAG?

Retrieval-Augmented Generation (RAG) is an AI technique that combines information retrieval with language generation.

It retrieves relevant information from a knowledge source before sending that information to an LLM to generate an answer.

This helps the AI provide answers based on the actual video content rather than relying only on its general knowledge.

📋 Requirements

- Python 3.10 or compatible version.
- Internet connection for online services.
- Required Python dependencies.
- API keys for the external services used in the project.
- Sufficient storage for temporary video and audio processing.

🔮 Future Improvements

- Support for multiple video platforms.
- Improved multilingual transcription.
- Timestamp-based answers.
- Better retrieval accuracy.
- Web-based user interface.
- Conversation history.
- Improved response speed.

👩‍💻 Author

Sneha Kale

GitHub: https://github.com/Snehakale2135

📄 License

This project is developed for educational and academic purposes.
