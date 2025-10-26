from google import genai
from google.genai.types import GenerateContentConfig
import sys
#Issue installing pip rich, not too worried about it as it is only for output.

client = genai.Client()
chat = client.chats.create(model='gemini-2.5-flash')

try:
    with open('chat_system_instruction.txt','r') as f: #read system instruction from txt file
        system_instruction_text = f.read()
except:
    print("System instruction file not found. Quitting.")
    sys.exit(1)

while True:
    question = input('Enter your question for Betty:')
    response = chat.send_message(
        question,
            config=GenerateContentConfig(
             system_instruction = system_instruction_text
                
            )
)
    
    print(response.text)
