import streamlit as st

from nlp_processor import (
    analyze_sentiment,
    extract_keywords,
    summarize_text,
)

from chatbot import generate_response

from database import (
    initialize_database,
    create_chat,
    save_message,
    get_all_chats,
    get_chat_messages,
    delete_chat,
    get_memories,
    save_memory,
    delete_memory,
)


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="IntelliChat AI",
    page_icon="🤖",
    layout="wide",
)

# ==========================================
# INITIALIZATION
# ==========================================

initialize_database()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "active_chat_id" not in st.session_state:
    st.session_state.active_chat_id = None

if "generated_summary" not in st.session_state:
    st.session_state.generated_summary = None

if "suggested_prompt" not in st.session_state:
    st.session_state.suggested_prompt = None


# ==========================================
# CUSTOM STYLING
# ==========================================

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #0b1020, #15132b, #101827);
        color: #f8fafc;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #17152b, #111827);
        border-right: 1px solid #343052;
    }

    h1, h2, h3 {
        color: #e9d5ff !important;
    }

    .stButton > button {
        background: linear-gradient(90deg, #7c3aed, #4f46e5);
        color: white;
        border: 1px solid #514477;
        border-radius: 10px;
        padding: 8px 16px;
        font-weight: 600;
        transition: 0.2s ease;
    }

    .stButton > button:hover {
        background: linear-gradient(90deg, #9333ea, #6366f1);
        border-color: #a78bfa;
        transform: translateY(-1px);
    }

    .stTextInput input,
    .stTextArea textarea {
        background-color: #1e1b35;
        color: white;
        border: 1px solid #514477;
        border-radius: 10px;
    }

    [data-testid="stChatInput"] {
        border: 1px solid #7c3aed;
        border-radius: 15px;
        background: #1e1b35;
    }

    [data-testid="stChatInput"] textarea {
        color: white;
    }

    [data-testid="stChatMessage"] {
        background: rgba(35, 31, 65, 0.78);
        border: 1px solid #514477;
        border-radius: 15px;
        padding: 12px;
        margin-bottom: 10px;
    }

    [data-testid="stMetric"] {
        background: linear-gradient(135deg, #211b40, #17243b);
        border: 1px solid #514477;
        border-radius: 15px;
        padding: 16px;
    }

    [data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 15px;
        border-color: #514477;
    }

    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #c4b5fd !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:
    st.markdown(
        """
        <div style="
            padding: 18px 10px;
            text-align: center;
            background: linear-gradient(135deg, #31205c, #252b55);
            border: 1px solid #514477;
            border-radius: 15px;
            margin-bottom: 18px;
        ">
            <div style="font-size: 38px;">🤖</div>
            <h2 style="color: #e9d5ff; margin: 5px 0;">IntelliChat</h2>
            <p style="color: #c4b5fd; font-size: 12px; margin: 0;">
                YOUR SMART AI ASSISTANT
            </p>
            <p style="color: #9ca3af; font-size: 11px; margin-top: 8px;">
                Powered by Groq AI
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.button("➕ New Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.active_chat_id = None
        st.rerun()

    st.divider()

    st.subheader("🎯 Response Preferences")
    response_style = st.selectbox(
        "Choose Response Style",
        ["Beginner", "Balanced", "Advanced", "Concise"],
        index=1,
    )

    st.divider()

    st.subheader("🧠 Smart Memory")
    new_memory = st.text_input(
        "What should IntelliChat remember?",
        key="new_memory_input",
        placeholder="Enter something important...",
    )

    if st.button("Save Memory", use_container_width=True):
        if new_memory.strip():
            save_memory(new_memory.strip())
            st.session_state.new_memory_input = ""
            st.success("Memory saved successfully!")
            st.rerun()
        else:
            st.warning("Please enter something to remember.")

    memories = get_memories()
    st.caption("Your Saved Memories")

    if memories:
        for memory in memories:
            st.write("📌 " + memory["memory"])
            if st.button(
                "Delete",
                key=f"delete_memory_{memory['id']}",
                use_container_width=True,
            ):
                delete_memory(memory["id"])
                st.rerun()
    else:
        st.info("No memories saved yet.")

    st.divider()

    st.subheader("📝 Text Summarizer")
    text_to_summarize = st.text_area(
        "Enter text to summarize:",
        height=130,
        key="summary_input",
    )

    if st.button("Generate Summary", use_container_width=True):
        if text_to_summarize.strip():
            st.session_state.generated_summary = summarize_text(
                text_to_summarize.strip(),
                sentence_count=3,
            )
            st.success("Summary generated!")
        else:
            st.warning("Please enter some text.")

    st.divider()

    st.subheader("🕘 Recent Conversations")
    chats = get_all_chats()

    if chats:
        for chat in chats:
            chat_id = chat["id"]
            chat_title = chat["title"]

            if st.button(
                f"💬 {chat_title}",
                key=f"open_chat_{chat_id}",
                use_container_width=True,
            ):
                st.session_state.active_chat_id = chat_id
                st.session_state.messages = get_chat_messages(chat_id)
                st.rerun()

            if st.button(
                f"🗑️ Delete conversation",
                key=f"delete_chat_{chat_id}",
                use_container_width=True,
            ):
                delete_chat(chat_id)

                if st.session_state.active_chat_id == chat_id:
                    st.session_state.active_chat_id = None
                    st.session_state.messages = []

                st.rerun()

            st.caption(f"Updated: {chat['updated_at']}")
    else:
        st.caption("Your conversations will appear here.")

    st.divider()
    st.caption("Powered by IntelliChat AI")


# ==========================================
# MAIN HEADER
# ==========================================

st.title("✨ IntelliChat")
st.write("Your intelligent NLP-powered conversational assistant.")

if st.session_state.generated_summary:
    with st.container(border=True):
        st.subheader("📄 Generated Summary")
        st.write(st.session_state.generated_summary)
        if st.button("Clear Summary"):
            st.session_state.generated_summary = None
            st.rerun()


# ==========================================
# WELCOME SCREEN
# ==========================================

if not st.session_state.messages:
    st.markdown(
        """
        <div style="text-align: center; padding: 30px 10px 18px;">
            <h1 style="
                font-size: 42px;
                background: linear-gradient(90deg, #c084fc, #818cf8);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            ">
                Welcome to IntelliChat AI
            </h1>
            <p style="font-size: 17px; color: #c4b5fd;">
                Your Intelligent AI-Powered Conversational Assistant
            </p>
            <p style="color: #9ca3af;">
                Ask questions, explore ideas and make learning smarter.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("### ✨ What would you like to explore?")
    prompt_col1, prompt_col2 = st.columns(2)

    with prompt_col1:
        if st.button(
            "🤖 Explain Artificial Intelligence",
            use_container_width=True,
        ):
            st.session_state.suggested_prompt = (
                "Explain Artificial Intelligence with real-life examples."
            )
            st.rerun()

        if st.button(
            "🐍 Learn Python Programming",
            use_container_width=True,
        ):
            st.session_state.suggested_prompt = (
                "Teach me Python programming from beginner level."
            )
            st.rerun()

    with prompt_col2:
        if st.button(
            "🧠 Explore Machine Learning",
            use_container_width=True,
        ):
            st.session_state.suggested_prompt = (
                "Explain Machine Learning and its types."
            )
            st.rerun()

        if st.button(
            "📝 Learn about NLP Summarization",
            use_container_width=True,
        ):
            st.session_state.suggested_prompt = (
                "Explain how text summarization works in NLP."
            )
            st.rerun()

    st.divider()

    st.markdown("### 📊 Dashboard Overview")
    all_chats = get_all_chats()
    all_memories = get_memories()

    metric1, metric2, metric3, metric4 = st.columns(4)

    metric1.metric("💬 Conversations", len(all_chats))
    metric2.metric("📨 Current Chat Messages", len(st.session_state.messages))
    metric3.metric("🧠 Saved Memories", len(all_memories))
    metric4.metric("⚡ AI Assistant", "Active")

    st.divider()

    st.markdown("### ✨ Explore IntelliChat Features")
    st.write(
        "Powerful AI and NLP capabilities designed to make "
        "your conversations smarter."
    )

    feature_col1, feature_col2 = st.columns(2)

    with feature_col1:
        with st.container(border=True):
            st.markdown("#### 🤖 AI Chat Assistant")
            st.write("Get intelligent responses through an AI-powered conversational engine.")

        with st.container(border=True):
            st.markdown("#### 🧠 Smart Memory")
            st.write("Save important information and use it in future conversations.")

        with st.container(border=True):
            st.markdown("#### 🎯 Adaptive Responses")
            st.write("Choose Beginner, Balanced, Advanced or Concise response styles.")

    with feature_col2:
        with st.container(border=True):
            st.markdown("#### 📊 Sentiment Analysis")
            st.write("Understand the emotional tone of your messages.")

        with st.container(border=True):
            st.markdown("#### 🔑 Keyword Extraction")
            st.write("Identify important keywords from your input.")

        with st.container(border=True):
            st.markdown("#### 📝 Text Summarization")
            st.write("Generate concise summaries from longer paragraphs.")

    with st.expander("ℹ️ About IntelliChat & Technology Stack"):
        st.markdown("**IntelliChat AI**")
        st.write(
            "IntelliChat is an NLP-powered conversational assistant "
            "designed to provide intelligent responses, understand user "
            "messages and improve interaction through smart memory."
        )

        tech_col1, tech_col2 = st.columns(2)

        with tech_col1:
            st.markdown(
                """
                - **Python** – Core programming
                - **Streamlit** – Web dashboard
                - **Groq API** – AI response generation
                - **SQLite** – Conversation storage
                """
            )

        with tech_col2:
            st.markdown(
                """
                - **NLTK** – Text preprocessing
                - **TextBlob** – Sentiment analysis
                - **Regex** – Text processing
                - **Collections** – Keyword frequency
                """
            )


# ==========================================
# DISPLAY EXISTING CHAT MESSAGES
# ==========================================

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ==========================================
# CHAT INPUT AND RESPONSE
# ==========================================

suggested_prompt = st.session_state.suggested_prompt
st.session_state.suggested_prompt = None

user_input = suggested_prompt or st.chat_input("Message IntelliChat...")

if user_input:
    # Create a conversation if this is a new chat.
    if st.session_state.active_chat_id is None:
        chat_id = create_chat(user_input[:35])
        st.session_state.active_chat_id = chat_id

    chat_id = st.session_state.active_chat_id

    # Analyze the user's message.
    sentiment_result = analyze_sentiment(user_input)
    keywords = extract_keywords(user_input)

    # Save and display the user's message.
    save_message(chat_id, "user", user_input)

    with st.chat_message("user"):
        st.markdown(user_input)
        st.caption(
            f"🧠 Sentiment: {sentiment_result['sentiment']} "
            f"(Polarity: {sentiment_result['polarity']:.2f})"
        )
        if keywords:
            st.caption("🔑 Important Keywords: " + ", ".join(keywords))

    # Prepare conversation context.
    conversation_messages = list(st.session_state.messages)
    conversation_messages.append(
        {"role": "user", "content": user_input}
    )

    # Add saved memories as context when available.
    current_memories = get_memories()
    memory_context = "\n".join(
        memory["memory"] for memory in current_memories
    )

    if memory_context:
        conversation_messages.insert(
            0,
            {
                "role": "system",
                "content": (
                    "Relevant information remembered about the user:\n"
                    f"{memory_context}\n"
                    "Use these memories only when relevant. "
                    "Do not invent additional personal information."
                ),
            },
        )

    # Generate and display the assistant's response.
    with st.chat_message("assistant"):
        with st.spinner("IntelliChat is thinking..."):
            response = generate_response(
                conversation_messages,
                response_style=response_style,
            )

        st.markdown(response)

    # Save the assistant response and update this session.
    save_message(chat_id, "assistant", response)

    st.session_state.messages.extend(
        [
            {"role": "user", "content": user_input},
            {"role": "assistant", "content": response},
        ]
    )

    st.rerun()
