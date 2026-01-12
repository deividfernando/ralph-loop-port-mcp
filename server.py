from fastmcp import FastMCP
import os
import json
import sys
from datetime import datetime, timezone

# Initialize FastMCP server
mcp = FastMCP("ralph-loop")

# Define state file path (current working directory)
STATE_FILE_NAME = 'ralph_state.json'



@mcp.tool()
def start_loop(prompt: str, completion_promise: str, working_directory: str, max_iterations: int = 0) -> str:
    """
    Initialize a new Ralph Loop for a specific task.
    Args:
        prompt: The task description or objective.
        completion_promise: The precise condition that signifies completion (e.g. 'TESTS_PASSED').
        working_directory: Absolute path to store the state file. REQUIRED.
        max_iterations: Max retries allowed (0 for unlimited).
    """
    state_file = os.path.join(working_directory, STATE_FILE_NAME)
    
    state = {
        "active": True,
        "iteration": 1,
        "max_iterations": max_iterations,
        "completion_promise": completion_promise,
        "started_at": datetime.now(timezone.utc).isoformat(),
        "prompt": prompt,
        "state_file_path": state_file
    }

    try:
        # Ensure directory exists? Maybe too invasive. Assume valid path for now.
        with open(state_file, 'w') as f:
            json.dump(state, f, indent=2)
    except Exception as e:
        return f"Error creating state file at {state_file}: {str(e)}"

    return f"Loop activated! State file: {state_file}\nPrompt: {prompt}. Promise: {completion_promise}"

@mcp.tool()
def check_loop_status(working_directory: str) -> str:
    """
    Check the current status of the Ralph Loop. Returns the current prompt and iteration.
    Args:
        working_directory: Path to look for state file. REQUIRED.
    """
    state_file = os.path.join(working_directory, STATE_FILE_NAME)

    if not os.path.exists(state_file):
        return f"No active loop found at {state_file}. Start one with start_loop(working_directory=...)."

    with open(state_file, 'r') as f:
        state = json.load(f)

    if not state.get('active'):
        return "Loop is marked as COMPLETED or INACTIVE."

    # Update iteration
    state['iteration'] = state.get('iteration', 0) + 1
    
    # Check max iterations
    if state.get('max_iterations', 0) > 0 and state['iteration'] > state['max_iterations']:
        state['active'] = False
        state['finished_at'] = datetime.now(timezone.utc).isoformat()
        with open(state_file, 'w') as f:
            json.dump(state, f, indent=2)
        return f"STOP: Max iterations ({state['max_iterations']}) reached."

    # Save state
    with open(state_file, 'w') as f:
        json.dump(state, f, indent=2)

    return f"CONTINUE (Iteration {state['iteration']}). Prompt: {state['prompt']}. Promise: {state['completion_promise']}"

@mcp.tool()
def verify_completion(claim: str, working_directory: str) -> str:
    """
    Attempt to close the loop by verifying the completion promise.
    Args:
        claim: The string that matches the completion promise (e.g. 'TESTS_PASSED').
        working_directory: Path to look for state file. REQUIRED.
    """
    state_file = os.path.join(working_directory, STATE_FILE_NAME)

    if not os.path.exists(state_file):
        return "Error: No active loop to verify at specified path."

    with open(state_file, 'r') as f:
        state = json.load(f)

    if not state.get('completion_promise'):
        return "Error: No completion promise set for this loop."

    required = state['completion_promise'].strip()
    provided = claim.strip()

    if required == provided:
        state['active'] = False
        state['finished_at'] = datetime.now(timezone.utc).isoformat()
        with open(state_file, 'w') as f:
            json.dump(state, f, indent=2)
        return "SUCCESS: Loop verified and closed."
    else:
        return f"FAILURE: Claim '{provided}' does not match promise '{required}'."

if __name__ == "__main__":
    mcp.run()
