from graph.state import Graphstate
from ingestion import retriever
from typing import Dict, Any

def retrieve(state: Graphstate) -> Dict[str, Any]:
    print("-----Retrieving-----")

    question = state["question"]
    documents = retriever.invoke(question)

    return {"question": question, "documents": documents}