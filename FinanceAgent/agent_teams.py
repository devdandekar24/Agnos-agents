from agno.agent import Agent
# from phi.model.openai import OpenAIChat
from agno.models.groq import Groq
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.yfinance import YFinanceTools
from dotenv import load_dotenv
from agno.team import Team

load_dotenv()

web_agent = Agent(
    name="Web Agent",
    # model=Groq(id="llama-3.3-70b-versatile"),
    model=Groq(id="qwen/qwen3-32b"),
    tools=[DuckDuckGoTools()],
    instructions=["Always include sources"],
    # show_tool_calls=True,
    # markdown=True
)

finance_agent = Agent(
    name="Finance Agent",
    role="Get financial data",
    # model=Groq(id="llama-3.3-70b-versatile"),
    model=Groq(id="qwen/qwen3-32b"),
    tools=[YFinanceTools()],
    instructions=["Use tables to display data"],
    # show_tool_calls=True,
    # markdown=True,
)

# agent_team = Agent(
#     # model=Groq(id="llama-3.3-70b-versatile"),
#     model=Groq(id="qwen/qwen3-32b"),
#     team=[web_agent, finance_agent],
#     instructions=["Always include sources", "Use tables to display data"],
#     # show_tool_calls=True,
#     # markdown=True,
# )

agent_team = Team(
    model=Groq(id="qwen/qwen3-32b"),
    members=[web_agent, finance_agent],
    instructions=["Always include sources", "Use tables to display data"],
)


agent_team.print_response("Summarize analyst recommendations and share the latest news for NVDA", stream=True,
show_full_response=True)