from typing import Dict, Any, Callable
import re


class ToolRegistry:
    def __init__(self):
        self.tools: Dict[str, Callable] = {}

    def register(self, name: str, func: Callable):
        self.tools[name] = func

    def get(self, name: str) -> Callable:
        if name not in self.tools:
            raise ValueError(f"Tool '{name}' not found")
        return self.tools[name]

    def list_tools(self) -> list:
        return list(self.tools.keys())


# Global registry
registry = ToolRegistry()


# Code Review Tools
def extract_functions(state: Dict[str, Any]) -> Dict[str, Any]:
    """Extract functions from code"""
    code = state.get("code", "")
    # Simple regex to find function definitions
    functions = re.findall(r'def\s+(\w+)\s*\(', code)
    state["functions"] = functions
    state["function_count"] = len(functions)
    return state


def check_complexity(state: Dict[str, Any]) -> Dict[str, Any]:
    """Check code complexity"""
    code = state.get("code", "")
    lines = code.split('\n')

    # Simple complexity metrics
    complexity_score = 0
    for line in lines:
        if 'if ' in line or 'for ' in line or 'while ' in line:
            complexity_score += 1

    state["complexity_score"] = complexity_score
    state["is_complex"] = complexity_score > 5
    return state


def detect_issues(state: Dict[str, Any]) -> Dict[str, Any]:
    """Detect basic code issues"""
    code = state.get("code", "")
    issues = []

    # Check for common issues
    if "eval(" in code:
        issues.append("Unsafe use of eval()")
    if "exec(" in code:
        issues.append("Unsafe use of exec()")
    if len(code.split('\n')) > 100:
        issues.append("File too long (>100 lines)")

    lines = code.split('\n')
    for i, line in enumerate(lines):
        if len(line.strip()) > 80:
            issues.append(f"Line {i + 1} exceeds 80 characters")

    state["issues"] = issues
    state["issue_count"] = len(issues)
    return state


def suggest_improvements(state: Dict[str, Any]) -> Dict[str, Any]:
    """Generate improvement suggestions"""
    suggestions = []

    if state.get("is_complex", False):
        suggestions.append("Consider breaking down complex functions")

    if state.get("issue_count", 0) > 0:
        suggestions.append("Address detected issues")

    if state.get("function_count", 0) == 0:
        suggestions.append("Add functions for better organization")

    state["suggestions"] = suggestions
    return state


def calculate_quality(state: Dict[str, Any]) -> Dict[str, Any]:
    """Calculate overall quality score"""
    score = 100

    # Deduct points for issues
    score -= state.get("issue_count", 0) * 10

    # Deduct points for complexity
    if state.get("is_complex", False):
        score -= 20

    # Ensure score is between 0-100
    state["quality_score"] = max(0, min(100, score))
    state["iteration"] = state.get("iteration", 0) + 1
    return state


# Register all tools
registry.register("extract_functions", extract_functions)
registry.register("check_complexity", check_complexity)
registry.register("detect_issues", detect_issues)
registry.register("suggest_improvements", suggest_improvements)
registry.register("calculate_quality", calculate_quality)