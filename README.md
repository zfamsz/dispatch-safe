# Dispatch Safe

A small, safety-first dispatch pattern for background AI workers.

Dispatch Safe keeps the useful parts of checklist-based delegation — a plan file, question/answer IPC, an output artifact, and a timeout — while adding hard limits that many agent setups miss:

- No permission bypass flags
- No arbitrary shell commands in config
- Request, tool-call, time, and cost budgets per task
- Stop on rate limits instead of retrying blindly
- One blocker question at a time
- Secrets stay in the worker's own vault or connector
- Submit, publish, payment, account, key, and wallet actions stay with the owner
- Coordinator verifies the result before reporting it

## Layout

```text
skills/dispatch-safe/
  SKILL.md
  scripts/dispatch_safe.py
tests/
  test_dispatch_safe.py
```

## Quick start

```bash
python3 skills/dispatch-safe/scripts/dispatch_safe.py new my-task \
  --title "Review the login flow" \
  --worker subagent \
  --max-requests 10 \
  --max-tools 20 \
  --timeout-minutes 30
```

Tasks are created under `~/workspace/dispatch-safe/tasks/<slug>/` with `task.json`, `plan.md`, `output.md`, and an `ipc/` folder.

## License

MIT © zfamsz
