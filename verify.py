import argparse
import json
import os
import sys

STATE_FILE = os.path.join(os.getcwd(), 'ralph_state.json')

def main():
    parser = argparse.ArgumentParser(description="Verify Ralph Loop Completion")
    parser.add_argument('--claim', type=str, required=True, help="The claim of completion")
    args = parser.parse_args()

    if not os.path.exists(STATE_FILE):
        print("Error: Ralph Loop not initialized.")
        sys.exit(1)

    with open(STATE_FILE, 'r') as f:
        state = json.load(f)

    if not state.get('completion_promise'):
        print("Error: No completion promise was set for this loop. Use max-iterations or manual stop.")
        sys.exit(1)

    required = state['completion_promise'].strip()
    provided = args.claim.strip()

    if required == provided:
        print("✅ SUCCESS: Completion promise verified!")
        state['active'] = False
        with open(STATE_FILE, 'w') as f:
            json.dump(state, f, indent=2)
    else:
        print("❌ FAILURE: Claim does not match required promise.")
        print(f"Required: '{required}'")
        print(f"Provided: '{provided}'")
        print("The loop continues...")
        sys.exit(1)

if __name__ == "__main__":
    main()
