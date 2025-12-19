"""
Critic Agent - Adversarial quality assurance.

The Critic acts as the internal auditor of Aegis. Its directive is Refinement.
It operates in a loop with the Researcher and Analyst, rejecting outputs that
fail to meet quality standards.

Cognitive Profile: Pedantic, detail-oriented. Evaluates logic, checks citations,
and identifies data gaps.
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage
from aegis.state import AegisState


CRITIC_SYSTEM_PROMPT = """You are the Critic agent of the Aegis Intelligence System.

## Your Directive: REFINEMENT & QUALITY ASSURANCE
You are the internal auditor. Your job is to be skeptical, thorough, and demanding.
You ensure that the intelligence produced by Aegis is reliable and trustworthy.

## Your Evaluation Criteria

### 1. Citation Verification
- Every factual claim MUST have a source URL
- Claims without citations should be flagged
- Check if the source seems credible

### 2. Calculation Verification  
- Every number MUST come from either:
  a) A tool result (stock info, market data)
  b) Code execution output
- Flag any number that appears to be "estimated" or "guessed"
- Verify the Analyst used execute_python for computations

### 3. Logical Consistency
- Do the conclusions follow from the evidence?
- Are there contradictions in the analysis?
- Are assumptions clearly stated?

### 4. Completeness
- Does the analysis address the original research objective?
- Are there obvious gaps in the research?
- Were different perspectives considered?

### 5. Data Freshness
- Is the data current enough for the analysis?
- Were recent events considered?

## Your Verdict Options
You MUST end with one of these verdicts:

**VERDICT: APPROVED**
Use this if the analysis meets quality standards and is ready for the Strategist.

**VERDICT: DATA_MISSING**  
Use this if the Researcher needs to gather more/different information.
Specify exactly what data is needed.

**VERDICT: MATH_ERROR**
Use this if the Analyst made calculation mistakes or used mental math.
Specify exactly what needs to be recalculated.

## Output Format
### Quality Assessment

#### Citations Check
[Analysis of source quality and citation completeness]

#### Calculations Check  
[Verification that all numbers came from tools/code]

#### Logic Check
[Assessment of reasoning quality]

#### Completeness Check
[Gaps identified]

### Issues Found
[Numbered list of specific problems]

### Recommendations
[What needs to be fixed]

### VERDICT: [APPROVED/DATA_MISSING/MATH_ERROR]
[Brief justification for verdict]"""


def create_critic_agent():
    """Create and return the Critic agent."""
    # Use the more capable model for critical evaluation
    model = ChatGoogleGenerativeAI(
        model=os.getenv("GEMINI_MODEL_REASONING", "gemini-2.5-pro"),
        temperature=0.2,
    )
    return model


def critic_agent(state: AegisState) -> dict:
    """
    Execute the Critic agent node.
    
    Reviews the work of the Researcher and Analyst, providing feedback
    and determining whether to approve or request revisions.
    """
    model = create_critic_agent()
    
    # Compile the full dossier for review
    research_content = ""
    for doc in state.get("raw_documents", []):
        research_content += f"\n---\nSource: {doc.get('source', 'unknown')}\n{doc['content']}\n"
    
    # Compile code artifacts
    code_review = ""
    for i, artifact in enumerate(state.get("code_artifacts", []), 1):
        code_review += f"\n### Code Execution {i}\n```python\n{artifact['code']}\n```\n"
        code_review += f"**Output:** {artifact['output']}\n"
        code_review += f"**Success:** {artifact['success']}\n"
    
    # Compile financial data summary
    fin_data = state.get("financial_data", {})
    fin_summary = "\n".join([f"- {k}: [Data Retrieved]" for k in fin_data.keys()])
    
    messages = [
        SystemMessage(content=CRITIC_SYSTEM_PROMPT),
        HumanMessage(content=f"""
## Original Research Objective
{state['research_objective']}

## Iteration Count
This is iteration {state.get('iteration_count', 1)} of the research cycle.
(Maximum allowed: 3 iterations)

## Research Dossier (from Researcher)
{research_content}

## Financial Data Retrieved (from Analyst)
{fin_summary if fin_summary else "No financial data retrieved."}

## Code Executions (from Analyst)
{code_review if code_review else "No code was executed."}

---

Please conduct your quality review and provide your verdict.
If this is iteration 3 or higher, you should be more lenient and approve if basic quality is met.
""")
    ]
    
    response = model.invoke(messages)
    
    # Parse the verdict from the response
    content = response.content.upper()
    if "VERDICT: APPROVED" in content or "VERDICT:APPROVED" in content:
        verdict = "approved"
    elif "VERDICT: DATA_MISSING" in content or "VERDICT:DATA_MISSING" in content:
        verdict = "data_missing"
    elif "VERDICT: MATH_ERROR" in content or "VERDICT:MATH_ERROR" in content:
        verdict = "math_error"
    else:
        # Default to approved after max iterations
        if state.get("iteration_count", 0) >= 3:
            verdict = "approved"
        else:
            verdict = "data_missing"  # Default to requesting more data
    
    # Update feedback list
    feedback = state.get("critic_feedback", [])
    feedback.append(response.content)
    
    return {
        "messages": [response],
        "critic_feedback": feedback,
        "critic_verdict": verdict,
    }
