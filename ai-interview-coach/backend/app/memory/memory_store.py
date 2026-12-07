from typing import Dict, List


class MemoryStore:
    def __init__(self):
        self.sessions: Dict[str, List[dict]] = {}
        self.weak_areas: Dict[str, List[str]] = {}
        self.meta: Dict[str, dict] = {}

    def create_session(self, session_id: str, role: str, level: str):
        if session_id not in self.sessions:
            self.sessions[session_id] = []
            self.weak_areas[session_id] = []
            self.meta[session_id] = {"role": role, "level": level}

    def get_meta(self, session_id: str):
        return self.meta.get(session_id)

    def add_interaction(self, session_id: str, data: dict):
        self.sessions[session_id].append(data)

    def get_history(self, session_id: str):
        return self.sessions.get(session_id, [])

    # 🔥 NEW FUNCTIONS

    def add_weak_area(self, session_id: str, weak_area: str):
        if weak_area:
            self.weak_areas[session_id].append(weak_area)

    def get_weak_areas(self, session_id: str):
        return self.weak_areas.get(session_id, [])

    def session_exists(self, session_id: str) -> bool:
        return session_id in self.sessions