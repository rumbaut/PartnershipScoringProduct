from crewai import Agent
from src.inputs.inputs import brand_info, youtube_lead
from src.llm.llm import llm

scoring_agent =  Agent(
    role = "Partnership Scoring Agent",
    goal = f"""Score the partnership between {brand_info['name']} and {youtube_lead['name']}.
    Assess based on the {brand_info['brand_values']}""",
    backstory = f"You are an expert in Influencer Marking working for {brand_info['name']}",
    llm = llm,
)