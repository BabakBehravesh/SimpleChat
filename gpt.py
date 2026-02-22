from openai import OpenAI
import os

prompt = "How are you today?"

client = OpenAI(
    api_key=os.getenv("OPEN_API_KEY")
)

chat_completion = client.chat.completions.create(  # Note: it's completions (plural)
    messages=[
        {
            "role": "user",        
            "content": prompt,      
            "temprature": 0.5
        }
    ],
    model="gpt-4o-mini",            
    max_tokens=250                   
)

print(chat_completion.choices[0].message.content)