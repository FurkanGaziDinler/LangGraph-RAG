from graph.chains.generation import generation_chain
from graph.state import Graphstate
from typing import Any, Dict


def generate(state: Graphstate) -> Dict[str,Any]:
    print("-----Generate-----")
    question = state["question"]
    documents = state["documents"]





    generation = generation_chain.invoke(
        {"context": documents, "question": question}
    )

    return {"question": question, "documents": documents, "generation": generation}
