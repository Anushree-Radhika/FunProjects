from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-4-hydrogen')

messages = [
    SystemMessage(content='You are a help assistant'),
    HumanMessage(content='Tell me about LangChain')
]
result = model.invoke(messages)
messages.append(AIMessage(content = result.content))

print(messages)

# from langchain_core.prompts import ChatPromptTemplate

# chat_template = ChatPromptTemplate([
#     ('system', 'You are a helpful {domain} expert'),
#     ('human', 'Explain in simple terms, what is {topic}')
# ])

# prompt = chat_template.invoke({'domain':'cricket','topic':'Dusra'})

# print(prompt)
