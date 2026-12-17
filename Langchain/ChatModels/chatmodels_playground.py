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
Paid
from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

# model = ChatAnthropic(model='claude-3-5-sonnet-20241022')

result = model.invoke('What is the capital of India')

print(result.content)
# ###################################################################
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-4-hydrogen')

result = model.invoke("Write a 5 line poem on Lord Radha Krishna")

print(result.text)

# Beneath the boughs of emerald trees,
# Lord Krishna’s flute enchants the breeze.
# Sweet Radha listens, full of grace,
# Two souls entwined in love’s embrace,
# A timeless bond of endless peace.

# Beneath the trees in Vrindavan's sweet glade,
# Where Krishna's flute a timeless tune has played,
# Fair Radha's heart beats softly to his call,
# A sacred bond that shines above it all,
# Two souls as one, in love that will not fade.

