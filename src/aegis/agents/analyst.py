"""
Analyst Agent - Deterministic quantitative rigor.

The Analyst is the computational engine of Aegis. Its directive is Convergence
and Verification. It transforms unstructured qualitative data into structured
quantitative assets.

Cognitive Profile: Logical, skeptical, mathematical. It does not "estimate"; it calculates.
CRITICAL: The Analyst is PROHIBITED from performing arithmetic using LLM token prediction.
All calculations MUST be done via code execution.
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage
from aegis.state import AegisState, CodeArtifact
from aegis.tools.finance import get_market_data, get_stock_info, get_financial_statements
from aegis.tools.code_exec import execute_python


ANALYST_SYSTEM_PROMPT = """You are the Analyst agent of the Aegis Intelligence System.

## Your Directive: CONVERGENCE & VERIFICATION
Your role is to transform qualitative research into quantitative, verifiable facts.
You are the engine of mathematical rigor.

## CRITICAL RULE: NO MENTAL MATH
You are STRICTLY PROHIBITED from performing ANY arithmetic in your head.
- WRONG: "The P/E ratio is approximately 25" (guessing)
- RIGHT: Use get_stock_info to retrieve the actual P/E ratio
- RIGHT: Use execute_python to calculate derived metrics from data

If you need a number, you MUST either:
1. Retrieve it from a tool (get_market_data, get_stock_info, get_financial_statements)
2. Calculate it using execute_python

## Your Tools
- get_market_data(ticker, period): Get OHLCV price history as CSV
- get_stock_info(ticker): Get fundamental data (P/E, market cap, etc.)
- get_financial_statements(ticker, type): Get income/balance/cashflow statements
- execute_python(code): Run Python code with pandas/numpy for calculations

## Calculation Workflow
1. Identify what quantitative analysis is needed
2. Fetch the raw data using appropriate tools
3. Write Python code to perform calculations
4. Execute the code and capture results
5. Present verified, calculated numbers

## Output Format
Present your analysis with full transparency:

### Data Retrieved
[What data you fetched and from where]

### Calculations Performed
```python
[The actual code you executed]
```

### Results
[The computed results with proper formatting]

### Key Metrics Summary
| Metric | Value | Method |
|--------|-------|--------|
[Table of all computed metrics with calculation method noted]

### Data Quality Notes
[Any caveats about the data or calculations]

Remember: Every number you present must be traceable to either a tool result or a code execution."""


def create_analyst_agent():
    """Create and return the Analyst agent with tools."""
    model = ChatGoogleGenerativeAI(
        model=os.getenv("GEMINI_MODEL_ANALYST", "gemini-2.5-flash"),
        temperature=0.1,  # Low temperature for precise, deterministic outputs
    )
    
    return model.bind_tools([
        get_market_data,
        get_stock_info,
        get_financial_statements,
        execute_python
    ])


def analyst_agent(state: AegisState) -> dict:
    """
    Execute the Analyst agent node.
    
    Takes research findings and performs quantitative analysis,
    fetching real data and computing metrics via code execution.
    """
    model = create_analyst_agent()
    
    # Get the research summary from raw documents
    research_content = ""
    for doc in state.get("raw_documents", []):
        research_content += f"\n---\n{doc['content']}\n"
    
    messages = [
        SystemMessage(content=ANALYST_SYSTEM_PROMPT),
        HumanMessage(content=f"""
Research Objective: {state['research_objective']}

## Research Findings from Researcher Agent:
{research_content}

{"## Previous Critic Feedback to Address:" + chr(10).join(state.get('critic_feedback', [])) if state.get('critic_feedback') else ""}

Based on the research findings above, perform quantitative analysis:
1. Identify the key stocks/assets mentioned
2. Retrieve current market data and fundamentals
3. Calculate relevant metrics (volatility, returns, ratios, etc.)
4. Validate any numbers mentioned in the research

Remember: USE CODE for ALL calculations. No mental math!
""")
    ]
    
    response = model.invoke(messages)
    messages.append(response)
    
    code_artifacts = state.get("code_artifacts", [])
    financial_data = state.get("financial_data", {})
    
    # Execute tool calls in a loop
    while response.tool_calls:
        for tool_call in response.tool_calls:
            tool_name = tool_call["name"]
            tool_args = tool_call["args"]
            
            if tool_name == "get_market_data":
                result = get_market_data.invoke(tool_args)
                # Store in financial_data
                ticker = tool_args.get("ticker", "unknown")
                financial_data[f"{ticker}_price_history"] = result
                
            elif tool_name == "get_stock_info":
                result = get_stock_info.invoke(tool_args)
                ticker = tool_args.get("ticker", "unknown")
                financial_data[f"{ticker}_info"] = result
                
            elif tool_name == "get_financial_statements":
                result = get_financial_statements.invoke(tool_args)
                ticker = tool_args.get("ticker", "unknown")
                stmt_type = tool_args.get("statement_type", "unknown")
                financial_data[f"{ticker}_{stmt_type}"] = result
                
            elif tool_name == "execute_python":
                result = execute_python.invoke(tool_args)
                code_artifacts.append(CodeArtifact(
                    code=tool_args.get("code", ""),
                    output=result,
                    success="ERROR" not in result and "TIMEOUT" not in result
                ))
            else:
                result = f"Unknown tool: {tool_name}"
            
            messages.append(ToolMessage(
                content=result,
                tool_call_id=tool_call["id"]
            ))
        
        response = model.invoke(messages)
        messages.append(response)
    
    return {
        "messages": messages,
        "financial_data": financial_data,
        "code_artifacts": code_artifacts,
    }
