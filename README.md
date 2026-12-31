# RL Terminal Evaluation Suite

A lightweight, Gymnasium-compatible reinforcement learning environment and deterministic evaluation harness modeled after **Terminal-Bench**.

## Architecture
- **Multi-Turn Sandbox (`env/terminal_rl_env.py`)**: Wraps isolated temporary workspaces in a standard `gymnasium.Env` loop (`reset` / `step`) with command timeouts and step budgets.
- **Deterministic Post-Execution Verifiers (`tasks/*/verify.py`)**: Grades agents strictly on the final filesystem/data state rather than surface text output, producing binary RL reward signals (`1.0` / `0.0`).
- **Oracle Trajectory Harness (`run_eval.py`)**: Validates task solvability and computes `pass@1` benchmark scores.

## Quickstart
```bash
pip install -r requirements.txt
python run_eval.py
```
