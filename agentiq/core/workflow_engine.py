from agentiq.core.agent import Agent
from agentiq.utils.logger import log
from agentiq.core.tool_engine import ToolEngine, load_default_tools

class WorkflowEngine:
    def __init__(self, config, runtime):
        self.config = config
        self.runtime = runtime
        self.tool_engine = ToolEngine()
        load_default_tools(self.tool_engine)
        self.agents = {a.id: Agent(a, tool_engine=self.tool_engine, memory_manager=None) for a in config.agents}

    def execute(self, initial_input=None):
        log("🔁 Executing workflow steps")
        outputs = {}
        
        # The first step will use the initial_input
        first_step = True

        for step in self.config.flow:
            from_agent = self.agents[step.from_]
            to_agent = self.agents[step.to]

            input_data = None
            if first_step and initial_input:
                input_data = initial_input
                first_step = False
            else:
                input_data = outputs.get(from_agent.output, None)

            result = from_agent.execute(input_data)
            outputs[from_agent.output] = result
            self.runtime.record(from_agent.id, result)

            to_agent.execute(result)
        return outputs
