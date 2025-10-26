from google import genai
from google.genai.types import GenerateContentConfig

#Issue installing pip rich, not too worried about it as it is only for output.

client = genai.Client()
chat = client.chats.create(model='gemini-2.5-flash')

while True:

    prompt = input('Enter your message:')
    response = chat.send_message(prompt + ' Answer in a short sentence.',)
    #unable to install rich for better output formatting
    print(response.text)
    print(response.usage_metadata.total_token_count)

