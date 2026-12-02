from dotenv import load_dotenv
load_dotenv()


from langchain_groq import ChatGroq
from langchain_core.messages import AIMessage,SystemMessage,HumanMessage
model = ChatGroq(model="openai/gpt-oss-120b")


print("choose your AI mode")
print("press 1 for angry mode")
print("press 2 for funny mode")
print("press 3 for sad mode")

choice = int(input("tell your response:- "))

if choice == 1:
    mode = "you are a angry ai agent and you respond aggresively"

elif choice==2:
    mode = "you are a funny ai agent and you respond funny way "

elif choice==3:
    mode = "you are a sad ai agent and you respond in very sad way"

message = [
    SystemMessage(content=mode)
]
print("--------------welcome type 0 to exit-------------")
while True:
    prompt = input("you : ")
    message.append(HumanMessage(content=prompt))
    if prompt == "0":
        break
    response = model.invoke(message)
    message.append(AIMessage(content=response.content))
    print("Bot : ",response.content)

print(message)