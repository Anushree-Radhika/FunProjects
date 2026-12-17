from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-4-hydrogen')

# while(True):
#     userInput = input('You: ')
#     if userInput == 'exit':
#         break
#     result = model.invoke(userInput)
#     print("AI: ",result.text)

# Here there is no context of the previous history

chat_history = []

while True:
    user_input = input('You: ')
    chat_history.append(user_input)
    if user_input == 'exit':
        break
    result = model.invoke(chat_history)
    print('AI: ',result.text)

print(chat_history)

#Kounsa message kisne bheja h 

#Implementing a dictionary and messages in langchain
#System message , Human Message and AI message

