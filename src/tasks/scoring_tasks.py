from crewai import Task

from src.agents.scoring_agent import scoring_agent
from src.inputs.inputs import brand_info, youtube_lead
from src.models.score import Score
from src.tasks.research_channel_tasks import channel_research_task, videos_research_task, sentiment_task

scoring_task = Task(
    description = f"""
    Score the partnership between {brand_info['name']} and {youtube_lead['name']}""",
    expected_output = "A score between 1 and 10 and justification for the scoring. An explanation of the score indicating what fits the brand and what does not",
    agent = scoring_agent,
    context = [channel_research_task, videos_research_task, sentiment_task],
    output_pydantic= Score
)