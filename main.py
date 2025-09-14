from crewai import Crew
from textwrap import dedent
from agents import JobAgents
from tasks import JobTasks
from dotenv import load_dotenv
load_dotenv() # To load all the environment variables

class JobHuntCrew:
    def __init__(self, job_title, location, skills, company=None, job_link=None,full_name=None):
        self.full_name = full_name
        self.job_title = job_title
        self.location = location
        self.skills = skills
        self.company = company
        self.job_link = job_link

    def run(self):
        agents = JobAgents()
        tasks = JobTasks()

        job_finder = agents.job_finder_agent()
        job_analyzer = agents.job_analyzer_agent()
        resume_writer = agents.resume_generator_agent()

        find_job_task = tasks.find_jobs(job_finder, self.job_title, self.location, self.company)
        analyze_job_task = tasks.analyze_job(job_analyzer, self.job_title, self.company, self.job_link)
        generate_resume_task = tasks.generate_resume(resume_writer, self.job_title, self.skills, self.company,full_name)

        crew = Crew(
            agents=[job_finder, job_analyzer, resume_writer],
            tasks=[find_job_task, analyze_job_task, generate_resume_task],
            verbose=True,
        )

        result = crew.kickoff()
        return result

if __name__ == "__main__":
    print("## Welcome to Job Finder AI Crew")
    print("-------------------------------")
    full_name= input("What is your Full Name?\n")
    job_title = input("What job title are you searching for?\n")
    location = input("Which location are you targeting?\n")
    skills = input("List some of your top skills:\n")
    
    print("\nChoose search method:")
    print("1. Search specific company")
    print("2. Provide specific job URL")
    print("3. General job search")
    
    choice = input("Enter your choice (1/2/3): ").strip()
    
    company = None
    job_link = None
    
    if choice == "1":
        company = input("Enter the company name you want to target:\n").strip()
    elif choice == "2":
        job_link = input("Paste the specific job URL you'd like analyzed:\n").strip()
    
    job_crew = JobHuntCrew(
        job_title=job_title, 
        location=location, 
        skills=skills, 
        company=company if company else None,
        job_link=job_link if job_link else None
    )
    
    result = job_crew.run()

    print("\n\n########################")
    print("## Job Hunt Summary")
    print("########################\n")
    print(result)