# DeepSeek coding on TextFlowKit

When Scott picks DeepSeek for TextFlowKit coding, run it through Ollama with headless Codex exec. Use the installed worker script. Do not use `scripts/run_deepseek_worker.py`, another custom agent loop, or Claude Code.

- Model: `deepseek-v4.1-flash:1214-cloud`. The script's profile sets it. Do not change the model or provider, and do not fall back to another one.
- Endpoint: Ollama at `http://127.0.0.1:11434/v1`.
- Script: `C:\Users\scott\.codex\skills\openai-multi-agent\scripts\run_ollama_code_worker.py`
- Effort: `high` for coding, `low` for monitoring and routine checks, `max` for particularly difficult assignments.

## Run it

Set `$worktree` to a Git worktree for this job. Set `$run` to a new empty folder outside the checkout. Write the brief to `brief.txt` in `$run`.

```powershell
$worker = "$HOME\.codex\skills\openai-multi-agent\scripts\run_ollama_code_worker.py"
python $worker --cwd $worktree --prompt-file "$run\brief.txt" --result-file "$run\result.txt" --events-file "$run\events.jsonl" --stderr-file "$run\stderr.log" --receipt-file "$run\receipt.json" --effort high
```

To continue a stopped worker, use the same command with new output file names and `--resume <SESSION_ID>`. The session ID is in the receipt.

## Rules

- The worker runs with full disk access and no sandbox. It gets the environment of the shell that starts it. Use a separate worktree, keep secrets out of the brief, and name the files that the worker may change.
- The worker does the assigned unit only. It does not push, merge, tag, publish or start other workers.
- Accept the work only when the receipt says `"success": true`, the diff is real and the tests ran. Exit code 0 alone is not proof.
- If the script or Ollama does not work, repair it or report the problem.

This does not change Whistle, the application cleanup models, or the release rules.
