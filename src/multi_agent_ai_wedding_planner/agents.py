from langchain.agents import create_agent
from langchain.tools import tool
from langchain.messages import HumanMessage
from multi_agent_ai_wedding_planner.models import model
from multi_agent_ai_wedding_planner.tools import search_web
from multi_agent_ai_wedding_planner.prompts import SUBAGENT1_PROMPT, SUBAGENT2_PROMPT
import logging

logging.info("initializing SubAgent1...")
subagent1 = create_agent(model=model, tools=[search_web], name="SubAgent1", system_prompt=SUBAGENT1_PROMPT)
logging.info("initializing SubAgent2...")
subagent2 = create_agent(model=model, tools=[search_web], name="SubAgent2", system_prompt=SUBAGENT2_PROMPT)

@tool
def delegate_to_subagent1(query: str) -> str:
    """Research venues, locations, catering and accommodation via SubAgent1"""
    logging.info(f"Delegating query to SubAgent1: {query}")
    response = subagent1.invoke({"messages":[HumanMessage(content=query)]})
    return response["messages"][-1].content


@tool
def delegate_to_subagent2(query: str) -> str:
    """Research vendors, budget and timeline via SubAgent2"""
    logging.info(f"Delegating query to SubAgent2: {query}")
    response = subagent2.invoke({"messages":[HumanMessage(content=query)]})
    return response["messages"][-1].content