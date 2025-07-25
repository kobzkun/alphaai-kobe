import streamlit as st
import requests

# --- Config ---
JIRA_API_URL = "https://openhands.ruaven.com:8443/summarize"
CHAT_API_URL = "https://openhands.ruaven.com:8443/chat"
AUTH_TOKEN = "mysecrettoken123"
PASSWORD = "@@yourpassword99"

# Check for Teams embed
query_params = st.query_params
teams_embed = query_params.get("teams", [""])[0] == "133243254656567821208958"

# Initialize session state
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = teams_embed  # Bypass auth only if embedded in Teams with ?teams=1

# Function to get AI response
def get_ai_response(question):
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {AUTH_TOKEN}"
    }
    params = {'question': question}
    res = requests.post(CHAT_API_URL, headers=headers, params=params)
    res.raise_for_status()
    return res.json().get("answer", "No answer returned.")

# Password authentication
if not st.session_state.authenticated:
    password = st.text_input("Enter Password", type="password")
    if st.button("Login"):
        if password == PASSWORD:
            st.session_state.authenticated = True
            #st.experimental_set_query_params(auth="true")
        else:
            st.error("Incorrect password")

else:
    # Only show the rest after authentication
    st.sidebar.title("Navigation")
    option = st.sidebar.radio("Select a page:", ("Jira Summarise", "AI Chat"))

    if 'chat_history' not in st.session_state:
        st.session_state['chat_history'] = []

    if 'messages' not in st.session_state:
        st.session_state.messages = []

    if option == "Jira Summarise":
        st.set_page_config(page_title="Jira Issue Summarizer", layout="centered")
        st.title("Jira Issue Summarizer")

        issue = st.text_input("Enter Jira Issue ID (e.g., AR20-9)")
        if st.button("Summarize"):
            issue = issue.strip()
            if not issue:
                st.warning("Please enter a valid Jira Issue ID.")
                st.stop()

            payload = {"issue_key": issue}
            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {AUTH_TOKEN}"
            }

            try:
                res = requests.post(JIRA_API_URL, json=payload, headers=headers)
                res.raise_for_status()
                summary = res.json().get("summary", "No summary returned.")
                st.success("Summary generated successfully:")
                st.markdown(f"> {summary}")
            except requests.exceptions.HTTPError as e:
                st.error(f"HTTP error: {e}")
            except requests.exceptions.RequestException as e:
                st.error(f"Connection error: {e}")
            except Exception as e:
                st.error(f"Unexpected error: {e}")

    elif option == "AI Chat":
        st.set_page_config(page_title="AI Chat", layout="wide")
        st.title("AI Chat")

        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        if prompt := st.chat_input("Type your question here..."):
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)

            try:
                with st.chat_message("assistant"):
                    response = get_ai_response(prompt)
                    response_content = response if isinstance(response, str) else response.get("answer", "No answer returned.")
                    st.markdown(response_content)
                    st.session_state.messages.append({"role": "assistant", "content": response_content})
            except requests.exceptions.HTTPError as e:
                st.error(f"HTTP error: {e}")
            except requests.exceptions.RequestException as e:
                st.error(f"Connection error: {e}")
            except Exception as e:
                st.error(f"Unexpected error: {e}")
