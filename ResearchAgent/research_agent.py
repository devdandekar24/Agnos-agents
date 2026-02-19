# Import the required libraries
import streamlit as st
from agno.agent import Agent
from agno.run.agent import RunOutput
from agno.models.groq import Groq
from agno.team import Team
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.hackernews import HackerNewsTools
from agno.tools.newspaper4k import Newspaper4kTools
import os

# Set up the Streamlit app
st.title("Multi-Agent AI Researcher")
st.caption("This app allows you to research top stories and users on HackerNews and write blogs, reports and social posts.")

# Get OpenAI API key from user
groq_api_key = st.text_input("Groq API Key", type="password")
os.environ["GROQ_API_KEY"] = groq_api_key

if groq_api_key:
    hn_researcher = Agent(
        name="HackerNews Researcher",
        model=Groq(id="openai/gpt-oss-20b"),
        role="Gets top 5 relevent stories from hackernews and url ONLY ONCE",
        tools=[HackerNewsTools()],
        # max_tokens=800,
    )

    web_searcher = Agent(
        name="Web Searcher",
        model=Groq(id="openai/gpt-oss-20b"),
        role="Searches the web for information on a topic ONLY ONCE",
        tools=[DuckDuckGoTools()],
        add_datetime_to_context=True,
        # max_tokens=800,

    )

    article_reader = Agent(
        name="Article Reader",
        model=Groq(id="openai/gpt-oss-20b"),
        role="Reads articles from URLs.",
        tools=[Newspaper4kTools()],
        # max_tokens=800,
    )

    hackernews_team = Team(
        name="HackerNews Team",
        model=Groq(id="llama-3.1-8b-instant"),
        members=[hn_researcher, web_searcher, article_reader],
        instructions=[
            "You may ONLY use available tools.",
            "Never invent tool names.",
            "If request involves news, use search_news first.",
            "Use HackerNews for tech topics.",
            "Use only top 3 items.",
            "Do not repeat searches.",
            "Produce final report."
        ],

        markdown=True,
        debug_mode=True,
        show_members_responses=True,
        max_iterations=2,
    )


    # Input field for the report query
    # query = st.text_input("Enter your report query")
    
    # keep result between reruns
    if "result" not in st.session_state:
        st.session_state.result = None
        
    # Input field for the report query
    query = st.text_input("Enter your report query")

    if query:
        # Get the response from the assistant
        response: RunOutput = hackernews_team.run(query, stream=False)
        st.write(response.content)

    # Input
    # query = st.text_input("Enter your report query")

    # # Button
    # run_button = st.button("Run Research")

    # # Run only on click
    # if run_button:
    #     if query:
    #         with st.spinner("Researching..."):
    #             response: RunOutput = hackernews_team.run(query, stream=False)
    #             st.session_state.result = response.content
    #     else:
    #         st.warning("Enter a query")

    # # Show final output only
    # if st.session_state.result:
    #     st.subheader("Final Result")
    #     st.write(st.session_state.result)
