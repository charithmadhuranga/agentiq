def run_python(payload):
    """payload can be a string of code or a dict with 'code' key."""
    code = payload if isinstance(payload, str) else payload.get('code', '')
    try:
        exec_globals = {}
        exec(code, exec_globals)
        return exec_globals
    except Exception as e:
        return f"Python execution error: {e}"
