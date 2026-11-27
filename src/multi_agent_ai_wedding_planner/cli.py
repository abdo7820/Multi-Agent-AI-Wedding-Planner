import logging
from datetime import date

from langchain.agents import create_agent
from langchain.messages import HumanMessage

from multi_agent_ai_wedding_planner.agents import delegate_to_subagent1, delegate_to_subagent2
from multi_agent_ai_wedding_planner.models import model
from multi_agent_ai_wedding_planner.prompts import (
    USER_PROMPT_FOR_MAIN_AGENT,
    WEDDING_PLANNER_AGENT_PROMPT,
)


def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )

    logging.info("asking user for requirements for wedding planning...")
    user_requirements = input("please enter your requirements for wedding planning: ")

    system_prompt = WEDDING_PLANNER_AGENT_PROMPT.format(
        requirements=user_requirements, today=date.today().isoformat()
    )
    logging.info("initializing main agent planner")
    main_agent = create_agent(
        model=model,
        tools=[delegate_to_subagent1, delegate_to_subagent2],
        name="MainAgent",
        system_prompt=system_prompt,
    )

    logging.info("asking main agent to plan the wedding...")
    response = main_agent.invoke({"messages": [HumanMessage(content=USER_PROMPT_FOR_MAIN_AGENT)]})

    print("\n main agent response: \n")
    print(response["messages"][-1].content)


if __name__ == "__main__":
    main()
