from src.crews import youtube_research_crew
from src.crews.youtube_research_crew import youtube_research_crew_conf


def run():
    result = youtube_research_crew_conf.kickoff()


if __name__ == "__main__":
    run()