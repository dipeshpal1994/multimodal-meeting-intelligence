from __future__ import annotations

import re
from dataclasses import asdict, dataclass
from uuid import uuid4


@dataclass
class Meeting:
    meeting_id: str
    title: str
    summary: str
    decisions: list[str]
    action_items: list[str]
    transcript: str


class MeetingService:
    def __init__(self) -> None:
        self._meetings: dict[str, Meeting] = {}

    def analyze(self, title: str, transcript: str) -> dict[str, object]:
        sentences = [item.strip() for item in re.split(r"(?<=[.!?])\s+", transcript) if item.strip()]
        decisions = [item for item in sentences if "decid" in item.casefold()]
        action_items = [
            item
            for item in sentences
            if any(term in item.casefold() for term in ("action item", "i will", "will prepare", "follow up"))
        ]
        summary = " ".join(sentences[:3]) if sentences else "No transcript content."
        meeting = Meeting(str(uuid4()), title, summary, decisions, action_items, transcript)
        self._meetings[meeting.meeting_id] = meeting
        return asdict(meeting)

    def search(self, query: str) -> list[dict[str, object]]:
        terms = set(re.findall(r"[a-z0-9]+", query.casefold()))
        results = []
        for meeting in self._meetings.values():
            words = set(re.findall(r"[a-z0-9]+", meeting.transcript.casefold()))
            if terms & words:
                results.append({"meeting_id": meeting.meeting_id, "title": meeting.title, "summary": meeting.summary})
        return results
