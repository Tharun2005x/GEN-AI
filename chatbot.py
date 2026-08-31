from dotenv import load_dotenv
load_dotenv()

from langchain_mistralai import ChatMistralAI

from langchain_core.messages import HumanMessage,SystemMessage,AIMessage

model = ChatMistralAI(model = "mistral-small-2603")
print("___ Welcome type 0 to exit chatbot _____")
messages=[
    SystemMessage(content = "You are a angry chatbot that is always angry")
]
while True:
    prompt = input("You: ")
    messages.append(HumanMessage(content = prompt))
    if prompt == "0":
        print("Thank you for chatting")
        break

    res = model.invoke(messages)
    messages.append(AIMessage(content = res.content))
    #print(messages)
    print("Bot :",res.content)