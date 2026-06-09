from typing import Dict, Any
from graph.state import Graphstate
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_core.documents import Document


web_search_tool = TavilySearchResults(k=3)

def web_search(state: Graphstate) -> Dict[str, Any]:
    print("-----Web Search-----")

    question = state["question"]
    documents = state.get("documents", [])

    docs = web_search_tool.invoke({"query": question})
    web_results = "\n".join([d["content"] for d in docs])
    web_results = Document(page_content=web_results)

    if documents is not None:
        documents.append(web_results)
    else:
        documents = [web_results]

    return {"documents": documents, "question": question}

