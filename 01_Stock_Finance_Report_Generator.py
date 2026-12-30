from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.reasoning import ReasoningTools
from agno.tools.yfinance import YFinanceTools
from dotenv import load_dotenv

load_dotenv()

agent = Agent(
    model=Gemini(id="gemini-3.5-flash-lite"),

    tools=[
        ReasoningTools(add_instructions=True),

        YFinanceTools(
            enable_stock_price=True,
            enable_analyst_recommendations=True,
            enable_company_info=True,
            enable_company_news=True,
        ),
    ],

    instructions=[
        "Use tables to display data",
        "Only output the report, no other text",
    ],

    markdown=True,
)

agent.print_response(
    "Write a report on NVIDIA",
    stream=True, show_full_reasoning=True, stream_intermediate_steps=True,
)
