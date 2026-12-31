
import logging
from langchain.messages import HumanMessage
from langchain.tools import tool
from langchain.agents import create_agent
from ai_wedding_planner.tools import web_search
from ai_wedding_planner.models import get_gemini_model


# configuration for logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)


def create_subagent(name: str):
    """Create a specialized research subagent."""

    return create_agent(
        model=get_gemini_model(),
        tools=[web_search],
        name=name,
        system_prompt=(
            "You are a specialized wedding research assistant. "
            "Search the web and provide accurate, relevant findings. "
            "Include source URLs whenever possible."
        ),
    )

subagent1 = create_subagent("SubAgent1")
subagent2 = create_subagent("SubAgent2")

def _delegate(query: str, agent, agent_name: str) -> str:
    """Execute a research task using the selected subagent."""

    logging.info("Delegating task to %s: %s", agent_name, query)

    try:
        response = agent.invoke(
            {"messages": [HumanMessage(content=query)]}
        )

        return response["messages"][-1].text

    except Exception:
        logging.exception("%s execution failed.", agent_name)
        return f"{agent_name} could not complete the research task."


@tool
def delegate_to_subagent1(query: str) -> str:
    """Delegate wedding venue and accommodation research to SubAgent1."""

    return _delegate(query, subagent1, "SubAgent1")


@tool
def delegate_to_subagent2(query: str) -> str:
    """Delegate wedding services, vendors, and budget research to SubAgent2."""

    return _delegate(query, subagent2, "SubAgent2")