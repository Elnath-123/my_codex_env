---
name: ssh-remote-hosts
description: Map the user's named remote machines to configured SSH hosts and operate on them. Use when the user mentions taishan, 泰山, 泰山开发机, dev, 开发机, train, 训练机, remote development machine, or training machine, or asks Codex to connect over SSH to run commands, inspect files, edit files, or manage processes on those machines.
---

# SSH Remote Hosts

Use the user's `~/.ssh/config` aliases as the source of truth for remote access.

## Host mapping

- `taishan`, `泰山`, `泰山开发机`: SSH host alias `taishan`
- `dev`, `开发机`, `开发机器`: SSH host alias `dev`
- `train`, `训练机`, `训练机器`: SSH host alias `train`

Known config from the user's `~/.ssh/config`:

- `taishan`: `root@11.72.100.91`, port `443`, identity `~/.ssh/codex_mesh_ed25519`
- `dev`: alias `dev`; locally it may use the EasyAlgo ProxyCommand, while remote machines use `lirongqing.8@6.235.93.196:2222`
- `train`: alias `train`; locally it reaches `root@6.5.86.203:443`, typically via `dev` as ProxyJump

Prefer `ssh <alias>` instead of spelling out hostnames, ports, users, or keys. This lets OpenSSH apply the user's current config.

## Operating procedure

1. Resolve the user's machine name to the SSH alias above.
2. If the target is ambiguous, ask one concise clarification question.
3. For remote inspection, run commands through `ssh <alias> '<command>'`.
4. For remote edits, first inspect the relevant file with `ssh <alias> 'sed -n ...'` or another read-only command, then make a narrow edit using an appropriate remote command.
5. Keep remote commands scoped to the requested machine and task.
6. Report which host alias was used in the final response.

## Safety

- Treat remote machines as live systems.
- Do not run destructive commands such as `rm`, `git reset --hard`, service restarts, package installs, or process kills unless the user explicitly asks for that action or approves it after a clear explanation.
- Prefer read-only commands until the task requires a change.
- If a command needs network access, privilege changes, or long-running jobs on the remote machine, state what will run before executing when practical.
- Do not copy private SSH key material or print secret file contents.
