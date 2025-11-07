from agentiq.utils.logger import log
from agentiq.core.llm.gemini import Gemini

class Agent:
    def __init__(self, config, tool_engine=None, memory_manager=None):
        self.id = config.id
        self.model = config.model
        self.role = config.role
        self.tools = config.tools or []
        self.memory = config.memory
        self.input = config.input
        self.output = config.output
        self.tool_engine = tool_engine
        self.memory_manager = memory_manager
        self.llm = None
        if self.model:
            self.llm = Gemini(self.model)

    def execute(self, input_data=None):
        log(f"🧠 Agent `{self.id}` running (model={self.model})")
        log(f"   Role: {self.role}")

        prompt = self.role
        if input_data is not None:
            log(f"   Received input: {input_data}")
            prompt += f"\n\nInput: {input_data}"

        result = None
        if self.tools and self.tool_engine:
            tool_name = self.tools[0].get('type') if isinstance(self.tools[0], dict) else self.tools[0]
            log(f"   Using tool: {tool_name}")
            try:
                # If the input is a string, and the tool is web_fetch, format it correctly
                if tool_name == 'web_fetch' and isinstance(input_data, str):
                    tool_input = {'url': input_data}
                else:
                    tool_input = input_data
                result = self.tool_engine.run(tool_name, tool_input or {})
            except Exception as e:
                result = f"Tool error: {e}"
        elif self.llm:
            result = self.llm.generate_content(prompt)
        else:
            result = f"Simulated output from {self.id}"

        if self.memory_manager and self.output:
            self.memory_manager.save(self.output, result)

        return result
