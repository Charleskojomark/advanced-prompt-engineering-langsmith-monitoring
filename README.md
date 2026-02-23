# Advanced Prompt Engineering Workshop

A hands-on lab where students explore and compare prompting techniques using multiple LLMs, with LangSmith for observability.

---

## What You'll Learn

- Zero-shot, few-shot, chain-of-thought, and role-based prompting
- How to apply each technique to real business tasks
- How to log and compare prompt runs using LangSmith
- How GPT, Claude, and Gemini respond differently to the same prompts

---

## Tools & Technologies

| Tool | Purpose |
|------|---------|
| OpenAI GPT | Primary LLM for experiments |
| LangSmith | Prompt tracing & observability |
| Python 3.8+ | Scripting experiments |

---

## Setup

**1. Clone the repo and create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  
```

**2. Install dependencies**
```bash
pip install openai langsmith python-dotenv
```

**3. Create a `.env` file**
```
OPENAI_API_KEY=your_openai_key
LANGCHAIN_API_KEY=your_langsmith_key
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=NameofprojectinLangsmith
```

---

## Prompting Techniques Covered

- **Zero-shot** — Task only, no examples
- **Few-shot** — 2–5 examples before the task
- **Chain-of-Thought** — Step-by-step reasoning
- **Role-based** — Expert persona via system prompt

---

## API Key Sources

- OpenAI → [platform.openai.com](https://platform.openai.com)
- LangSmith → [smith.langchain.com](https://smith.langchain.com)

---

