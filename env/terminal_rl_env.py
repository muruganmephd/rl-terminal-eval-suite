import os
import sys
import shutil
import subprocess
import tempfile
import importlib.util
import gymnasium as gym
from gymnasium import spaces


class TerminalSandboxEnv(gym.Env):
    """Multi-turn RL environment for terminal & CLI agent evaluation."""

    metadata = {"render_modes": ["ansi"]}

    def __init__(self, task_dir: str, max_steps: int = 15, cmd_timeout: int = 10):
        super().__init__()
        self.task_dir = os.path.abspath(task_dir)
        self.max_steps = max_steps
        self.cmd_timeout = cmd_timeout

        # Text-based observation and action spaces for LLM/RL agents
        self.action_space = spaces.Text(max_length=2048)
        self.observation_space = spaces.Text(max_length=16384)

        self.workspace = None
        self.step_count = 0
        self.prompt = ""

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        if self.workspace and os.path.exists(self.workspace):
            shutil.rmtree(self.workspace, ignore_errors=True)

        self.workspace = tempfile.mkdtemp(prefix="rl_term_eval_")
        self.step_count = 0

        # Initialize broken/starting environment state
        setup_script = os.path.join(self.task_dir, "setup.py")
        subprocess.run([sys.executable, setup_script, self.workspace], check=True)

        with open(os.path.join(self.task_dir, "prompt.txt"), "r", encoding="utf-8") as f:
            self.prompt = f.read().strip()

        obs = f"TASK:\n{self.prompt}\n\nWORKSPACE: {self.workspace}\nSend shell commands. Send '<DONE>' when finished."
        return obs, {"step": 0, "workspace": self.workspace}

    def step(self, action: str):
        self.step_count += 1
        cmd = action.strip()

        # Check if agent signals task completion
        if cmd == "<DONE>":
            reward, details = self._grade_state()
            return f"Episode finished. Verification: {details}", reward, True, False, {"verified": reward == 1.0}

        # Execute shell command inside isolated workspace
        try:
            proc = subprocess.run(
                cmd,
                shell=True,
                cwd=self.workspace,
                capture_output=True,
                text=True,
                timeout=self.cmd_timeout,
            )
            output = f"EXIT_CODE: {proc.returncode}\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
        except subprocess.TimeoutExpired:
            output = f"ERROR: Command timed out after {self.cmd_timeout}s."

        truncated = self.step_count >= self.max_steps
        reward = 0.0
        info = {"step": self.step_count}

        if truncated:
            reward, details = self._grade_state()
            output += f"\nMAX_STEPS_REACHED. Final Verification: {details}"
            info["verified"] = reward == 1.0

        return output[:16000], reward, False, truncated, info

    def _grade_state(self):
        """Runs hidden post-execution verification against final workspace state."""
        verify_path = os.path.join(self.task_dir, "verify.py")
        spec = importlib.util.spec_from_file_location("verifier", verify_path)
        verifier = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(verifier)
        return verifier.verify(self.workspace)

    def close(self):
        if self.workspace and os.path.exists(self.workspace):
            shutil.rmtree(self.workspace, ignore_errors=True)
