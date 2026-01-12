import argparse
import json
import os
import sys
from datetime import datetime, timezone

STATE_FILE = os.path.join(os.getcwd(), 'ralph_state.json')

def main():
    parser = argparse.ArgumentParser(description="Initialize Ralph Loop")
    parser.add_argument('prompt', nargs='+', help="The prompt to loop on")
    parser.add_argument('--max-iterations', type=int, default=0, help="Max iterations (0 for unlimited)")
    parser.add_argument('--completion-promise', type=str, default=None, help="The exact phrase required to stop")

    args = parser.parse_args()
    prompt_text = " ".join(args.prompt)

    state = {
        "active": True,
        "iteration": 1,
        "max_iterations": args.max_iterations,
        "completion_promise": args.completion_promise,
        "started_at": datetime.now(timezone.utc).isoformat(),
        "prompt": prompt_text
    }

    os.makedirs(os.path.dirname(STATE_FILE), exist_ok=True)
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f, indent=2)

    print(f"\n🔄 Ralph loop activated!")
    print(f"Iteration: 1")
    print(f"Max iterations: {'unlimited' if args.max_iterations == 0 else args.max_iterations}")
    print(f"Completion promise: {args.completion_promise if args.completion_promise else 'None (runs forever)'}")
    print("\nThe loop is now active. You must act on the prompt below.")
    print("To check status or get the prompt again, usage of the workflow is required.")
    
    if args.completion_promise:
        print("\n" + "="*60)
        print("CRITICAL - Ralph Loop Completion Promise")
        print("="*60)
        print(f"To complete this loop, you must verify with: --claim \"{args.completion_promise}\"")
        print("STRICT REQUIREMENTS:")
        print("  ✓ checks must be honest")
        print("  ✓ Do NOT verify if requirements are not met")
        print("="*60)
    
    print(f"\nPROMPT: {prompt_text}\n")

if __name__ == "__main__":
    main()
