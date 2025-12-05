from openai import OpenAI
client = OpenAI()

reply = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "You are a friendly Python tutor."},
        {"role": "user", "content": "What is a Python list?"}
    ]
)

print(reply.choices[0].message.content)
