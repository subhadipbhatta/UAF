"""
Smart Pipeline Orchestrator
============================

Provides parallel and sequential orchestration of MCP tools with:
- Automatic dependency resolution
- Parallel execution of independent tools
- Result aggregation and error handling
- Smart caching of intermediate results
"""

import asyncio
import concurrent.futures
from typing import Dict, Any, List, Callable, Optional
from dataclasses import dataclass, field
from enum import Enum
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class TaskStatus(Enum):
    """Task execution status."""
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    SKIPPED = "skipped"


@dataclass
class PipelineTask:
    """Represents a task in the pipeline."""
    name: str
    func: Callable
    args: Dict[str, Any] = field(default_factory=dict)
    depends_on: List[str] = field(default_factory=list)
    status: TaskStatus = TaskStatus.PENDING
    result: Any = None
    error: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    
    @property
    def duration_ms(self) -> Optional[float]:
        if self.start_time and self.end_time:
            return (self.end_time - self.start_time).total_seconds() * 1000
        return None


class PipelineOrchestrator:
    """
    Orchestrates parallel execution of MCP tools.
    
    Usage:
        pipeline = PipelineOrchestrator()
        
        # Add tasks
        pipeline.add_task("parse_story", parse_user_story, {"user_story": "..."})
        pipeline.add_task("build_scenario", build_scenario, 
                         depends_on=["parse_story"])  # Will receive parse_story result
        
        # Execute
        results = pipeline.execute()
    """
    
    def __init__(self, max_workers: int = 4):
        self.tasks: Dict[str, PipelineTask] = {}
        self.max_workers = max_workers
        self.results_cache: Dict[str, Any] = {}
        self._execution_order: List[str] = []
    
    def add_task(
        self,
        name: str,
        func: Callable,
        args: Optional[Dict[str, Any]] = None,
        depends_on: Optional[List[str]] = None
    ) -> 'PipelineOrchestrator':
        """
        Add a task to the pipeline.
        
        Args:
            name: Unique task name
            func: Function to execute
            args: Arguments for the function
            depends_on: List of task names this depends on
            
        Returns:
            Self for method chaining
        """
        self.tasks[name] = PipelineTask(
            name=name,
            func=func,
            args=args or {},
            depends_on=depends_on or []
        )
        return self
    
    def _get_ready_tasks(self) -> List[str]:
        """Get tasks that are ready to execute (all dependencies completed)."""
        ready = []
        
        for name, task in self.tasks.items():
            if task.status != TaskStatus.PENDING:
                continue
            
            # Check if all dependencies are completed
            deps_completed = all(
                self.tasks[dep].status == TaskStatus.COMPLETED
                for dep in task.depends_on
                if dep in self.tasks
            )
            
            if deps_completed:
                ready.append(name)
        
        return ready
    
    def _resolve_args(self, task: PipelineTask) -> Dict[str, Any]:
        """Resolve task arguments, injecting dependency results if needed."""
        resolved = dict(task.args)
        
        # Inject results from dependencies
        for dep_name in task.depends_on:
            if dep_name in self.results_cache:
                # If the task expects dependency result, inject it
                resolved[f"_{dep_name}_result"] = self.results_cache[dep_name]
        
        return resolved
    
    def _execute_task(self, task_name: str) -> Any:
        """Execute a single task."""
        task = self.tasks[task_name]
        task.status = TaskStatus.RUNNING
        task.start_time = datetime.now()
        
        try:
            resolved_args = self._resolve_args(task)
            logger.info(f"Executing task: {task_name}")
            
            result = task.func(**resolved_args)
            
            task.status = TaskStatus.COMPLETED
            task.result = result
            self.results_cache[task_name] = result
            
            logger.info(f"Task {task_name} completed successfully")
            return result
            
        except Exception as e:
            task.status = TaskStatus.FAILED
            task.error = str(e)
            logger.error(f"Task {task_name} failed: {e}")
            raise
            
        finally:
            task.end_time = datetime.now()
    
    def execute(self, stop_on_error: bool = False) -> Dict[str, Any]:
        """
        Execute the pipeline.
        
        Args:
            stop_on_error: Stop execution if any task fails
            
        Returns:
            Dictionary with task results and execution summary
        """
        start_time = datetime.now()
        
        with concurrent.futures.ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            while True:
                ready_tasks = self._get_ready_tasks()
                
                if not ready_tasks:
                    # Check if we're done or stuck
                    pending = [t for t, task in self.tasks.items() 
                              if task.status == TaskStatus.PENDING]
                    if not pending:
                        break  # All done
                    
                    # If there are pending tasks but none ready, there's a dependency issue
                    failed_deps = [t for t, task in self.tasks.items() 
                                  if task.status == TaskStatus.FAILED]
                    if failed_deps:
                        # Skip tasks that depend on failed tasks
                        for task_name in pending:
                            task = self.tasks[task_name]
                            if any(dep in failed_deps for dep in task.depends_on):
                                task.status = TaskStatus.SKIPPED
                                task.error = f"Skipped due to failed dependency"
                        continue
                    
                    raise RuntimeError(f"Circular dependency detected: {pending}")
                
                # Execute ready tasks in parallel
                futures = {
                    executor.submit(self._execute_task, task_name): task_name
                    for task_name in ready_tasks
                }
                
                for future in concurrent.futures.as_completed(futures):
                    task_name = futures[future]
                    try:
                        future.result()
                    except Exception as e:
                        if stop_on_error:
                            raise
                        logger.warning(f"Task {task_name} failed, continuing: {e}")
        
        end_time = datetime.now()
        
        # Build summary
        summary = {
            "total_tasks": len(self.tasks),
            "completed": sum(1 for t in self.tasks.values() if t.status == TaskStatus.COMPLETED),
            "failed": sum(1 for t in self.tasks.values() if t.status == TaskStatus.FAILED),
            "skipped": sum(1 for t in self.tasks.values() if t.status == TaskStatus.SKIPPED),
            "total_duration_ms": (end_time - start_time).total_seconds() * 1000,
            "task_details": {
                name: {
                    "status": task.status.value,
                    "duration_ms": task.duration_ms,
                    "error": task.error
                }
                for name, task in self.tasks.items()
            }
        }
        
        return {
            "results": self.results_cache,
            "summary": summary
        }
    
    def reset(self):
        """Reset pipeline state for re-execution."""
        for task in self.tasks.values():
            task.status = TaskStatus.PENDING
            task.result = None
            task.error = None
            task.start_time = None
            task.end_time = None
        self.results_cache.clear()


# ═══════════════════════════════════════════════════════════════════════════
# PRE-BUILT PIPELINES
# ═══════════════════════════════════════════════════════════════════════════

def create_ui_test_pipeline(
    user_story: str,
    target_url: str,
    page_name: str
) -> PipelineOrchestrator:
    """
    Create a pipeline for UI test generation.
    
    Flow:
    1. Parse user story (parallel with browser start)
    2. Start browser & navigate
    3. Scan DOM elements
    4. Generate page JSON from DOM
    5. Run POM generator
    6. Generate feature file from story
    7. Generate step definitions
    """
    from mcp_server.tools_requirements import parse_user_story, generate_feature_file
    from mcp_server.tools_browser import start_browser_session, navigate_to_url, scan_dom_elements
    from mcp_server.tools_generator import generate_page_model_json, run_pom_generator, generate_step_definitions
    
    pipeline = PipelineOrchestrator(max_workers=4)
    
    # Independent tasks (can run in parallel)
    pipeline.add_task(
        "parse_story",
        parse_user_story,
        {"user_story": user_story}
    )
    
    pipeline.add_task(
        "start_browser",
        start_browser_session,
        {"headless": True}
    )
    
    # Sequential: navigate after browser starts
    pipeline.add_task(
        "navigate",
        navigate_to_url,
        {"url": target_url},
        depends_on=["start_browser"]
    )
    
    # Scan DOM after navigation
    pipeline.add_task(
        "scan_dom",
        scan_dom_elements,
        {"element_types": ["button", "input", "a", "select"]},
        depends_on=["navigate"]
    )
    
    # Generate page JSON from DOM scan
    def generate_json_from_scan(**kwargs):
        scan_result = kwargs.get("_scan_dom_result", {})
        elements = []
        
        for elem_type, elems in scan_result.get("elements", {}).items():
            for elem in elems:
                if elem.get("suggested_selectors"):
                    selector = elem["suggested_selectors"][0]
                    elem_name = elem.get("attributes", {}).get("id") or \
                               elem.get("attributes", {}).get("name") or \
                               f"{elem_type}_{len(elements)}"
                    elements.append({
                        "name": elem_name,
                        "locator_type": selector.get("type", "css"),
                        "locator_value": selector.get("value", "")
                    })
        
        return generate_page_model_json(
            page_name=page_name,
            elements=elements,
            base_url=target_url,
            save_to_file=True
        )
    
    pipeline.add_task(
        "generate_page_json",
        generate_json_from_scan,
        depends_on=["scan_dom"]
    )
    
    # Generate POM from JSON
    pipeline.add_task(
        "run_pom_generator",
        lambda **kwargs: run_pom_generator(all_pages=True),
        depends_on=["generate_page_json"]
    )
    
    # Generate feature file from story (can run after story is parsed)
    def generate_feature(**kwargs):
        story_result = kwargs.get("_parse_story_result", {})
        scenarios = story_result.get("suggested_scenarios", [])
        
        return generate_feature_file(
            feature_name=story_result.get("feature", "Generated Feature"),
            feature_description=f"As a {story_result.get('role', 'user')}",
            scenarios=scenarios,
            save_to_file=True
        )
    
    pipeline.add_task(
        "generate_feature",
        generate_feature,
        depends_on=["parse_story"]
    )
    
    # Generate step definitions (after feature is created)
    def generate_steps(**kwargs):
        feature_result = kwargs.get("_generate_feature_result", {})
        if feature_result.get("file_path"):
            return generate_step_definitions(
                feature_file=feature_result["file_path"],
                save_to_file=True
            )
        return {"skipped": "No feature file generated"}
    
    pipeline.add_task(
        "generate_step_defs",
        generate_steps,
        depends_on=["generate_feature"]
    )
    
    return pipeline


def create_api_test_pipeline(
    api_name: str,
    base_path: str,
    target_url: str
) -> PipelineOrchestrator:
    """
    Create a pipeline for API test generation.
    
    Flow:
    1. Start browser session
    2. Navigate and record network
    3. Stop recording, extract endpoints
    4. Generate API object from endpoints
    5. Generate test scenarios
    """
    from mcp_server.tools_browser import (
        start_browser_session, navigate_to_url,
        start_network_recording, stop_network_recording
    )
    from mcp_server.tools_generator import generate_api_object
    
    pipeline = PipelineOrchestrator(max_workers=2)
    
    pipeline.add_task(
        "start_browser",
        start_browser_session,
        {"headless": True}
    )
    
    pipeline.add_task(
        "start_recording",
        start_network_recording,
        {"filter_urls": ["/api/", "/v1/", "/v2/"]},
        depends_on=["start_browser"]
    )
    
    pipeline.add_task(
        "navigate",
        navigate_to_url,
        {"url": target_url},
        depends_on=["start_recording"]
    )
    
    # Add a small delay to capture more requests
    import time
    pipeline.add_task(
        "wait_for_requests",
        lambda **kwargs: time.sleep(3) or {"status": "waited"},
        depends_on=["navigate"]
    )
    
    pipeline.add_task(
        "stop_recording",
        stop_network_recording,
        depends_on=["wait_for_requests"]
    )
    
    # Generate API object from discovered endpoints
    def generate_api(**kwargs):
        recording_result = kwargs.get("_stop_recording_result", {})
        endpoints = recording_result.get("api_endpoints_discovered", [])
        
        endpoint_defs = []
        for ep in endpoints:
            endpoint_defs.append({
                "method": ep.get("method", "GET"),
                "path": ep.get("path", "/"),
                "name": None,  # Auto-generate
                "description": f"{ep.get('method')} {ep.get('path')}"
            })
        
        return generate_api_object(
            api_name=api_name,
            base_path=base_path,
            endpoints=endpoint_defs,
            save_to_file=True
        )
    
    pipeline.add_task(
        "generate_api_object",
        generate_api,
        depends_on=["stop_recording"]
    )
    
    return pipeline
