from crewai import Crew, Process

from src.agents.channel_research_agent import research_agent
from src.agents.scoring_agent import scoring_agent
from src.tasks.research_channel_tasks import channel_research_task, videos_research_task, sentiment_task
from src.tasks.scoring_tasks import scoring_task

youtube_research_crew_conf =  Crew(
    agents = [research_agent, scoring_agent],
    tasks = [channel_research_task, videos_research_task, sentiment_task, scoring_task],
    process = Process.sequential,
    verbose = True
)

