
from langgraph.graph import StateGraph, START, END

from workflow.state import CodeReviewState
from agents.reviewer import review_code
from agents.bug_finder import find_bugs
from agents.doc_writer import generate_documentation


# Node 1: Code Reviewer
def reviewer_node(state: CodeReviewState):
    result = review_code(
        state["language"],
        state["code"]
    )
    return {"review_result": result}


# Node 2: Bug Finder
def bug_finder_node(state: CodeReviewState):
    result = find_bugs(
        state["language"],
        state["code"]
    )
    return {"bug_result": result}


# Node 3: Documentation Writer
def documentation_node(state: CodeReviewState):
    result = generate_documentation(
        state["language"],
        state["code"]
    )
    return {"documentation_result": result}


# Create the workflow
builder = StateGraph(CodeReviewState)

# Register the three agents as workflow nodes
builder.add_node("reviewer", reviewer_node)
builder.add_node("bug_finder", bug_finder_node)
builder.add_node("documentation", documentation_node)

# Define the execution order
builder.add_edge(START, "reviewer")
builder.add_edge("reviewer", "bug_finder")
builder.add_edge("bug_finder", "documentation")
builder.add_edge("documentation", END)

# Compile the workflow
code_review_graph = builder.compile()
