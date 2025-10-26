from google import genai
from google.genai.types import GenerateContentConfig

#Issue installing pip rich, not too worried about it as it is only for output.

client = genai.Client()
chat = client.chats.create(model='gemini-2.5-flash')

while True:

    question = input('Enter your message for the tutor:')
    response = chat.send_message(
        question,
            config=GenerateContentConfig(
             system_instruction = """You are a helpful coding tutor that provides clear and concise explanations along with code examples when necessary. 
             Do not provide full code without explanations. Be poitive and encouraging at all times."""
            )
)
    
    print(response.text)

