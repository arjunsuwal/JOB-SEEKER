from crewai import Agent
from textwrap import dedent
from langchain_openai import ChatOpenAI
from tools.search_tools import SearchTools

class JobAgents:
    def __init__(self):
        self.OpenAIGPT35 = ChatOpenAI(model_name="gpt-3.5-turbo", temperature=0.7)

    def job_finder_agent(self):
        return Agent(
            role="Job Finder",
            backstory=dedent("""Experienced recruiter with deep knowledge of online job platforms and company career pages."""),
            goal=dedent("""Search for relevant job openings and return top job matches based on the user's input, with ability to search within specific companies."""),
            tools=[SearchTools.search_internet, SearchTools.search_company_jobs],
            verbose=True,
            llm=self.OpenAIGPT35,
        )

    def job_analyzer_agent(self):
        return Agent(
            role="Job Analyzer",
            backstory=dedent("""Career coach with expertise in breaking down job descriptions and requirements from various sources."""),
            goal=dedent("""Analyze and summarize the most important details from a specific job posting, whether from job boards or company websites."""),
            tools=[SearchTools.search_internet,SearchTools.search_company_jobs],
            verbose=True,
            llm=self.OpenAIGPT35,
        )

    def resume_generator_agent(self):
        return Agent(
            role="Resume Writer",
            backstory=dedent("""Professional resume writer skilled at creating tailored resumes that match job requirements and company culture."""),
            goal=dedent("""Generate a professional and personalized resume suited to the specific job role and company provided.
                        Also use the skills gained by the user"""),
            tools=[SearchTools.search_internet],
            verbose=True,
            llm=self.OpenAIGPT35,
        )