
from google import genai

client = genai.Client(
    api_key="AIzaSyBdKFI0aJCKsHy_7ufQ8rJEvqRI83_mkpo"
)
response = client.models.generate_content(
    model="gemini-2.5-flash", contents="Explain how AI works in a few words"
)
print(response.text)
