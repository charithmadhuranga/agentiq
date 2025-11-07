import yaml
from pydantic import BaseModel, Field, ValidationError
from typing import List, Dict, Optional

class AgentConfig(BaseModel):
    id: str
    model: str
    role: str
    tools: List[Dict] = Field(default_factory=list)
    memory: Optional[str] = None
    input: Optional[str] = None
    output: Optional[str] = None

class FlowStep(BaseModel):
    from_: str = Field(alias='from')
    to: str
    type: str

class WorkflowConfig(BaseModel):
    name: str
    description: str
    agents: List[AgentConfig]
    flow: List[FlowStep]

def load_yaml(path: str) -> WorkflowConfig:
    with open(path, "r") as file:
        data = yaml.safe_load(file)
    try:
        wf = WorkflowConfig(**data["workflow"])
        return wf
    except ValidationError as e:
        print("Invalid YAML config:", e)
        raise
