from openai import OpenAI

client = OpenAI()


def summarise(text: str) -> str:
    reply = client.chat.completions.create(
        model="gpt-4-32k",
        messages=[{"role": "user", "content": f"Summarise: {text}"}],
    )
    return reply.choices[0].message.content
