from crewai import Agent
from crewai_tools import SerperDevTool, ScrapeWebsiteTool, YoutubeChannelSearchTool, YoutubeVideoSearchTool

from src.inputs.inputs import youtube_lead, brand_info
from src.llm.llm import llm

research_agent = Agent(
    role = "Influencer researcher",
    goal = f"Research about {youtube_lead['name']}'s channel {youtube_lead['channel_url']} to assess their suitability for {brand_info['name']}",
    backstory = f"You are an expert in Influencer partnerships that align with {brand_info['name']} and its respective values: {brand_info['brand_values']}",
    llm = llm,
    tools = [SerperDevTool(), ScrapeWebsiteTool(), YoutubeChannelSearchTool(), YoutubeVideoSearchTool()]
)