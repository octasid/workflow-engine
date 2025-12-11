from typing import Dict, Any, Optional
from datetime import datetime
import uuid


class Storage:
    def __init__(self):
        self.graphs: Dict[str, Dict[str, Any]] = {}
        self.runs: Dict[str, Dict[str, Any]] = {}

    def save_graph(self, name: str, definition: Dict[str, Any]) -> str:
        graph_id = str(uuid.uuid4())
        self.graphs[graph_id] = {
            "id": graph_id,
            "name": name,
            "definition": definition,
            "created_at": datetime.utcnow().isoformat()
        }
        return graph_id

    def get_graph(self, graph_id: str) -> Optional[Dict[str, Any]]:
        return self.graphs.get(graph_id)

    def save_run(self, run_id: str, graph_id: str, state: Dict[str, Any],
                 execution_log: list, status: str):
        self.runs[run_id] = {
            "run_id": run_id,
            "graph_id": graph_id,
            "state": state,
            "execution_log": execution_log,
            "status": status,
            "updated_at": datetime.utcnow().isoformat()
        }

    def get_run(self, run_id: str) -> Optional[Dict[str, Any]]:
        return self.runs.get(run_id)


storage = Storage()