import json
import os
import sys

STATE_FILE = os.path.join(os.getcwd(), 'ralph_state.json')

def main():
    if not os.path.exists(STATE_FILE):
        print("Error: Ralph Loop not initialized. Run setup first.")
        sys.exit(1)

    with open(STATE_FILE, 'r') as f:
        state = json.load(f)

    if not state['active']:
        print("Loop COMPLETED.")
        return

    # Increment iteration
    state['iteration'] += 1
    
    # Check max iterations
    if state['max_iterations'] > 0 and state['iteration'] > state['max_iterations']:
        state['active'] = False
        reason = "Max iterations reached"
        print(f"STOP: {reason}")
    else:
        print(f"STATUS: CONTINUE (Iteration {state['iteration']})")
        print(f"PROMPT: {state['prompt']}")
        if state['completion_promise']:
            print(f"Target Promise: {state['completion_promise']}")

    with open(STATE_FILE, 'w') as f:
        json.dump(state, f, indent=2)

if __name__ == "__main__":
    main()
