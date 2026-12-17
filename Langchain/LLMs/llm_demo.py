from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model = 'gpt-6-luna')
result = llm.invoke("What is the capital of India")
#Only answer
print(result.content)
#Whole structured data
print(result)
