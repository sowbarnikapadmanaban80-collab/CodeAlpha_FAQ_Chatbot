import streamlit as st
from src.chatbot import FAQChatbot, load_faqs

st.set_page_config(page_title="Nexa | AI FAQ Assistant", page_icon="💬", layout="wide")

st.markdown("""
<style>
.block-container {max-width: 1050px; padding-top: 2rem;}
.hero {padding: 1.5rem 1.7rem; border-radius: 18px; background: linear-gradient(120deg,#172554,#2563eb); color:white; margin-bottom:1.2rem;}
.hero h1 {color:white; margin:0; font-size:2rem;}
.hero p {color:#dbeafe; margin:.45rem 0 0 0;}
.small-muted {color:#64748b; font-size:.9rem;}
[data-testid="stChatMessage"] {border-radius: 14px;}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <h1>💬 Nexa AI — FAQ Assistant</h1>
  <p>Ask a question and get the most relevant answer from the knowledge base, powered by NLP.</p>
</div>
""", unsafe_allow_html=True)

faqs = load_faqs()
bot = FAQChatbot(faqs)

with st.sidebar:
    st.title("About Nexa")
    st.write("An AI-powered FAQ assistant built with Python, TF-IDF and cosine similarity.")
    st.divider()
    st.subheader("How it works")
    st.markdown("1. Your question is cleaned and normalized.\n2. TF-IDF converts text into numerical vectors.\n3. Cosine similarity ranks FAQ questions.\n4. The best answer is returned when confidence is sufficient.")
    st.divider()
    st.metric("Knowledge base", f"{len(faqs)} FAQs")
    st.caption("Demo project · CodeAlpha AI Internship · Task 2")
    if st.button("🧹 Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

left, right = st.columns([2.2, 1])
with right:
    st.subheader("Try asking")
    suggestions = [
        "How do I reset my password?",
        "What payment methods are accepted?",
        "How can I contact support?",
        "Can I cancel my order?",
        "How long does delivery take?"
    ]
    for q in suggestions:
        if st.button(q, key=f"suggest_{q}", use_container_width=True):
            st.session_state.pending_question = q

with left:
    st.subheader("Conversation")
    if not st.session_state.messages:
        st.info("Hello! I'm Nexa. Ask me anything about orders, payments, accounts, delivery or support.")
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if message.get("meta"):
                st.caption(message["meta"])

    prompt = st.chat_input("Type your question here...")
    if "pending_question" in st.session_state:
        prompt = st.session_state.pop("pending_question")

    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})
        result = bot.get_answer(prompt)
        if result["matched"]:
            answer = result["answer"]
            meta = f"Matched FAQ: {result['question']} · Confidence: {result['confidence']:.0%}"
        else:
            answer = "I'm sorry, I couldn't find a reliable answer in my knowledge base. Please rephrase your question or contact our support team at support@example.com."
            meta = f"Best match confidence: {result['confidence']:.0%} · Below the response threshold"
        st.session_state.messages.append({"role": "assistant", "content": answer, "meta": meta})
        st.rerun()

st.markdown("---")
st.markdown('<p class="small-muted">Nexa uses retrieval-based NLP. It does not generate answers outside its approved FAQ knowledge base.</p>', unsafe_allow_html=True)
