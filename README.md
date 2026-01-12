# Ralph Loop Port (MCP Server)

A Python implementation of the **Ralph Loop** pattern, ported as a Model Context Protocol (MCP) server. This tool enables AI Agents to engage in verifiable, recursive self-checking loops to ensure task completion.

> **Origin**: This project is a port of the [original Ralph Loop plugin](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/ralph-loop) by Anthropic.

## 🚀 Overview

The Ralph Loop ensures that an agent does not just "say" it is done, but mathematically verifies a "completion promise" before exiting a task loop. It introduces a stateful mechanism to:
1.  **Commit** to a specific prompt and success condition (Promise).
2.  **Iterate** on the task while tracking progress.
3.  **Verify** the condition has been met before exiting.

This is particularly useful for robust agentic workflows involving coding, testing, or complex multi-step reasoning.

## 📦 Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/your-username/ralph-loop-port.git
    cd ralph-loop-port
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## ⚙️ Configuration (MCP)

To use this tool with Claude Desktop, Antigravity, or any MCP-compliant client, add the following configuration to your MCP config file (e.g., `mcp_config.json` or `config.json`).

**Important**: Adjust the path to where you cloned the repository.

```json
{
  "mcpServers": {
    "ralph-loop": {
      "command": "python",
      "args": [
        "C:/Projects/ralph-loop-port/server.py"
      ]
    }
  }
}
```

*Tip: If using `uv`, replace `"command": "python"` with `"command": "uv"` and args with `["run", "--with", "fastmcp", "C:/.../server.py"]`.*

## 🛠️ Usage

Once configured, the following tools will be available to your Agent:

### 1. `start_loop`
Initializes a new task loop.
- **`prompt`** (string): The clear objective of the task.
- **`completion_promise`** (string): A precise string token that signifies completion (e.g., `TESTS_PASSED`, `FILE_CREATED`).
- **`working_directory`** (string, **REQUIRED**): The absolute path to the project root where the state file (`ralph_state.json`) should be stored. This allows multiple projects to run their own loops independently.
- **`max_iterations`** (int, optional): Safety limit for retries (default: 0 = unlimited).

### 2. `check_loop_status`
Checks the current state of the loop. The agent should call this periodically.
- **`working_directory`** (string, **REQUIRED**): Must match the directory used in `start_loop`.
- *Returns*: Continue instruction with iteration count, or Stop instruction if limit reached.

### 3. `verify_completion`
Attempts to close the loop.
- **`claim`** (string): The token that matches the original `completion_promise`.
- **`working_directory`** (string, **REQUIRED**): Must match the directory used in `start_loop`.
- *Returns*: Success message if `claim` == `promise`, otherwise fails and forces the loop to continue.

## 🗣️ Prompt Examples

Since the tools are exposed natively to the Agent, you can use natural language to trigger the loop. It helps to be explicit about the **Completion Promise** (the "password" to finish).

**Scenario 1: Simple Fix**
> "Please fix the unit tests in `auth.py`. Start a loop and don't stop until `pytest` passes 100%. Use 'TESTS_GREEN' as the completion promise."

**Scenario 2: Complex Feature Implementation**
> "Start a ralph loop (max 5 iterations) to build a Web App for Expense Tracking (must include accounts, credit cards, and transactions). Create and run tests for every feature. Only close the loop when all tests pass. Completion token: 'APP_FINISHED'."

---

## 🖥️ Command Line Usage (Legacy)

You can also use the scripts directly from the terminal without an MCP client:

```bash
# Start
python setup.py "Fix bugs" --completion-promise "FIXED"

# Check
python check_status.py

# Verify
python verify.py --claim "FIXED"
```
*Note: The CLI scripts default to creating `ralph_state.json` in the current working directory.*

## 📄 License

This project is licensed under the [MIT License](LICENSE).
