#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

info() { printf 'ℹ️  %s\n' "$*"; }
ok()   { printf '✅ %s\n' "$*"; }

if ! command -v python3 >/dev/null 2>&1; then
  printf '❌ python3 is required.\n'
  exit 1
fi

VENV_DIR=".venv"
if [ ! -d "$VENV_DIR" ]; then
  info "Creating virtual environment in $VENV_DIR"
  python3 -m venv "$VENV_DIR"
else
  info "Reusing existing $VENV_DIR"
fi

# shellcheck disable=SC1090
. "$VENV_DIR/bin/activate"
ok "Activated $VENV_DIR"

export PIP_NO_INPUT=1
info "Upgrading pip"
python -m pip install --upgrade pip --quiet

HOMELAB_PYPI_URL="${HOMELAB_PYPI_URL:-https://github.com/macmattes-homelab/api/packages/HomeLab/pypi/simple/}"
info "Installing homelab from ${HOMELAB_PYPI_URL}"
python -m pip install \
  --index-url "$HOMELAB_PYPI_URL" \
  --extra-index-url "https://pypi.org/simple" \
  "homelab>=0.1.36" --quiet
ok "homelab installed"

info "Installing dev dependencies"
python -m pip install pytest pytest-cov ruff --quiet
ok "Dev dependencies installed"

info "Installing template package in development mode"
python -m pip install -e . --quiet
ok "Template package installed"

if [ -s requirements.txt ]; then
  info "Installing requirements.txt"
  python -m pip install -r requirements.txt --quiet
  ok "requirements.txt installed"
fi

if [ ! -f ".env" ] && [ -f ".env.template" ]; then
  info "Generating .env from .env.template"
  cp .env.template .env
  ok ".env created"
fi

cat <<'MSG'
✅ Bootstrap finished!
• Activate with: . .venv/bin/activate
• Tests:         pytest
MSG
