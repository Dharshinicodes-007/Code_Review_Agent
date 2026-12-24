
from typing import TypedDict


class CodeReviewState(TypedDict, total=False):
    language: str
    code: str

    review_result: str
    bug_result: str
    documentation_result: str
