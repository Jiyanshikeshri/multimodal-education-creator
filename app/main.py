import streamlit as st
from llm_service import generate_content_with_context
from image_service import generate_image
from storage import load_chats, save_chats

st.set_page_config(page_title="Multimodal Education Creator", layout="wide")

st.title("📚 Multimodal Education Creator")

# ---------------- SESSION STATE ----------------
if "chats" not in st.session_state:
    st.session_state.chats = load_chats()

if "current_chat" not in st.session_state:
    st.session_state.current_chat = None

# ---------------- SIDEBAR ----------------
st.sidebar.title("📂 Chats")

if st.sidebar.button("➕ New Chat"):
    st.session_state.current_chat = None

for chat_name in st.session_state.chats:
    if st.sidebar.button(f"💬 {chat_name}"):
        st.session_state.current_chat = chat_name

# ---------------- CHAT DISPLAY ----------------
if st.session_state.current_chat:

    for chat in st.session_state.chats[st.session_state.current_chat]:
        with st.chat_message("user"):
            st.markdown(chat["user"])

        with st.chat_message("assistant"):

            output = chat["bot"]

            if "Flashcards:" in output:
                parts = output.split("Flashcards:")
                explanation = parts[0]
                flashcards = parts[1] if len(parts) > 1 else "Flashcards not generated"
            else:
                explanation = output
                flashcards = "Flashcards not generated"

            st.markdown("📖 **Explanation**")
            st.write(explanation)

            st.markdown("🧠 **Flashcards**")
            st.text(flashcards)

            st.markdown("🖼️ **Image**")
            img_path = generate_image(chat["user"])

            if img_path:
                st.image(img_path)
            else:
                st.image(f"https://source.unsplash.com/800x500/?{chat['user']},education")

# ---------------- CHAT INPUT ----------------
prompt = st.chat_input("Ask anything...")

if prompt:

    # New chat
    if st.session_state.current_chat is None:
        st.session_state.current_chat = prompt
        st.session_state.chats[prompt] = []

    # Build context
    messages = []
    for chat in st.session_state.chats[st.session_state.current_chat]:
        messages.append({"role": "user", "content": chat["user"]})
        messages.append({"role": "assistant", "content": chat["bot"]})

    messages.append({"role": "user", "content": prompt})

    # Generate
    with st.spinner("Thinking..."):
        output = generate_content_with_context(messages)

    # Save chat
    st.session_state.chats[st.session_state.current_chat].append({
        "user": prompt,
        "bot": output
    })

    # SAVE TO FILE
    save_chats(st.session_state.chats)

    st.rerun()