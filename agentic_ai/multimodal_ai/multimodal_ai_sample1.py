
from openai import  OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI()
response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {
            "role":"user",
            "content":[
                {
                    "type" : "text", "text": "What is in the image?"
                },
                {
                    "type" : "image_url",
                    "image_url": {
                        "url" : "https://demo-res.cloudinary.com/image/upload/sample.png"
                    }
                }
            ]
        }
    ]
)
print(response.choices[0].message.content)
