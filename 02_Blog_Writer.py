import requests
import yfinance as yf
from agno.agent import Agent
from agno.models.google import Gemini
from agno.workflow import Workflow
from ddgs import DDGS
from dotenv import load_dotenv
from gnews import GNews

load_dotenv()

MODEL_ID = "gemini-3.5-flash-lite"


# Source 1: Google News
def search_google_news(query: str) -> str:
    """Get recent news headlines from Google News."""
    try:
        items = GNews(language="en", country="IN", max_results=3).get_news(query)
        return "\n".join(f"{i['title']} | {i['url']}" for i in items) or "No results"
    except Exception as error:
        return f"Google News failed: {error}"


# Source 2: Yahoo Finance news
def search_yahoo_news(query: str) -> str:
    """Get news from Yahoo Finance."""
    try:
        items = yf.Search(query, news_count=3).news
        return "\n".join(f"{i['title']} | {i['link']}" for i in items) or "No results"
    except Exception as error:
        return f"Yahoo failed: {error}"


# Source 3: Wikipedia
def search_wikipedia(query: str) -> str:
    """Get background information from Wikipedia."""
    try:
        data = requests.get(
            "https://en.wikipedia.org/w/api.php",
            params={
                "action": "query", "format": "json",
                "generator": "search", "gsrsearch": query, "gsrlimit": 2,
                "prop": "extracts|info", "inprop": "url",
                "exintro": 1, "explaintext": 1,
            },
            headers={"User-Agent": "StudentBlogDemo/1.0"}, timeout=30,
        ).json()
        pages = data.get("query", {}).get("pages", {}).values()
        return "\n".join(
            f"{p['title']}: {p.get('extract', '')[:500]} | {p['fullurl']}"
            for p in pages
        ) or "No results"
    except Exception as error:
        return f"Wikipedia failed: {error}"


# Source 4: DuckDuckGo web search
def search_web(query: str) -> str:
    """Search the web using DuckDuckGo."""
    try:
        items = DDGS().text(query, max_results=3)
        return "\n".join(
            f"{i['title']}: {i['body'][:200]} | {i['href']}" for i in items
        ) or "No results"
    except Exception as error:
        return f"Web search failed: {error}"


# Step 1: collects information
researcher = Agent(
    name="Researcher",
    model=Gemini(id=MODEL_ID),
    tools=[search_google_news, search_yahoo_news,
           search_wikipedia, search_web],
    instructions=[
        "Call all four search tools once, in the same step",
        "List 6 important facts, each with its source link",
        "Ignore results that are not related to the topic",
        "A headline alone is not proof of details, so do not add any",
    ],
)

# Step 2: writes using the facts from step 1
writer = Agent(
    name="Writer",
    model=Gemini(id=MODEL_ID),
    instructions=[
        "Write a 350 word blog using only the facts you receive",
        "Use a catchy opening, 3 subheadings and a short conclusion",
        "End with a Sources list using only the links you received",
    ],
)

# Step 3: checks the blog from step 2
editor = Agent(
    name="Editor",
    model=Gemini(id=MODEL_ID),
    instructions=[
        "Make the language simple and natural",
        "Add a title and keep the Sources list unchanged",
        "Return only the final blog",
    ],
)

workflow = Workflow(
    name="Blog Writing Workflow",
    steps=[researcher, writer, editor],
)

topic = input("Enter your blog topic: ").strip() or "How is AI helping farmers?"
print("Your blog is being written, please wait...")

workflow.print_response(topic, stream=True, markdown=True)