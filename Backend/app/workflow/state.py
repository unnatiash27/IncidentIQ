from typing import TypedDict, List, Any

class IncidentState(TypedDict):
    question: str
    documents: List[Any]
    answer: str
    is_supported: bool
    retry_count: int