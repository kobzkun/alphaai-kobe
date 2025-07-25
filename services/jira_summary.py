# services/jira_summary.py

import os
import configparser
from tools.jira_tools import get_issue_description
from langchain.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain.chains import LLMChain

# Load API key from config
config = configparser.ConfigParser()
config.read("config.conf")
os.environ["OPENAI_API_KEY"] = config["OPENAI"]["api_key"]

# Prompt and LLM
prompt = PromptTemplate.from_template(
    "Summarize this Jira issue and provide a complete list of acceptence criteria, next step list test casses including detailed test steps, finally generate javascript playwright browser test: {issue}"
)
llm = ChatOpenAI()
chain = LLMChain(llm=llm, prompt=prompt)

def summarize_issue_by_key(issue_key: str) -> str:
    issue_text = get_issue_description(issue_key)
    return chain.run(issue=issue_text)
