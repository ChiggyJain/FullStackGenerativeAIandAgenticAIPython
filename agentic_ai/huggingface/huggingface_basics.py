
"""
1) We have just installed pip3.9 install -U "huggingface_hub[cli]" on main-terminal
and given access token for login purpose [huggingface-cli login]
2) We are not downloading locally given below model
3) We are not installing pytorch, transformer library locally
4) Below given code is just simulation only and it's run when we all required things on our local machine
"""


# Use a pipeline as a high-level helper
from transformers import pipeline

pipe = pipeline("image-text-to-text", model="google/gemma-3-4b-it")
messages = [
    {
        "role": "user",
        "content": [
            {"type": "image", "url": "https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/p-blog/candy.JPG"},
            {"type": "text", "text": "What animal is on the candy?"}
        ]
    },
]
pipe(text=messages)