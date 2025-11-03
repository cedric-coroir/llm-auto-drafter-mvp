#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR=$(cd "$(dirname "$0")/.." && pwd)

if command -v mmdc >/dev/null 2>&1; then
  CMD=(mmdc)
else
  CMD=(npx --yes @mermaid-js/mermaid-cli)
fi

"${CMD[@]}" -i "$ROOT_DIR/docs/assets/agent-sequence.mmd" -o "$ROOT_DIR/docs/assets/agent-sequence.svg"
echo "Rendered agent-sequence.svg"
