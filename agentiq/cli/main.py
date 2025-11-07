import argparse
from agentiq.core.orchestrator import Orchestrator

def main():
    parser = argparse.ArgumentParser(description="Agentiq CLI - Run agentic AI workflows.")
    parser.add_argument("command", choices=["run"], help="Command to execute (e.g., run).")
    parser.add_argument("workflow", help="Path to YAML workflow file.")
    parser.add_argument("-i", "--input", help="Initial input to the workflow.")
    args = parser.parse_args()

    if args.command == "run":
        orchestrator = Orchestrator(args.workflow)
        orchestrator.run(initial_input=args.input)

if __name__ == "__main__":
    main()
