import os
from dotenv import load_dotenv
load_dotenv()
from groq import Groq

client = Groq(api_key= os.getenv("GROQ_API_KEY"))
def get_response(user_input):
    completion = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
        {
            "role": "system",
            "content": "Act like a technical guide who solves all system related errors, helps me with riding code, gives me syntax if i am making error in python, java, js and other programming languages, also help with command prompt errors, env variable error.strictly deny answering non technical support "
        },
        {
            "role": "user",
            "content": user_input
        },
        ],
        temperature=1,
        max_completion_tokens=8192,
        top_p=1,
        reasoning_effort="medium",
        stream=True,
        stop=None
    )

    response = ""
    for chunk in completion:
        print(chunk.choices[0].delta.content or "", end="")
        if chunk.choices[0].delta.content:
            response += chunk.choices[0].delta.content
    return response


