import json
import os
import requests
from langchain.tools import tool


class SearchTools():

    # tool decorator tells CrewAI that it can use this tool.
    # The description tells CrewAI what this tool can do
    @tool("Search the internet")
    def search_internet(query):
        """Useful to search the internet about a given topic and return relevant results"""
        top_result_to_return = 4
        url = "https://google.serper.dev/search"
        payload = json.dumps({"q": query})
        headers = {
            'X-API-KEY': os.environ['SERPER_API_KEY'],
            'content-type': 'application/json'
        }
        response = requests.request("POST", url, headers=headers, data=payload)
        
        if 'organic' not in response.json():
            return "Sorry, I couldn't find anything about that, there could be an error with your serper api key."
        else:
            results = response.json()['organic']
            string = []
            for result in results[:top_result_to_return]:
                try:
                    string.append('\n'.join([
                        f"Title: {result['title']}", 
                        f"Link: {result['link']}",
                        f"Snippet: {result['snippet']}", 
                        "\n-----------------"
                    ]))
                except KeyError:
                    continue

            return '\n'.join(string)

    @tool("Search company specific jobs")
    def search_company_jobs(query):
        """Useful to search for jobs within a specific company. 
        Query should include job title and company name."""
        top_result_to_return = 4
        url = "https://google.serper.dev/search"
        
        # Enhanced query for company-specific job search
        enhanced_query = f"{query} site:linkedin.com/jobs OR site:indeed.com OR site:glassdoor.com OR careers"
        
        payload = json.dumps({"q": enhanced_query})
        headers = {
            'X-API-KEY': os.environ['SERPER_API_KEY'],
            'content-type': 'application/json'
        }
        response = requests.request("POST", url, headers=headers, data=payload)
        
        if 'organic' not in response.json():
            return "Sorry, I couldn't find any company-specific job listings. Please check your serper api key."
        else:
            results = response.json()['organic']
            string = []
            for result in results[:top_result_to_return]:
                try:
                    string.append('\n'.join([
                        f"Title: {result['title']}", 
                        f"Link: {result['link']}",
                        f"Snippet: {result['snippet']}", 
                        "\n-----------------"
                    ]))
                except KeyError:
                    continue

            return '\n'.join(string)

    @tool("Search company careers page")
    def search_company_careers(company_name):
        """Useful to find the careers page of a specific company"""
        top_result_to_return = 3
        url = "https://google.serper.dev/search"
        
        # Search for company careers page
        query = f"{company_name} careers jobs site:{company_name.lower().replace(' ', '')}.com OR {company_name} careers page"
        
        payload = json.dumps({"q": query})
        headers = {
            'X-API-KEY': os.environ['SERPER_API_KEY'],
            'content-type': 'application/json'
        }
        response = requests.request("POST", url, headers=headers, data=payload)
        
        if 'organic' not in response.json():
            return f"Sorry, I couldn't find the careers page for {company_name}."
        else:
            results = response.json()['organic']
            string = []
            for result in results[:top_result_to_return]:
                try:
                    string.append('\n'.join([
                        f"Title: {result['title']}", 
                        f"Link: {result['link']}",
                        f"Snippet: {result['snippet']}", 
                        "\n-----------------"
                    ]))
                except KeyError:
                    continue

            return '\n'.join(string)