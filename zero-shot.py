import openai
import os
from dotenv import load_dotenv
load_dotenv()
from langsmith import traceable

openai_client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"), base_url="https://api.groq.com/openai/v1")

@traceable(name="zero_shot_call")
def call_openai(system_prompt: str, user_prompt: str, model="llama-3.3-70b-versatile") -> str:
    response = openai_client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.3
    )
    return response.choices[0].message.content


# article = """
# Tesla reported record quarterly revenue of $25.2 billion, up 9% year-over-year,
# driven by strong Model Y sales in Europe and a rebound in China deliveries.
# However, operating margins contracted to 7.3% from 11.4% a year ago due to
# aggressive price cuts and increased R&D spending on the next-generation platform.
# CEO Elon Musk said the company expects volume growth of roughly 20–30% in 2025,
# contingent on the launch of its affordable model.
# """

# result = call_openai(
#     system_prompt="You are a helpful assistant.",
#     user_prompt=f"Summarize the following article in 2 sentences:\n\n{article}"
# )
# print(result)

reviews = [
    "The product arrived damaged and customer service was useless.",
    "Absolutely love this! Works exactly as described.",
    "It's fine, nothing special but gets the job done."
]

for review in reviews:
    result = call_openai(
        system_prompt="You are a helpful assistant.",
        user_prompt=f"Classify the sentiment of this review as Positive, Negative, or Neutral:\n\n{review}"
    )
    print(f"Review: {review[:40]}... → {result}")