import os
import configparser
import re
from langchain_openai import ChatOpenAI
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from services.jira_summary import summarize_issue_by_key

# Load API key to environment
config = configparser.ConfigParser()
config.read("config.conf")
os.environ["OPENAI_API_KEY"] = config["OPENAI"]["api_key"]

# Define the LLM chain
prompt = PromptTemplate.from_template(
    "Provide a response to the following query. If relevant, incorporate the JIRA issue summary: {context}"
)
llm = ChatOpenAI()
chain = LLMChain(llm=llm, prompt=prompt)

class ChatService:
    def __init__(self):
        self.jira_key_pattern = re.compile(r"\b[A-Za-z0-9]+-\d+\b")  # Assumes JIRA keys like ABC-123

    def get_response(self, question: str) -> str:
        # Check for JIRA issue keys in the question
        jira_issue_keys = self.jira_key_pattern.findall(question)
        
        if jira_issue_keys:
            context = question
            for key in jira_issue_keys:
                try:
                    jira_summary = summarize_issue_by_key(key)
                    context += f"\nJIRA {key} Summary: {jira_summary}"
                except Exception as e:
                    context += f"\n(Note: Unable to fetch JIRA issue {key} summary due to an error: {e})"
        else:
            context = question  # Only the original question if no JIRA keys are found

        # Generate response with incorporated context
        try:
            return chain.run(context=context)
        except Exception as e:
            raise RuntimeError(f"Unexpected error while generating response: {e}") from e