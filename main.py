
# Import load_dotenv to load environment variables
# from the .env file into the application
from dotenv import load_dotenv


# Import process_input to process YouTube URLs or local audio/video files
from utils.audio_processor import process_input


# Import transcribe_all to convert audio chunks into text
# Correct filename: transcribe.py
from core.transcribe import transcribe_all


# Import summarize to generate a meeting summary
# Import generate_title to generate a suitable meeting title
# Correct filename: summarize.py
from core.summarize import summarize, generate_title


# Import functions to extract important meeting information
# extract_action_items: Finds tasks that need to be completed
# extract_key_decisions: Finds important decisions made during the meeting
# extract_questions: Finds unanswered questions
from core.extractor import (
    extract_action_items,
    extract_key_decisions,
    extract_questions
)


# Import RAG functions
# build_rag_chain: Creates a RAG pipeline using the transcript
# ask_question: Allows users to ask questions about the meeting
from core.rag_engine import build_rag_chain, ask_question


# ---------------------------------------------------------
# STEP 1: LOAD ENVIRONMENT VARIABLES
# ---------------------------------------------------------

# Load API keys and other environment variables
# stored inside the .env file
load_dotenv()


# ---------------------------------------------------------
# STEP 2: MAIN PIPELINE FUNCTION
# ---------------------------------------------------------

def run_pipeline(source: str, language: str = "english") -> dict:

    # Display a startup message
    print("Starting AI Video Assistant")

    # STEP 2.1: PROCESS AUDIO OR VIDEO INPUT

    # Process the given source (YouTube URL or local file path)
    # Extract audio and divide it into smaller chunks
    chunks = process_input(source)

    # STEP 2.2: TRANSCRIBE AUDIO INTO TEXT

    # Convert all audio chunks into text
    # English uses Whisper and Hinglish uses Sarvam AI
    transcript = transcribe_all(chunks, language)

    # Display the first 300 characters of the transcript
    print(f"Raw transcription (first 300 characters): {transcript[:300]}")

    # STEP 2.3: GENERATE MEETING TITLE

    # Generate a meaningful title based on the transcript
    title = generate_title(transcript)

    # STEP 2.4: GENERATE MEETING SUMMARY

    # Generate a concise summary of the meeting
    summary = summarize(transcript)

    # STEP 2.5: EXTRACT ACTION ITEMS

    # Identify tasks or activities discussed in the meeting
    action_item = extract_action_items(transcript)

    # STEP 2.6: EXTRACT KEY DECISIONS

    # Identify important decisions made during the meeting
    decisions = extract_key_decisions(transcript)

    # STEP 2.7: EXTRACT OPEN QUESTIONS

    # Find questions that were raised but remain unanswered
    questions = extract_questions(transcript)

    # STEP 2.8: BUILD RAG CHAIN

    # Create a Retrieval-Augmented Generation pipeline
    # Convert transcript chunks into embeddings and store them
    # in the vector database for question answering
    rag_chain = build_rag_chain(transcript)

    # STEP 2.9: RETURN ALL RESULTS

    # Return all generated information in dictionary format
    return {
        "title": title,
        "transcript": transcript,
        "summary": summary,
        "action_items": action_item,
        "key_decisions": decisions,
        "open_questions": questions,
        "rag_chain": rag_chain,
    }


# ---------------------------------------------------------
# STEP 3: MAIN PROGRAM EXECUTION
# ---------------------------------------------------------

# Check whether this file is being executed directly
# rather than imported into another Python file
if __name__ == "__main__":

    # Ask the user to enter a YouTube URL or local file path
    source = input("Enter YouTube URL or local file path: ").strip()

    # Ask the user to select the transcription language
    # English is selected by default if no input is provided
    language = input("Language (english/hinglish): ").strip() or "english"

    # Execute the complete AI Video Assistant pipeline
    result = run_pipeline(source, language)

    # -----------------------------------------------------
    # STEP 4: DISPLAY MEETING RESULTS
    # -----------------------------------------------------

    print("\n" + "=" * 60)

    # Display the generated meeting title
    print(f"📌 Title: {result['title']}")

    # Display the meeting summary
    print(f"\n📋 Summary:\n{result['summary']}")

    # Display extracted action items
    print(f"\n✅ Action Items:\n{result['action_items']}")

    # Display important meeting decisions
    print(f"\n🔑 Key Decisions:\n{result['key_decisions']}")

    # Display unanswered meeting questions
    print(f"\n❓ Open Questions:\n{result['open_questions']}")

    print("=" * 60)

    # -----------------------------------------------------
    # STEP 5: INTERACTIVE CHAT USING RAG
    # -----------------------------------------------------

    # Display instructions for the user
    print("\n💬 Chat with your meeting (type 'exit' to quit)\n")

    # Get the already created RAG chain
    # Reuse it for every question instead of rebuilding it
    rag_chain = result["rag_chain"]

    # Start an infinite loop for continuous conversation
    while True:

        # Ask the user to enter a question
        question = input("You: ").strip()

        # Check whether the user wants to exit
        if question.lower() in ["exit", "quit", "q"]:

            print("👋 Goodbye!")

            # Stop the loop
            break

        # Skip empty questions
        if not question:
            continue

        # Send the question to the RAG system
        # Retrieve relevant transcript context and generate an answer
        answer = ask_question(rag_chain, question)

        # Display the AI-generated answer
        print(f"\n🤖 Assistant: {answer}\n")
