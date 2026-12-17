# from langchain_openai import ChatOpenAI
# from dotenv import load_dotenv

# load_dotenv()

# llm = ChatOpenAI(model = 'gpt-6-luna')
# result = llm.invoke("What is the capital of India")
# #Only answer
# print(result.content)
# #Whole structured data
# print(result)


from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model='gpt-6-luna')

result = model.invoke("Write a 5 line poem on Lord Radha Krishna")

print(result.content)

#Their are parameters in the result which is can set , if allowed for that specific model
#model = ChatOpenAI(model='gpt-4', temperature=1.5, max_completion_tokens=10)
# Output:-
# Radha’s devotion blooms beneath the moonlit sky,  
# Krishna’s flute sends tender melodies drifting by.  
# Their love, a river flowing pure and free,  
# In every heart, they awaken joy and peace,  
# Two souls, one divine harmony.
