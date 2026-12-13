import streamlit as st
from pathlib import Path
from config import DEFAULT_MODEL, DEFAULT_TEMPERATURE, DEFAULT_SYSTEM_PROMPT
from database import (
    init_db,
    create_conversation,
    list_conversations,
    delete_conversation,
    add_message,
    get_messages,
)
from ai_engine import check_ollama_status, get_available_models, stream_chat_response

st.set_page_config(page_title="AXL Local AI", page_icon="🤖", layout="wide")
init_db()

if "current_conv_id" not in st.session_state:
    st.session_state.current_conv_id = None

# Sidebar
with st.sidebar:
    st.title("🤖 AXL Local AI")
    is_online = check_ollama_status()
    if is_online:
        st.success("Ollama Engine: Online")
    else:
        st.error("Ollama Engine: Offline (Run Ollama first)")

    models = get_available_models()
    selected_model = st.selectbox("Model", models, index=0)
    temperature = st.slider("Temperature", 0.0, 1.5, DEFAULT_TEMPERATURE, 0.1)

    # Prompt presets
    examples_dir = Path(__file__).parent / "examples"
    preset_files = ["Custom"] + [f.name for f in examples_dir.glob("*.txt")]
    preset = st.selectbox("System Prompt Preset", preset_files)

    if preset != "Custom":
        default_prompt = (examples_dir / preset).read_text(encoding="utf-8")
    else:
        default_prompt = DEFAULT_SYSTEM_PROMPT

    system_prompt = st.text_area("System Prompt", value=default_prompt, height=110)

    if st.button("➕ New Chat", use_container_width=True):
        st.session_state.current_conv_id = None
        st.rerun()

    st.divider()
    st.subheader("Chat History")
    for conv in list_conversations():
        col1, col2 = st.columns([4, 1])
        with col1:
            if st.button(conv["title"], key=f"open_{conv['id']}", use_container_width=True):
                st.session_state.current_conv_id = conv["id"]
                st.rerun()
        with col2:
            if st.button("🗑️", key=f"del_{conv['id']}"):
                delete_conversation(conv["id"])
                if st.session_state.current_conv_id == conv["id"]:
                    st.session_state.current_conv_id = None
                st.rerun()

# Main chat interface
st.header("Private Offline Workspace")

if st.session_state.current_conv_id is None:
    st.info("Start typing below to begin a new local conversation.")
    history = []
else:
    history = get_messages(st.session_state.current_conv_id)

for msg in history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask AXL anything locally..."):
    if st.session_state.current_conv_id is None:
        title = prompt[:36] + ("..." if len(prompt) > 36 else "")
        st.session_state.current_conv_id = create_conversation(
            title=title, model=selected_model, system_prompt=system_prompt
        )

    add_message(st.session_state.current_conv_id, "user", prompt)
    with st.chat_message("user"):
        st.markdown(prompt)

    api_messages = [{"role": m["role"], "content": m["content"]} for m in get_messages(st.session_state.current_conv_id)]

    with st.chat_message("assistant"):
        full_response = st.write_stream(
            stream_chat_response(
                messages=api_messages,
                model=selected_model,
                temperature=temperature,
                system_prompt=system_prompt,
            )
        )

    add_message(st.session_state.current_conv_id, "assistant", full_response)
