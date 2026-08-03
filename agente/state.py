from typing import TypedDict


class AgentState(TypedDict):
    query: str
    documents: list
    context: str
    answer: str
    attempt : int
    top_k : int
    finished:bool