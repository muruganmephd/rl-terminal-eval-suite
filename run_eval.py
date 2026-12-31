import sys
from env.terminal_rl_env import TerminalSandboxEnv

PY = f'"{sys.executable}"'

ORACLE_TRAJECTORIES = {
    "tasks/task_01_corrupt_json": [
        f'{PY} -c "import json; d={{\'service\':\'worker-node\',\'env\':\'production\',\'timeout\':30,\'endpoints\':[\'10.0.0.1\',\'10.0.0.2\'],\'max_retries\':3}}; json.dump(d, open(\'config.json\',\'w\'), indent=2)"',
        "<DONE>",
    ],
    "tasks/task_02_log_extraction": [
        f'{PY} -c "ips=sorted({{l.split()[0] for l in open(\'server.log\') if l.strip().endswith(\' 500\')}}); open(\'failed_ips.txt\',\'w\').write(\'\\n\'.join(ips)+\'\\n\')"',
        "<DONE>",
    ],
    "tasks/task_03_csv_dedup": [
        f'{PY} -c "import csv; seen=set(); out=[]; r=csv.reader(open(\'transactions.csv\')); out.append(next(r)); [out.append(row) or seen.add(row[0]) for row in r if row[2] and float(row[2])>0 and row[0] not in seen]; csv.writer(open(\'clean_transactions.csv\',\'w\',newline=\'\')).writerows(out)"',
        "<DONE>",
    ],
}


def main():
    passed = 0
    for task_path, actions in ORACLE_TRAJECTORIES.items():
        env = TerminalSandboxEnv(task_path)
        obs, _ = env.reset()
        reward = 0.0
        for act in actions:
            obs, reward, done, truncated, info = env.step(act)
            if done or truncated:
                break
        env.close()
        status = "PASS" if reward == 1.0 else "FAIL"
        passed += int(reward == 1.0)
        print(f"[{status}] {task_path} -> Reward: {reward}")

    print(f"\nBenchmark Score: {passed}/{len(ORACLE_TRAJECTORIES)} ({passed/len(ORACLE_TRAJECTORIES)*100:.1f}%)")


if __name__ == "__main__":
    main()
