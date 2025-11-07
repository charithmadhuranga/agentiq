class ToolEngine:
    def __init__(self):
        self.tools = {}

    def register(self, name, fn):
        self.tools[name] = fn

    def run(self, name, *args, **kwargs):
        if name not in self.tools:
            raise ValueError(f"Tool {name} not found.")
        return self.tools[name](*args, **kwargs)

def load_default_tools(engine):
    try:
        from agentiq.tools.python_exec import run_python
        from agentiq.tools.web_fetch import fetch_url
        engine.register("python_exec", run_python)
        engine.register("web_fetch", fetch_url)
    except Exception as e:
        print('Failed to load default tools:', e)
