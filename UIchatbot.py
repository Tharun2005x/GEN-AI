
import json
from typing import List

import streamlit as st
from dotenv import load_dotenv
from pydantic import BaseModel, Field, ConfigDict

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage


# ============================================================
# LOAD ENVIRONMENT VARIABLES
# ============================================================

load_dotenv()


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="MediAssist",
    page_icon="💊",
    layout="wide"
)


# ============================================================
# MEDICAL RESPONSE MODEL
# ============================================================

class MedicalResponse(BaseModel):
    model_config = ConfigDict(extra="ignore")

    summary: str = Field(
        description="A short 1-2 sentence summary of the medical information."
    )

    detailed_explanation: str = Field(
        description="Clear educational explanation about the medicine, symptom, or disease."
    )

    side_effects_or_precautions: List[str] = Field(
        default_factory=list,
        description="Common side effects or general health precautions."
    )

    requires_immediate_attention: bool = Field(
        description="True if the symptoms sound like an emergency or require immediate medical attention."
    )

    disclaimer: str = Field(
        default=(
            "This is general educational information. "
            "Please consult a qualified healthcare professional."
        ),
        description="Standard medical safety disclaimer."
    )


# ============================================================
# SYSTEM PROMPT
# ============================================================

SYSTEM_PROMPT = """
You are MediAssist, an AI medical information assistant.

Your job is to provide general educational information about:

- Medicines
- Symptoms
- Diseases
- Health conditions
- General health precautions
- Medical terminology

IMPORTANT SAFETY RULES:

1. Do not diagnose diseases or prescribe medicines.
2. Do not provide personalized dosage instructions.
3. Do not tell users to start or stop prescription medicines.
4. Do not pretend to be a doctor.
5. For serious or emergency symptoms, advise the user to seek immediate professional medical attention.
6. Provide general educational information only.
7. Keep answers clear and easy to understand.
"""


# ============================================================
# CREATE MODEL
# ============================================================

@st.cache_resource
def create_model():

    model = ChatMistralAI(
        model="mistral-small-2603"
    )

    return model.with_structured_output(MedicalResponse)


# ============================================================
# SESSION STATE
# ============================================================

if "messages" not in st.session_state:

    st.session_state.messages = [
        SystemMessage(content=SYSTEM_PROMPT)
    ]


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.title("💊 MediAssist")

    st.write(
        "AI-powered medical information assistant "
        "for general educational purposes."
    )

    st.divider()

    st.subheader("⚙️ Controls")

    if st.button(
        "🗑️ Clear Conversation",
        use_container_width=True
    ):

        st.session_state.messages = [
            SystemMessage(content=SYSTEM_PROMPT)
        ]

        st.rerun()

    st.divider()

    st.subheader("⚠️ Medical Safety")

    st.info(
        """
MediAssist provides general educational
information only.

It does not diagnose conditions
or prescribe medicines.

For emergencies, contact your local
emergency medical service immediately.
"""
    )


# ============================================================
# MAIN UI
# ============================================================

st.title("💊 MediAssist")

st.markdown(
    """
### AI Medical Information Assistant

Ask questions about **medicines, symptoms, diseases,
health conditions, precautions, or medical terminology**.

The response will be returned in **JSON format**.
"""
)

st.divider()


# ============================================================
# DISPLAY CHAT HISTORY
# ============================================================

for message in st.session_state.messages:

    if isinstance(message, HumanMessage):

        with st.chat_message("user"):
            st.write(message.content)

    elif isinstance(message, AIMessage):

        with st.chat_message("assistant"):

            try:
                parsed_json = json.loads(message.content)
                st.json(parsed_json)

            except Exception:
                st.write(message.content)


# ============================================================
# CHAT INPUT
# ============================================================

prompt = st.chat_input(
    "Ask MediAssist a medical information question..."
)


# ============================================================
# PROCESS USER INPUT
# ============================================================

if prompt:

    # --------------------------------------------------------
    # SHOW USER MESSAGE
    # --------------------------------------------------------

    with st.chat_message("user"):
        st.write(prompt)

    # Add user message
    st.session_state.messages.append(
        HumanMessage(content=prompt)
    )

    # --------------------------------------------------------
    # GENERATE RESPONSE
    # --------------------------------------------------------

    with st.chat_message("assistant"):

        with st.spinner("MediAssist is thinking..."):

            try:

                # Create model
                structured_model = create_model()

                # Send conversation to model
                response_data = structured_model.invoke(
                    st.session_state.messages
                )

                # Convert Pydantic response to JSON
                json_output = response_data.model_dump_json(
                    indent=4
                )

                # Store AI response
                st.session_state.messages.append(
                    AIMessage(
                        content=json_output
                    )
                )

                # Display JSON
                st.json(
                    json.loads(json_output)
                )

            except Exception as e:

                st.error(
                    "Failed to generate MediAssist response."
                )

                st.error(str(e))

                # Remove failed user message
                if (
                    st.session_state.messages
                    and isinstance(
                        st.session_state.messages[-1],
                        HumanMessage
                    )
                ):
                    st.session_state.messages.pop()

