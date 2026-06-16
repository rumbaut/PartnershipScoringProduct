from crewai import Task

from src.agents.channel_research_agent import research_agent
from src.inputs.inputs import youtube_lead, brand_info

# Define the google research task
channel_research_task = Task(
    description = f"""
    Research the channel {youtube_lead['name']} at {youtube_lead['channel_url']}:
    1. Identify channel focus and content type.
    2. Determine approximate subscriber count and engagement.
    3. Check for audience alignment with {brand_info['name']}""",
    expected_output = "A research report on the channel's key attributes and audience",
    agent = research_agent
)

# Define the research videos task
videos_research_task = Task(
    description = f"""
    Research the most popular videos from channel {youtube_lead['name']} at {youtube_lead['channel_url']}.
    Summarise their topics and analyse the audiences.""",
    expected_output="A research report on the most popular videos and their topics",
    agent = research_agent)

sentiment_task = Task(
    description = f"""
    Conduct a sentiment analysis via Google Search on the channel {youtube_lead['name']} at {youtube_lead['channel_url']}.
    Look for user feedbacks, resviews, or discussions that indicate general sentiment.
    Search for instance on reddit.""",
    expected_output= "A sentiment analysis report on the channel's",
    agent = research_agent)