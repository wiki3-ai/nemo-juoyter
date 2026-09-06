#!/usr/bin/env bash
set -euo pipefail

VENV_DIR="${WORKSPACE_FOLDER:-/workspaces/nemo-jupyter}/.venv"

python3 -m venv "${VENV_DIR}"
"${VENV_DIR}/bin/pip" install --upgrade pip
"${VENV_DIR}/bin/pip" install jupyterlab
