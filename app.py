import os
import streamlit as st
from openai import OpenAI

from safety import check_message
from evaluation import evaluate_response
from logger import log_message


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Chat Assistant",
    page_icon="🤖",
    layout="centered"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown(
    """
    <style>
        .main {
            padding-top: 20px;
        }

        .title {
            text-align: center;
            font-size: 42px;
            font-weight: bold;
            margin-bottom: 5px;
        }

        .subtitle {
            text-align: center;
            color: #777;
            margin-bottom: 30px;
        }

        .stChatMessage {
            border-radius: 12px;
        }

        footer {
            visibility: hidden;
        }
    </style>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.markdown(
    '<div class="title">🤖 AI Chat Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Ask questions and get intelligent AI responses</div>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# GET API KEY
# --------------------------------------------------

def get_api_key():

    # Streamlit Cloud Secrets
    try:
        if "" in st.secrets:
            return st.secrets[""]
    except Exception:
        pass

    # Environment variable
    return os.getenv("")


API_KEY =""




# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.header("⚙️ Settings")

    model = st.selectbox(
        "Select Model",
        [
            "openai/gpt-4o-mini",
            "openai/gpt-4o"
        ]
    )

    temperature = st.slider(
        "Response Creativity",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1
    )

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.info(
        "This application runs on Streamlit Cloud, "
        "so it can remain available even when your VS Code is closed."
    )


# --------------------------------------------------
# CHECK API KEY
# --------------------------------------------------

if not API_KEY:

    st.error("⚠️ OpenRouter API key is not configured.")

    st.info(
        "For Streamlit Cloud, add OPENROUTER_API_KEY "
        "inside App Settings → Secrets."
    )

    st.stop()


# --------------------------------------------------
# OPENROUTER CLIENT
# --------------------------------------------------

client = OpenAI(
    api_key="",
    base_url="https://openrouter.ai/api/v1"
)


# --------------------------------------------------
# CHAT HISTORY
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# --------------------------------------------------
# DISPLAY OLD MESSAGES
# --------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# --------------------------------------------------
# USER INPUT
# --------------------------------------------------

user_input = st.chat_input(
    "Type your message here..."
)


if user_input:

    # ----------------------------------------------
    # SAFETY CHECK
    # ----------------------------------------------

    safe, safety_message = check_message(user_input)

    if not safe:

        st.warning(safety_message)

        st.session_state.messages.append(
            {
                "role": "user",
                "content": user_input
            }
        )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": safety_message
            }
        )

        st.rerun()


    # ----------------------------------------------
    # DISPLAY USER MESSAGE
    # ----------------------------------------------

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.chat_message("user"):
        st.markdown(user_input)


    # ----------------------------------------------
    # CREATE AI RESPONSE
    # ----------------------------------------------

    with st.chat_message("assistant"):

        response_placeholder = st.empty()

        try:

            response = client.chat.completions.create(
                model=model,
                messages=st.session_state.messages,
                temperature=temperature
            )

            assistant_response = response.choices[0].message.content

            response_placeholder.markdown(
                assistant_response
            )


            # --------------------------------------
            # EVALUATE RESPONSE
            # --------------------------------------

            evaluation = evaluate_response(
                user_input,
                assistant_response
            )


            # --------------------------------------
            # SAVE RESPONSE
            # --------------------------------------

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": assistant_response
                }
            )


            # --------------------------------------
            # LOG
            # --------------------------------------

            log_message(
                user_input,
                assistant_response,
                evaluation
            )


        except Exception as e:

            error_message = f"❌ Error: {str(e)}"

            response_placeholder.error(
                error_message
            )