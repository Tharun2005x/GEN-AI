from dotenv import load_dotenv
import os
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq
from langchain_mistralai import ChatMistralAI
from langchain.chat_models import init_chat_model
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint


# # model = ChatMistralAI(model = "mistral-small-2603")
# # model = chatGroq(model = " ")
# # model = ChatGoogleGenerativeAI(model = "gemini-2.5-flash")


# # res = model.invoke("tell me about Dhoni")
# # print(res.content)

# #Way 2
# # model = init_chat_model("google_genai:gemini-3.7-flash")
# # res = model.invoke("tell me about prabhas")
# # print(res.content)

# #way 3
# # model = init_chat_model("gemini-2.5-flash",model_provider="google-genai")
# # res = model.invoke("tell me about allu arjun")
# # print(res.content)


# # model = ChatMistralAI(model = "mistral-small-2603")
# # res = model.invoke("tell me about allu arjun",temprature=0.1,max_tokens=100)
# # print(res.content)

# #top k count limit restict the model look at first k = 5  and top p probability limit selecting the words up to the predictions

# hf_token = os.getenv("Hugging")
# llm = HuggingFaceEndpoint(
#     repo_id = "superwhisper/s1-mini"
# )

# model = ChatHuggingFace(llm = llm)
# res = model.invoke("tell me a joke about programmers",temperature=0.1,max_tokens=100)
# print(res.content)

import os
from dotenv import load_dotenv
load_dotenv()
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
llm = HuggingFaceEndpoint(
    repo_id="deepseek-ai/DeepSeek-V3-0324",
    huggingfacehub_api_token=os.getenv("HUGGINGFACE_API_KEY"),
)
model = ChatHuggingFace(llm=llm)
res = model.invoke(
    "tell about lpu fake jobs."
)
print(res.content)