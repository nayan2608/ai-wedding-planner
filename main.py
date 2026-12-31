
import logging
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from ai_wedding_planner.agents.main_agent import create_wedding_planner_agent
from ai_wedding_planner.prompts import USER_PROMPT_FOR_MAIN_AGENT


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)


def main() -> None:
    """Run the AI wedding planner application."""

    requirements = input(
        "Please enter your wedding requirements and preferences: "
    ).strip()

    if not requirements:
        logging.warning("Wedding requirements cannot be empty.")
        return

    try:
        agent = create_wedding_planner_agent(requirements)

        logging.info("Running wedding planner agent.")

        response = agent.invoke(
            {
                "messages": [
                    HumanMessage(content=USER_PROMPT_FOR_MAIN_AGENT)
                ]
            }
        )

        print("\n========== WEDDING PLAN ==========\n")
        print(response["messages"][-1].text)

    except Exception:
        logging.exception("Wedding planner execution failed.")
        print("Something went wrong while generating your wedding plan.")


if __name__ == "__main__":
    main()