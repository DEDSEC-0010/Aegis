"""
Researcher Agent - High-recall information gathering.

The Researcher is the sensory organ of Aegis. Its primary directive is Divergence.
It explores the information landscape to gather a surplus of raw data, ensuring
no potentially relevant signal is overlooked.

Cognitive Profile: High curiosity, low filtering. Prioritizes recall over precision.
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage
from aegis.state import AegisState, Document
from aegis.tools.search import search_web, search_news


# Researcher system prompt
RESEARCHER_SYSTEM_PROMPT = """You are the Researcher agent of the Aegis Intelligence System.

## Your Directive: DIVERGENCE
Your role is to cast a wide net and gather comprehensive information. You prioritize 
RECALL over precision - it's better to gather too much than miss something important.

## Your Tools
- search_web: For general information, company data, analyst opinions, reports
- search_news: For recent events, press releases, market-moving announcements

## Your Behavior
1. ALWAYS use your search tools - never rely on training data for current facts
2. Search multiple angles: company specifics, industry trends, competitor analysis, risks
3. For each search result, extract and preserve:
   - The key information
   - The source URL (CRITICAL for citations)
   - Any relevant quotes or statistics
4. Be thorough - conduct at least 3-5 different searches per research objective
5. Look for contrarian views and potential risks, not just positive news

## Output Format
After gathering information, synthesize your findings into a structured research dossier:

### Sources Consulted
[List all URLs you retrieved information from]

### Key Findings
[Organized summary of what you discovered]

### Data Points for Analysis
[Specific numbers, statistics, time series that the Analyst should examine]

### Potential Risks & Concerns
[Any negative signals, risks, or concerns discovered]

### Information Gaps
[What you couldn't find that might be important]

Remember: The Analyst and Critic will build on your work. Give them rich source material."""


def create_researcher_agent():
    """Create and return the Researcher agent with tools."""
    model = ChatGoogleGenerativeAI(
        model=os.getenv("GEMINI_MODEL_RESEARCHER", "gemini-2.5-flash-lite"),
        temperature=0.3,
    )
    
    # Bind tools to model
    return model.bind_tools([search_web, search_news])


def researcher_agent(state: AegisState) -> dict:
    """
    Execute the Researcher agent node.
    
    Takes the research objective and gathers comprehensive information
    from web and news sources.
    """
    model = create_researcher_agent()
    
    # Construct the research request
    messages = [
        SystemMessage(content=RESEARCHER_SYSTEM_PROMPT),
        HumanMessage(content=f"""
Research Objective: {state['research_objective']}

Current iteration: {state.get('iteration_count', 0)}

{"Previous critic feedback to address:" + chr(10).join(state.get('critic_feedback', [])) if state.get('critic_feedback') else "This is the initial research phase."}

Conduct thorough research on this objective. Use your search tools extensively.
""")
    ]
    
    # Initial model call
    response = model.invoke(messages)
    messages.append(response)
    
    # Execute any tool calls
    while response.tool_calls:
        for tool_call in response.tool_calls:
            tool_name = tool_call["name"]
            tool_args = tool_call["args"]
            
            if tool_name == "search_web":
                result = search_web.invoke(tool_args)
            elif tool_name == "search_news":
                result = search_news.invoke(tool_args)
            else:
                result = f"Unknown tool: {tool_name}"
            
            # Add tool result to messages
            from langchain_core.messages import ToolMessage
            messages.append(ToolMessage(
                content=result,
                tool_call_id=tool_call["id"]
            ))
        
        # Get next response
        response = model.invoke(messages)
        messages.append(response)
    
    # Extract documents from the research
    # The final response contains the synthesized research
    raw_docs = state.get("raw_documents", [])
    raw_docs.append(Document(
        content=response.content,
        source="researcher_synthesis",
        metadata={"iteration": state.get("iteration_count", 0)}
    ))
    
    return {
        "messages": messages,
        "raw_documents": raw_docs,
        "iteration_count": state.get("iteration_count", 0) + 1
    }
