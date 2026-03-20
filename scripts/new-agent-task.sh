#!/usr/bin/env bash

set -euo pipefail

usage() {
  cat <<'EOF'
Usage:
  scripts/new-agent-task.sh <task-name> [agent-sequence]

Examples:
  scripts/new-agent-task.sh "add-report-export"
  scripts/new-agent-task.sh "bugfix-login" "planner tester coder reviewer tester release-docs"
EOF
}

if [[ $# -lt 1 || $# -gt 2 ]]; then
  usage
  exit 1
fi

task_name="$1"
agent_sequence="${2:-planner coder reviewer tester release-docs}"

slug="$(printf '%s' "$task_name" | tr '[:upper:]' '[:lower:]' | sed -E 's/[^a-z0-9]+/-/g; s/^-+//; s/-+$//')"

if [[ -z "$slug" ]]; then
  echo "error: task name produced an empty slug" >&2
  exit 1
fi

case "$agent_sequence" in
  *"  "*)
    echo "error: agent sequence contains repeated spaces" >&2
    exit 1
    ;;
esac

for agent in $agent_sequence; do
  case "$agent" in
    planner|coder|reviewer|tester|mechanic|release-docs)
      ;;
    *)
      echo "error: unsupported agent '$agent'" >&2
      exit 1
      ;;
  esac
done

task_dir="work/agent-tasks/$slug"

if [[ -e "$task_dir" ]]; then
  echo "error: task directory already exists: $task_dir" >&2
  exit 1
fi

mkdir -p "$task_dir"/handoffs

cp templates/agents/task-intake.md "$task_dir/00-task-intake.md"
cp templates/agents/handoff.md "$task_dir/handoffs/README.md"

step=10
for agent in $agent_sequence; do
  template="templates/agents/${agent}-output.md"
  output_file="$(printf '%s/%02d-%s.md' "$task_dir" "$step" "$agent")"
  cp "$template" "$output_file"
  step=$((step + 10))
done

cat > "$task_dir/README.md" <<EOF
# $task_name

Slug: \`$slug\`

Agent sequence: \`$agent_sequence\`

## Files

- \`00-task-intake.md\`: initial task brief
- \`handoffs/\`: explicit handoff notes between agents

## Suggested Use

1. Fill in \`00-task-intake.md\`.
2. Work through the numbered agent files in order.
3. Add a handoff note in \`handoffs/\` whenever context would otherwise be lost.
EOF

echo "Created task workspace: $task_dir"
echo "Agent sequence: $agent_sequence"
