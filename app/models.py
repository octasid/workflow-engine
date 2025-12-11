from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional, Callable
from enum import Enum


class NodeType(str, Enum):
    FUNCTION = "function"
    CONDITION = "condition"
    LOOP = "loop"


class Node(BaseModel):
    id: str
    type: NodeType = NodeType.FUNCTION
    function: Optional[str] = None  # Tool name to call
    condition: Optional[str] = None  # Condition for branching


class Edge(BaseModel):
    from_node: str
    to_node: str
    condition: Optional[str] = None  # For conditional routing


class GraphDefinition(BaseModel):
    nodes: List[Node]
    edges: List[Edge]
    entry_point: str


class GraphCreate(BaseModel):
    name: str
    definition: GraphDefinition


class GraphRunRequest(BaseModel):
    graph_id: str
    initial_state: Dict[str, Any]


class ExecutionStep(BaseModel):
    node_id: str
    timestamp: str
    state_before: Dict[str, Any]
    state_after: Dict[str, Any]


class GraphRunResponse(BaseModel):
    run_id: str
    final_state: Dict[str, Any]
    execution_log: List[ExecutionStep]
    status: str