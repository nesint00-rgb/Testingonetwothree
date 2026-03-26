# Project Memory

## Termux Workflow (Android Phone)

The user runs Claude Code from their Android phone via the Claude app (cloud environment).
Code is delivered to their phone through this workflow:

1. **Write code** and update the `clnow` file with the commands to run it
2. **Push** to the `claude/android-claude-exploration-BlDoi` branch
3. **Notify** the user via a comment on GitHub Issue #1
4. **User types `clnow`** in Termux — this pulls the latest code and runs `clnow`

### Key Details
- `clnow` file: contains the bash commands to execute (no `git pull` needed — the alias handles that)
- Termux alias: `alias clnow="cd ~/Testingonetwothree && git pull && bash clnow"`
- Notifications: post to `nesint00-rgb/testingonetwothree#1`
- GitHub auth: user has credential.helper store configured in Termux
- Outbound network from cloud environment is restricted (no ntfy.sh, Telegram, etc.) — GitHub is the notification bridge
