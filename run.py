import os
from bs4 import BeautifulSoup
import requests
import json
from dotenv import load_dotenv
import streamlit as st
from IPython.display import display, Markdown
import openai

headers = {
 "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
}
load_dotenv()
gemini_via_openai = openai.OpenAI(base_url="https://generativelanguage.googleapis.com/v1beta/openai/",api_key=os.getenv("GEMINI_API_KEY"))

class Website:

    def __init__(self,url):
        self.url = url
        response = requests.get(url,headers =headers)
        self.body = response.content
        soup = BeautifulSoup(self.body,'html.parser')
        self.title = soup.title.string if soup.title else "No title found"
        if soup.body:
            for irrelevant in soup.body(["script","style","img","input"]):
                irrelevant.decompose()
            self.text = soup.body.get_text(separator='\n',strip = True)
        else:
            self.text = ""
        links =[link.get('href') for link in soup.find_all('a')]
        self.links = [link for link in links if link]

    def get_content(self):
        return f"Website title: {self.title}\nWebsite content: {self.text}\n" 

#one-shot prompting    
link_system_prompt = "Given are a list of links from a webpage of a company. You have to decide which of the links are useful to prepare comprehensive interview preparation materials for this company. Focus on links to About page, Company page, Careers/Jobs page, Culture page, Values page, Leadership page, and any page that reveals company information, work environment, or hiring practices."
link_system_prompt+="\nRespond in json as shown in the given example: "
link_system_prompt+="""
{
"links" : [
        {"type": "About page","url": "https://full.url/goes/here/about"},
        {"type": "Careers page", "url": "https://another.full.url/careers"},
        {"type": "Company culture", "url": "https://company.com/culture"},
        {"type": "Leadership team", "url": "https://company.com/leadership"}
    ]
}
"""
def get_links_user_prompt(website):
    link_user_prompt = f"website: {website.url}.\nFor the given website these are the urls present. Please decide which of the following links are useful and necessary for creating comprehensive interview preparation materials for this company. Focus on pages that reveal company culture, values, leadership, work environment, hiring practices, and company information. Make sure to avoid Terms and Conditions, privacy policy, email links, and irrelevant pages.\nLinks:(some may be relative links)\n{"\n".join(website.links)}"

    return link_user_prompt

def get_links(url):
    website = Website(url)
    response = gemini_via_openai.chat.completions.create(
        model ="gemini-2.5-flash",
        messages=[
            {"role":"system","content":link_system_prompt},
            {"role":"user", "content":get_links_user_prompt(website)}
        ],
        response_format = {"type" : "json_object"}
    )
    result = response.choices[0].message.content
    return json.loads(result)

def get_all_content(url):
    result = f"Landing Page:\n"
    result+=Website(url).get_content()
    links = get_links(url)
    for link in links["links"]:
        result+= f"\n{link["type"]}\n"
        sub_website = Website(link["url"])
        result+=sub_website.get_content()
    return result

system_prompt = "You are an expert career coach and interview preparation specialist. You will be given the details of a company website. Your task is to analyze the contents of several relevant pages from a company website and create comprehensive interview preparation materials for job seekers. Respond in markdown format.\
\n\nCreate a structured guide that includes:\
\n1. **Company Overview**: Mission, values, industry position\
\n2. **Company Culture**: Work environment, values, employee experience\
\n3. **Leadership & Structure**: Key executives, organizational structure\
\n4. **Interview Preparation**: Company-specific questions, behavioral examples\
\n5. **Research Tips**: What to research before the interview\
\n6. **Questions to Ask**: Intelligent questions for the interviewer\
\n7. **Red Flags & Green Flags**: What to look for in company culture\
\n8. **Salary & Benefits**: Any available information about compensation\
\n\nMake this practical and actionable for job seekers preparing for interviews."

def get_brochure_user_prompt(company_name,url):
    user_prompt = f"Generate comprehensive interview preparation materials for the company: {company_name}\n"
    user_prompt+= "Here are the contents of its landing page and other relevant pages; use this information to build detailed interview preparation materials for job seekers in markdown format.\n"
    user_prompt+=get_all_content(url)
    user_prompt = user_prompt[:20000]
    return user_prompt

def create_interview_prep(company_name,url):
    response = gemini_via_openai.chat.completions.create(
        model = "gemini-2.5-flash",
        messages = [
            {"role":"system","content":system_prompt},
            {"role":"user","content":get_brochure_user_prompt(company_name,url)}
        ]
    )
    result = response.choices[0].message.content
    display(Markdown(result))

#create_brochure("Anthropic", "https://www.anthropic.com/")

def stream_interview_prep(company_name,url):
    stream = gemini_via_openai.chat.completions.create(
        model ="gemini-2.5-flash",
        messages = [
            {"role":"system","content":system_prompt},
            {"role":"user","content":get_brochure_user_prompt(company_name,url)}
        ],
        stream = True
    )
    response = ""
    placeholder = st.empty()

    for chunk in stream:
        response += chunk.choices[0].delta.content or ''
        response = response.replace("```","").replace("markdown","")
        placeholder.markdown(response)
    with open ("PrepFile.md","w",encoding='utf-8') as f:
        f.write(response)
        print("Markdown Interview Preparation content saved")


def main():
    st.title("Company Interview Prep Generator")

    company = st.text_input("Company Name")
    url = st.text_input("Company Website Link")

    if st.button("Generate Interview Prep"):
        stream_interview_prep(company,url)

if __name__ == "__main__" :
    main()