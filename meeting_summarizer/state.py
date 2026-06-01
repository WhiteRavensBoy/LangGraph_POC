from typing import TypedDict


class MeetingState(TypedDict):
    transcript: str
    summary: str
    action_items: str
    decisions: str

