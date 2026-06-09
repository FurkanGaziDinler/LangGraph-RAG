from typing import Dict, Any

from graph.chains.retrieval_grader import retrival_grader
from graph.state import Graphstate

def grade_documents(state: Graphstate) -> Dict[str, Any]:
    """
    Determines whether the retrieved document are relevant to the question.
    If any document is not relevant, we will set a flag to run websearch.

    Args:
        state (dict): The current state of the graph.

    Returns:
        state (dict): Filtered out irrelevant documents and updated web_search state.
    """

    print("-----Check Document Relevant to Question-----")

    question = state["question"]
    documents = state["documents"]

    filtered_docs = []
    websearch = False
    for d in documents:
        score = retrival_grader.invoke(
            {"question": question, "document": d.page_content}
        )

        grade = score.binary_score

        if grade.lower() == "yes":
            print("-----Grade: Document Relevant-----")
            filtered_docs.append(d)
        else:
            print("-----Grade: Document Not Relevant-----")
            websearch = True
            continue
    return {"question": question, "documents": filtered_docs, "websearch": websearch}