import logging

from langchain.agents import create_agent

from ai_wedding_planner.agents.sub_agents import delegate_to_subagent1, delegate_to_subagent2
from ai_wedding_planner.models import get_gemini_model
from ai_wedding_planner.prompts import WEDDING_PLANNER_AGENT_PROMPT

# configuration for logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)


def create_wedding_planner_agent(requirements: str):
    """Create the main wedding planner agent."""

    logging.info("Initializing main wedding planner agent.")

    system_prompt = WEDDING_PLANNER_AGENT_PROMPT.format(
        requirements=requirements
    )

    return create_agent(
        model=get_gemini_model(),
        tools=[
            delegate_to_subagent1,
            delegate_to_subagent2,
        ],
        name="MainWeddingPlannerAgent",
        system_prompt=system_prompt,
    )