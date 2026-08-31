import json
from typing import List, Optional
from dotenv import load_dotenv
from pydantic import BaseModel, Field, ConfigDict
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

load_dotenv()


class MedicalResponse(BaseModel):
    # Added Pydantic Config to ignore extra fields the LLM might hallucinate
    model_config = ConfigDict(extra="ignore")
    
    summary: str = Field(description="A short 1-2 sentence summary of the medical information.")
    detailed_explanation: str = Field(description="Clear, educational explanation about the medicine, symptom, or disease.")
    side_effects_or_precautions: List[str] = Field(default=[], description="List of common side effects or general health precautions.")
    requires_immediate_attention: bool = Field(description="True if the symptoms described sound like an emergency or require a doctor.")
    disclaimer: str = Field(default="This is general educational information. Please consult a qualified healthcare professional.", description="Standard medical safety disclaimer.")


SYSTEM_PROMPT = """
You are MediAssist, an AI medical information assistant.

Your job is to provide general educational information about:
- Medicines, Symptoms, Diseases, Health conditions, General health precautions, Medical terminology

IMPORTANT SAFETY RULES:
1. Do not diagnose diseases or prescribe medicines.
2. Do not provide personalized dosage instructions.
3. Do not tell users to start or stop prescription medicines.
4. Do not pretend to be a doctor.
5. For serious or emergency symptoms, advise the user to seek immediate professional medical attention.
6. Provide general educational information only.
7. Keep answers clear and easy to understand.
"""

model = ChatMistralAI(model="mistral-small-2603")
structured_model = model.with_structured_output(MedicalResponse)


messages = [SystemMessage(content=SYSTEM_PROMPT)]

print("\n======================================")
print("        💊 MEDIASSIST (JSON API)")
print("======================================")
print("\nType '0' to exit.")
print("Type 'clear' to clear conversation.\n")


while True:
    prompt = input("YOU: ")

    if prompt.lower() == "0":
        print("\nMediAssist: Goodbye! Stay healthy. 👋")
        break

    if prompt.lower() == "clear":
        messages = [SystemMessage(content=SYSTEM_PROMPT)]
        print("\nMediAssist: Conversation cleared. 🗑️\n")
        continue

    if not prompt.strip():
        continue

    messages.append(HumanMessage(content=prompt))

    try:
        # Get structured Pydantic response
        response_data: MedicalResponse = structured_model.invoke(messages)

        # Convert to formatted JSON string
        json_output = response_data.model_dump_json(indent=4)

        # Store AI response in memory so context isn't lost
        messages.append(AIMessage(content=json_output))

        # Display JSON response
        print("\nMediAssist Output:")
        print(json_output)
        print()

    except Exception as e:
        print(f"\nError: {e}")
        print("Please check your API key, internet connection, or model constraints.\n")