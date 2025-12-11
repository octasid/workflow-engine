# Workflow Engine - AI Engineering Assignment

A minimal but functional workflow engine for orchestrating agent workflows, similar to a simplified version of LangGraph.

## 🎯 Overview

This project implements a graph-based workflow engine that allows you to:
- Define workflows as directed graphs with nodes and edges
- Execute nodes sequentially with shared state
- Support conditional branching based on state values
- Implement loops with exit conditions
- Register and call Python functions as tools
- Manage workflows through a REST API

## ✨ Features

- ✅ **Node-based execution**: Define workflows as graphs of connected nodes
- ✅ **State management**: Shared dictionary state flows through the workflow
- ✅ **Conditional routing**: Branch execution paths based on state conditions
- ✅ **Loop support**: Iterate nodes until conditions are met (with max iteration safety)
- ✅ **Tool registry**: Register and call Python functions as reusable tools
- ✅ **FastAPI endpoints**: RESTful API for creating and running graphs
- ✅ **Async execution**: Built with async/await for scalability
- ✅ **Execution logging**: Track state changes through each node
- ✅ **Type safety**: Pydantic models for validation and documentation

## 📁 Project Structure

```
workflow-engine/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application with API endpoints
│   ├── models.py            # Pydantic models for type safety
│   ├── engine.py            # Core workflow execution engine
│   ├── tools.py             # Tool registry and implementations
│   ├── storage.py           # In-memory storage for graphs and runs
│   └── workflows/
│       ├── __init__.py
│       └── code_review.py   # Example: Code review workflow
├── tests/
│   ├── test_engine.py       # Engine unit tests
│   └── test_api.py          # API integration tests
├── requirements.txt         # Python dependencies
├── README.md               # This file
├── .gitignore              # Git ignore patterns
└── run.py                  # Server startup script
```

## 🚀 Getting Started

### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd workflow-engine
   ```

2. **Create and activate virtual environment**
   ```bash
   # On macOS/Linux
   python -m venv venv
   source venv/bin/activate
   
   # On Windows
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

```bash
# Start the development server
uvicorn app.main:app --reload

# Server will be available at:
# - API: http://localhost:8000
# - Interactive docs: http://localhost:8000/docs
# - Alternative docs: http://localhost:8000/redoc
```

## 📚 API Documentation

### 1. Create a Graph

Create a new workflow graph definition.

**Endpoint:** `POST /graph/create`

**Request Body:**
```json
{
  "name": "Code Review Workflow",
  "definition": {
    "entry_point": "extract",
    "nodes": [
      {
        "id": "extract",
        "type": "function",
        "function": "extract_functions"
      },
      {
        "id": "check_quality",
        "type": "condition"
      }
    ],
    "edges": [
      {
        "from_node": "extract",
        "to_node": "check_quality"
      }
    ]
  }
}
```

**Response:**
```json
{
  "graph_id": "550e8400-e29b-41d4-a716-446655440000",
  "message": "Graph created successfully"
}
```

### 2. Run a Graph

Execute a workflow with initial state.

**Endpoint:** `POST /graph/run`

**Request Body:**
```json
{
  "graph_id": "550e8400-e29b-41d4-a716-446655440000",
  "initial_state": {
    "code": "def example():\n    if x > 10:\n        return True"
  }
}
```

**Response:**
```json
{
  "run_id": "660e8400-e29b-41d4-a716-446655440001",
  "final_state": {
    "code": "def example():\n    if x > 10:\n        return True",
    "quality_score": 85,
    "issues": [],
    "suggestions": ["Consider adding docstrings"]
  },
  "execution_log": [
    {
      "node_id": "extract",
      "timestamp": "2024-01-15T10:30:00",
      "state_before": {...},
      "state_after": {...}
    }
  ],
  "status": "completed"
}
```

### 3. Get Run State

Retrieve the current state of a workflow run.

**Endpoint:** `GET /graph/state/{run_id}`

**Response:**
```json
{
  "run_id": "660e8400-e29b-41d4-a716-446655440001",
  "graph_id": "550e8400-e29b-41d4-a716-446655440000",
  "state": {...},
  "execution_log": [...],
  "status": "completed",
  "updated_at": "2024-01-15T10:30:05"
}
```

### 4. Get Example Workflow

Retrieve a pre-built example workflow definition.

**Endpoint:** `GET /graph/example`

**Response:**
```json
{
  "name": "Code Review Workflow",
  "definition": {...},
  "description": "Reviews code quality with iterative improvements"
}
```

## 🔧 Example Usage

### Using cURL

```bash
# 1. Get the example workflow structure
curl http://localhost:8000/graph/example

# 2. Create a new graph
curl -X POST http://localhost:8000/graph/create \
  -H "Content-Type: application/json" \
  -d '{
    "name": "My Code Review",
    "definition": {
      "entry_point": "extract",
      "nodes": [...],
      "edges": [...]
    }
  }'

# 3. Run the workflow
curl -X POST http://localhost:8000/graph/run \
  -H "Content-Type: application/json" \
  -d '{
    "graph_id": "YOUR_GRAPH_ID",
    "initial_state": {
      "code": "def hello():\n    print(\"world\")"
    }
  }'

# 4. Check the run state
curl http://localhost:8000/graph/state/YOUR_RUN_ID
```

### Using Python

```python
import requests

BASE_URL = "http://localhost:8000"

# Create a graph
response = requests.post(f"{BASE_URL}/graph/create", json={
    "name": "Code Review",
    "definition": {
        "entry_point": "extract",
        "nodes": [...],
        "edges": [...]
    }
})
graph_id = response.json()["graph_id"]

# Run the graph
response = requests.post(f"{BASE_URL}/graph/run", json={
    "graph_id": graph_id,
    "initial_state": {
        "code": "def example():\n    return 42"
    }
})
run_data = response.json()
print(f"Quality Score: {run_data['final_state']['quality_score']}")
```

## 🔍 Example Workflow: Code Review

The included code review workflow demonstrates all core features:

### Workflow Steps

1. **Extract Functions** - Parse code to find function definitions
2. **Check Complexity** - Analyze code complexity metrics
3. **Detect Issues** - Find common code issues and anti-patterns
4. **Suggest Improvements** - Generate actionable suggestions
5. **Calculate Quality** - Compute overall quality score
6. **Check Quality** (Conditional) - Decision node:
   - If `quality_score < 70` and `iteration < 3`: Loop back to step 4
   - Otherwise: Exit workflow

### Key Features Demonstrated

- **Sequential execution**: Steps 1-5 run in order
- **State accumulation**: Each step adds data to shared state
- **Conditional branching**: Step 6 decides next action
- **Loop with exit condition**: Prevents infinite loops
- **Tool integration**: Each step calls a registered tool function

### Sample Code to Review

```python
# Initial state
{
  "code": """
def calculate_total(items):
    total = 0
    for item in items:
        if item['price'] > 0:
            total = total + item['price']
    return total
"""
}

# Final state (after workflow)
{
  "code": "...",
  "functions": ["calculate_total"],
  "function_count": 1,
  "complexity_score": 2,
  "is_complex": False,
  "issues": [],
  "issue_count": 0,
  "suggestions": ["Consider adding docstrings"],
  "quality_score": 90,
  "iteration": 1
}
```

## 🏗️ Architecture

### Core Components

#### 1. WorkflowEngine (`app/engine.py`)

The heart of the system. Responsibilities:
- Execute graphs by traversing nodes
- Manage state transitions between nodes
- Evaluate conditions for routing decisions
- Prevent infinite loops with max iteration limit
- Generate execution logs for debugging

**Key Methods:**
- `execute()` - Main execution loop
- `_execute_node()` - Run a single node
- `_get_next_node()` - Determine routing based on edges and conditions
- `_evaluate_condition()` - Safely evaluate condition expressions

#### 2. ToolRegistry (`app/tools.py`)

Manages available tools/functions that nodes can call.

**Features:**
- Register functions with string identifiers
- Retrieve and execute registered tools
- Pre-registered code review tools

**Example Tools:**
- `extract_functions` - Find function definitions in code
- `check_complexity` - Calculate complexity metrics
- `detect_issues` - Identify code problems
- `suggest_improvements` - Generate recommendations
- `calculate_quality` - Compute quality score

#### 3. Storage (`app/storage.py`)

In-memory storage for graphs and execution runs.

**Data Structures:**
- `graphs` - Dictionary of graph definitions by ID
- `runs` - Dictionary of execution runs by ID

**Note:** Currently uses in-memory storage. In production, replace with:
- PostgreSQL for persistent storage
- Redis for caching and real-time state
- S3 for execution logs

#### 4. Models (`app/models.py`)

Pydantic models for type safety and validation.

**Key Models:**
- `Node` - Defines a workflow step
- `Edge` - Connects nodes with optional conditions
- `GraphDefinition` - Complete graph structure
- `ExecutionStep` - Log entry for each node execution
- `GraphRunResponse` - API response with results

### Execution Flow

```
1. User creates graph via POST /graph/create
   └─> Stored in memory with unique graph_id

2. User runs graph via POST /graph/run
   ├─> Engine loads graph definition
   ├─> Initializes state with user input
   └─> Executes workflow:
       ├─> Start at entry_point node
       ├─> Execute node (call tool function)
       ├─> Update state with results
       ├─> Log execution step
       ├─> Evaluate conditions for routing
       ├─> Move to next node
       └─> Repeat until no next node or max iterations

3. User retrieves results via GET /graph/state/{run_id}
   └─> Returns final state and execution log
```

## 🧪 Testing

Run the test suite:

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app tests/

# Run specific test file
pytest tests/test_engine.py

# Run with verbose output
pytest -v
```

## 🔒 What This Engine Supports

- [x] Node-based workflow definition
- [x] Shared state management across nodes
- [x] Edge-based routing between nodes
- [x] Conditional branching on state values
- [x] Loop support with max iteration safety
- [x] Tool/function registry and execution
- [x] FastAPI REST API endpoints
- [x] Async execution for scalability
- [x] Execution logging for debugging
- [x] In-memory storage (easily replaceable)
- [x] Type-safe Pydantic models
- [x] Interactive API documentation

## 🚧 Future Improvements

With more time, I would add:

### High Priority
1. **Persistent Storage** - PostgreSQL/SQLite instead of in-memory
2. **Error Handling** - Retry logic, failure recovery, error states
3. **WebSocket Support** - Stream execution logs in real-time
4. **Authentication** - API keys or OAuth for security
5. **Testing** - Comprehensive unit and integration tests

### Medium Priority
6. **Background Tasks** - Celery/RQ for long-running workflows
7. **Parallel Execution** - Run independent nodes concurrently
8. **Graph Validation** - Detect cycles, unreachable nodes, invalid conditions
9. **Monitoring** - Prometheus metrics, structured logging
10. **Rate Limiting** - Prevent API abuse

### Nice to Have
11. **Dynamic Tool Loading** - Load tools from external modules/plugins
12. **Workflow Templates** - Pre-built workflows for common patterns
13. **State Snapshots** - Save/restore workflow state at any point
14. **Visual Graph Editor** - Web UI for building workflows
15. **Workflow Versioning** - Track and manage graph versions



