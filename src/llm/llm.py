from crewai import LLM
import os
llm = LLM(
    model="openai/gpt-4o",
    api_key=os.environ["OPENAI_API_KEY"],
    temperature=0.5,
)