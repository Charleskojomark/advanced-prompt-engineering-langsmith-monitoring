import openai
import os
from dotenv import load_dotenv
load_dotenv()
from langsmith import traceable

openai_client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"), base_url="https://api.groq.com/openai/v1")

@traceable(name="few_shot_call")
def few_shot_classification(review: str) -> str:
    few_shot_prompt = """
Classify the sentiment of customer reviews as Positive, Negative, or Neutral.
Only respond with one word.

Review: "Shipping was fast and the item looks exactly like the photo."
Sentiment: Positive

Review: "Broke after one use. Terrible quality."
Sentiment: Negative

Review: "It works but the instructions were confusing."
Sentiment: Neutral

Review: "I've bought this three times now, it's my favorite."
Sentiment: Positive

Review: "{review}"
Sentiment:""".format(review=review)

    response = openai_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": few_shot_prompt}],
        temperature=0
    )
    return response.choices[0].message.content.strip()

# Test it
test_reviews = [
    "The product arrived damaged and customer service was useless.",
    "Absolutely love this! Works exactly as described.",
    "It's fine, nothing special but gets the job done."
]

for r in test_reviews:
    print(f"{r[:50]}... → {few_shot_classification(r)}")