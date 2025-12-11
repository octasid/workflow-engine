from typing import Dict, Any, List, Optional
from datetime import datetime
import uuid
from app.models import GraphDefinition, Node, Edge, ExecutionStep, NodeType
from app.tools import registry


class WorkflowEngine:
    def __init__(self):
        self.max_iterations = 10  # Prevent infinite loops

    async def execute(self, graph_def: GraphDefinition,
                      initial_state: Dict[str, Any]) -> tuple:
        """Execute a workflow graph"""
        run_id = str(uuid.uuid4())
        state = initial_state.copy()
        execution_log: List[ExecutionStep] = []

        # Build adjacency list for navigation
        edges_map = self._build_edges_map(graph_def.edges)
        nodes_map = {node.id: node for node in graph_def.nodes}

        # Start execution
        current_node_id = graph_def.entry_point
        iterations = 0

        while current_node_id and iterations < self.max_iterations:
            iterations += 1
            node = nodes_map.get(current_node_id)

            if not node:
                break

            # Execute node
            state_before = state.copy()
            state = await self._execute_node(node, state)

            # Log execution
            execution_log.append(ExecutionStep(
                node_id=current_node_id,
                timestamp=datetime.utcnow().isoformat(),
                state_before=state_before,
                state_after=state.copy()
            ))

            # Determine next node
            current_node_id = self._get_next_node(
                current_node_id, state, edges_map
            )

        status = "completed" if iterations < self.max_iterations else "max_iterations"
        return run_id, state, execution_log, status

    def _build_edges_map(self, edges: List[Edge]) -> Dict[str, List[Edge]]:
        """Build adjacency list from edges"""
        edges_map = {}
        for edge in edges:
            if edge.from_node not in edges_map:
                edges_map[edge.from_node] = []
            edges_map[edge.from_node].append(edge)
        return edges_map

    async def _execute_node(self, node: Node, state: Dict[str, Any]) -> Dict[str, Any]:
        """Execute a single node"""
        if node.type == NodeType.FUNCTION and node.function:
            # Get and execute the tool
            tool = registry.get(node.function)
            state = tool(state)

        elif node.type == NodeType.CONDITION:
            # Conditions are handled in routing, just pass through
            pass

        return state

    def _get_next_node(self, current_node_id: str, state: Dict[str, Any],
                       edges_map: Dict[str, List[Edge]]) -> Optional[str]:
        """Determine the next node based on edges and conditions"""
        edges = edges_map.get(current_node_id, [])

        for edge in edges:
            if edge.condition:
                # Evaluate condition
                if self._evaluate_condition(edge.condition, state):
                    return edge.to_node
            else:
                # No condition, just follow the edge
                return edge.to_node

        return None

    def _evaluate_condition(self, condition: str, state: Dict[str, Any]) -> bool:
        """Safely evaluate a condition string"""
        try:
            # Create a safe namespace with only state variables
            namespace = {"state": state}
            # Allow simple comparisons
            return eval(condition, {"__builtins__": {}}, namespace)
        except:
            return False


engine = WorkflowEngine()