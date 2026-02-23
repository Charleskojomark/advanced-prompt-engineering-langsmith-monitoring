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

scenario = """
Our e-commerce startup has been growing 40% month-over-month for 6 months 
but is burning $200K/month with only 8 months of runway left. 
Should we raise a new funding round now or try to reach profitability first?
"""

roles = {
    "General Assistant": "You are a helpful assistant.",
    "Venture Capitalist": """You are a seasoned venture capitalist with 20 years 
        of experience funding high-growth startups. You think in terms of TAM, 
        growth multiples, and portfolio risk.""",
    "CFO": """You are a Chief Financial Officer with deep expertise in startup 
        finance, burn rate management, and fundraising strategy. You prioritize 
        financial sustainability and downside protection.""",
    "Startup Founder": """You are an experienced startup founder who has 
        successfully navigated two funding rounds and one near-death experience 
        with runway. You give candid, battle-tested advice."""
}

@traceable(name="role_based_call")
def role_based_response(role_name: str, system_prompt: str, scenario: str) -> str:
    result = call_openai(system_prompt=system_prompt, user_prompt=scenario)
    print(f"\n{'='*60}")
    print(f"ROLE: {role_name}")
    print(f"{'='*60}")
    print(result)
    return result

results = {}
for role_name, system_prompt in roles.items():
    results[role_name] = role_based_response(role_name, system_prompt, scenario)