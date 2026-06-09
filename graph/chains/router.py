from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from typing import Literal


class RouteQuery(BaseModel):
    """
    Route a user query to the most relevant datasource.
    """

    datasource: Literal["vectorstore", "websearch"] = Field(
        ... ,
        description="Given a user question choose the route it to web search or a vectorstore"
    )

llm = ChatOpenAI(temperature=0)
structured_llm_router = llm.with_structured_output(RouteQuery)

system_prompt = """
            You are an expert at routing a user question to a vectorstore or web search.\n
            The vectorstore contains documents related to agents, prompt engineering adversarial attacks.\n
            Use the vectorstore for questions on these topics. For all else, user web-search.
                """

route_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt),
        ("human", "{question}"),
    ]
)

question_router = route_prompt | structured_llm_router