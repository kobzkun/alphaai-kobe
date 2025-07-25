# tools/jira_tools.py

from langchain.agents import Tool
from atlassian import Jira
import configparser

# Load config
config = configparser.ConfigParser()
config.read("config.conf")

jira = Jira(
    username=config["JIRA"]["username"],
    password=config["JIRA"]["api_token"],
    url=config["JIRA"]["url"],
    cloud=config.getboolean("JIRA", "cloud")  # ✅ Convert string to boolean
)

def get_issue_description(issue_key: str) -> str:
    issue = jira.issue(issue_key)
    return issue.get("fields", {}).get("description", "No description found.")

custom_tool = Tool.from_function(
    func=get_issue_description,
    name="Get Issue Description",
    description="Get Jira issue description by key"
)