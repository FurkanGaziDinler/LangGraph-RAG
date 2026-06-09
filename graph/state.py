from typing import List, TypedDict



class Graphstate(TypedDict, total=False):
    """
    Represents state of the graph
    Attributes:
        question: question
        generation: LLM generation
        websearch: whether to add search or not
        documents: list of documents
    """
    question: str
    generation: str
    websearch: bool
    documents: List[str]
