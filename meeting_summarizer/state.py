from typing import TypedDict


class MeetingState(TypedDict):
    transcription: str
    summary: str
    action_items: str
    decisions: str

