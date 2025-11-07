from agentiq.core.parser import load_yaml
from agentiq.core.workflow_engine import WorkflowEngine
from agentiq.core.runtime import Runtime
from agentiq.utils.logger import log

class Orchestrator:
    def __init__(self, yaml_path: str):
        self.config = load_yaml(yaml_path)
        self.runtime = Runtime()
        self.workflow_engine = WorkflowEngine(self.config, self.runtime)

    def run(self, initial_input=None):
        log(f"Starting Agentiq Orchestrator for workflow: {self.config.name}")
        result = self.workflow_engine.execute(initial_input)
        log("Workflow execution complete.")
        return result
