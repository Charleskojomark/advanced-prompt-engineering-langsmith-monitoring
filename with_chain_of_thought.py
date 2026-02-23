import openai
import os
from dotenv import load_dotenv
load_dotenv()
from langsmith import traceable

openai_client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"), base_url="https://api.groq.com/openai/v1")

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


reasoning_problem = """
A retail company has 3 warehouses. Warehouse A has 1,200 units of Product X,
Warehouse B has 850 units, and Warehouse C has 2,100 units. The company receives
an order for 3,500 units. Warehouse A can ship at $2/unit, B at $1.50/unit,
and C at $3/unit. What is the minimum cost to fulfill the order?
"""

@traceable(name="chain_of_thought_call")
def call_with_cot(problem: str) -> str:
    return call_openai(
        system_prompt="You are a helpful assistant.",
        user_prompt=f"""Solve this step by step. Show each step of your reasoning 
clearly before giving your final answer.

Problem: {problem}

Let's think through this step by step:"""
    )

logic_problem = """
A company is deciding between two marketing campaigns.
Campaign A costs $50,000 and historically converts 3% of leads at an average 
order value of $200. The campaign is expected to reach 100,000 people.
Campaign B costs $30,000, converts 5% of leads at $120 average order value,
and reaches 60,000 people. Which campaign has the better ROI?
"""

result_cot = print(call_with_cot(logic_problem))

# result_cot = call_with_cot(reasoning_problem)
print("With CoT:", result_cot)