# Nexa AI — FAQ Chatbot
**CodeAlpha Artificial Intelligence Internship · Task 2: Chatbot for FAQs**

A complete retrieval-based FAQ chatbot built with Python, Streamlit and Scikit-learn. It preprocesses user questions, represents FAQ questions using TF-IDF vectors, ranks them with cosine similarity and returns a curated answer when the best match meets a confidence threshold.

## Features
- Interactive Streamlit chat interface
- Text normalization and preprocessing
- TF-IDF with unigram and bigram features
- Cosine-similarity retrieval
- Configurable confidence threshold and safe fallback response
- FAQ knowledge base stored in editable CSV
- Suggested questions, conversation history and clear-chat control
- Unit tests for preprocessing and matching

## Project structure
```text
CodeAlpha_FAQ_Chatbot/
├── app.py
├── data/
│   └── faqs.csv
├── src/
│   ├── __init__.py
│   └── chatbot.py
├── tests/
│   └── test_chatbot.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Requirements
- Python 3.9 or newer
- Internet connection for the first-time package installation

## Run locally
1. Extract the ZIP and open the project folder in VS Code or a terminal.
2. Create a virtual environment:

   **Windows**
   ```bash
   python -m venv .venv
   .venv\\Scripts\\activate
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the chatbot:
   ```bash
   streamlit run app.py
   ```
5. Open the local URL printed in the terminal (normally http://localhost:8501).

## Run tests
```bash
pytest -q
```

## How the chatbot works
1. **Knowledge base:** `data/faqs.csv` stores question, answer and category fields.
2. **Preprocessing:** lowercases text, removes URLs and punctuation, and normalizes whitespace.
3. **Vectorization:** `TfidfVectorizer` converts each FAQ question into a weighted numerical vector. Unigrams and bigrams help capture short phrases.
4. **Similarity:** cosine similarity compares the user's query vector with all FAQ vectors.
5. **Response selection:** the highest-scoring FAQ is selected. If its score is below the threshold (default `0.22`), the bot returns a safe fallback instead of presenting a weak match as fact.

## Customize the FAQ data
Edit `data/faqs.csv` and add rows using exactly these columns:
- `question`: a clear representative question
- `answer`: the approved answer to show users
- `category`: topic such as Account, Orders or Delivery

Restart the Streamlit app after changing the CSV.

## Tune matching
In `app.py`, change the threshold passed to `FAQChatbot` only if needed. A lower threshold accepts more approximate matches but can increase incorrect matches. A higher threshold is stricter and may produce more fallback responses. Evaluate with representative questions before changing it.

## Demo questions
- I forgot my password. What should I do?
- Where can I track my parcel?
- Can I get my money back?
- What cards or payment options do you accept?
- How can I speak to customer support?
- Tell me about the weather on Mars. (Should trigger the fallback.)

## Limitations and responsible use
- This is a retrieval chatbot, not a generative AI model. It can only answer questions represented by the FAQ knowledge base.
- Similarity is a lexical relevance signal, not a calibrated probability or guarantee of correctness.
- The sample support email and policy details are demonstration content. Replace them with verified organization-specific information before real deployment.
- Do not place private customer information in the sample knowledge base.

## Internship submission checklist
- [ ] Run the app locally and test the demo questions.
- [ ] Replace sample policies/contact details if your mentor provides official information.
- [ ] Capture screenshots and record a short walkthrough video.
- [ ] Push the complete source to a GitHub repository named `CodeAlpha_FAQ_Chatbot`.
- [ ] Submit the repository/video links through the official CodeAlpha submission form.

## Suggested 2-minute video walkthrough
1. Introduce the project and its purpose.
2. Show the Streamlit chatbot interface.
3. Ask a password-reset question and explain the matched FAQ.
4. Ask an unrelated question and show the fallback response.
5. Briefly explain preprocessing, TF-IDF and cosine similarity.
6. Show the CSV knowledge base and project repository.

---
Prepared as an educational internship project starter. Review, run and understand the code before submitting it as your own work.
