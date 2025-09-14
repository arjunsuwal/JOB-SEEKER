from crewai import Task
from textwrap import dedent

class JobTasks:
    def find_jobs(self, agent, job_title, location, company=None):
        if company:
            description = dedent(f"""
                **Task**: Find Relevant Jobs at Specific Company
                **Description**: Search for job openings that match the desired role: "{job_title}" in location: "{location}" specifically at company: "{company}". 
                Use company-specific search to find at least 2 recent job openings. Provide job titles, company details, and links.

                **Parameters**:
                - Job Title: {job_title}
                - Location: {location}
                - Target Company: {company}
            """)
        else:
            description = dedent(f"""
                **Task**: Find Relevant Jobs
                **Description**: Search the web and identify at least 2 recent job openings that match the user's desired role: "{job_title}" in location: "{location}". 
                Provide job titles, companies, and links.

                **Parameters**:
                - Job Title: {job_title}
                - Location: {location}
            """)
        
        return Task(
            description=description,
            agent=agent,
        )

    def analyze_job(self, agent,job_title,company=None, job_link=None):
        if company and not job_link:
            description = dedent(f"""
                **Task**: Analyze Job at Company
                **Description**: Search and analyze job descriptions for "{job_title}" at "{company}". 
                Summarize the key requirements, responsibilities, and preferred qualifications.

                **Parameters**:
                - Job Title: {job_title}
                - Company: {company}
            """)
        elif job_link:
            description = dedent(f"""
                **Task**: Analyze Job Description
                **Description**: Analyze the job description from the provided link: {job_link}.
                Summarize the key requirements, responsibilities, and preferred qualifications.

                **Parameters**:
                - Job Link: {job_link}
            """)
        else:
            description = dedent(f"""
                **Task**: Analyze Job Description
                **Description**: Search and analyze general job descriptions for "{job_title}".
                Summarize typical requirements, responsibilities, and preferred qualifications.

                **Parameters**:
                - Job Title: {job_title}
            """)
            
        return Task(
            description=description,
            agent=agent,
        )

    def generate_resume(self, agent, job_title, skills, company=None, full_name=None):
        if company:
            description = dedent(f"""
                **Task**: Generate Complete Company-Tailored Resume
                **Description**: Create a COMPLETE, professional resume in proper format for the job title "{job_title}" at "{company}". 
                
                The resume MUST include ALL of the following sections with actual content:
                1. Contact Information (Name:{full_name}, Phone, Email, Location, LinkedIn)
                2. Professional Summary (3-4 lines highlighting experience and alignment with {company})
                3. Technical Skills (including: {skills} and other relevant technologies)
                4. Professional Experience (2-3 realistic job experiences with bullet points)
                5. Education (degree information)
                6. Additional sections if relevant (Projects, Certifications)

                Make it tailored for {company} and the {job_title} role. Use realistic but sample information.
                
                **IMPORTANT**: Provide the COMPLETE resume content, not just a description of what you will do.

                **Parameters**:
                - name: {full_name}
                - Job Title: {job_title}
                - Skills: {skills}
                - Target Company: {company}
            """)
        else:
            description = dedent(f"""
                **Task**: Generate Complete Sample Resume
                **Description**: Create a COMPLETE, professional resume in proper format for the job title "{job_title}".
                
                The resume MUST include ALL of the following sections with actual content:
                1. Contact Information (Name, Phone, Email, Location, LinkedIn)
                2. Professional Summary (3-4 lines highlighting relevant experience)
                3. Technical Skills (including: {skills} and other relevant technologies)
                4. Professional Experience (2-3 realistic job experiences with bullet points)
                5. Education (degree information)
                6. Additional sections if relevant (Projects, Certifications)

                Use realistic but sample information.
                
                **IMPORTANT**: Provide the COMPLETE resume content, not just a description of what you will do.

                **Parameters**:
                - name: {full_name}
                - Job Title: {job_title}
                - Skills: {skills}
            """)
            
        return Task(
            description=description,
            agent=agent,
        )