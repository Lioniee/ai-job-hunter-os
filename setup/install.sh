#!/usr/bin/env bash
# AI Job Hunter OS — environment check and local workspace init.
# Built by @Lionieio (https://x.com/Lionieio)
# Personal files land in workspace/ which is gitignored.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
WORKSPACE="${ROOT}/workspace"

BOLD="\033[1m"
GREEN="\033[32m"
YELLOW="\033[33m"
RED="\033[31m"
RESET="\033[0m"

ok()   { printf "  ${GREEN}✓${RESET} %s\n" "$1"; }
warn() { printf "  ${YELLOW}!${RESET} %s\n" "$1"; }
err()  { printf "  ${RED}✗${RESET} %s\n" "$1"; }
hdr()  { printf "\n${BOLD}%s${RESET}\n" "$1"; }

REQUIRED_MISSING=0

usage() {
  cat <<'EOF'
AI Job Hunter OS — setup (@Lionieio)

Usage:
  ./setup/install.sh --check     Verify python3, git, and optional PDF tools
  ./setup/install.sh init        Create a gitignored workspace/ for your CV and tracker
  ./setup/install.sh --help      Show this help

Nothing here installs packages or submits applications.
Personal CVs stay in workspace/ and are listed in .gitignore.
EOF
}

check_required() {
  local name="$1"
  local hint="$2"
  if command -v "$name" >/dev/null 2>&1; then
    local path
    path="$(command -v "$name")"
    ok "${name} -> ${path}"
  else
    err "${name} missing (${hint})"
    REQUIRED_MISSING=1
  fi
}

check_optional() {
  local name="$1"
  local hint="$2"
  if command -v "$name" >/dev/null 2>&1; then
    ok "${name} -> $(command -v "$name")"
  else
    warn "${name} not installed — optional (${hint})"
  fi
}

run_check() {
  hdr "Required"
  check_required python3 "install Python 3.9+"
  check_required git "install git"

  if command -v python3 >/dev/null 2>&1; then
    local version
    version="$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:3])))')"
    ok "python3 version ${version}"
    local major minor
    major="$(python3 -c 'import sys; print(sys.version_info[0])')"
    minor="$(python3 -c 'import sys; print(sys.version_info[1])')"
    if [[ "${major}" -lt 3 || ( "${major}" -eq 3 && "${minor}" -lt 9 ) ]]; then
      err "python3 ${version} is older than 3.9"
      REQUIRED_MISSING=1
    fi
  fi

  hdr "Repo scripts"
  local script
  for script in scripts/ats_score.py scripts/tracker.py scripts/export_cv.py; do
    if [[ -f "${ROOT}/${script}" ]]; then
      if python3 -m py_compile "${ROOT}/${script}"; then
        ok "${script} compiles"
      else
        err "${script} failed to compile"
        REQUIRED_MISSING=1
      fi
    else
      err "${script} missing"
      REQUIRED_MISSING=1
    fi
  done

  hdr "Optional PDF helpers"
  check_optional pandoc "only if you want a second Markdown-to-PDF path; HTML export needs nothing"
  check_optional weasyprint "optional HTML-to-PDF; browsers can Print-to-PDF with zero install"

  hdr "Workspace"
  if [[ -d "${WORKSPACE}" ]]; then
    ok "workspace/ exists (gitignored)"
  else
    warn "workspace/ not created yet — run ./setup/install.sh init"
  fi
  if [[ -f "${WORKSPACE}/profile.md" ]]; then
    ok "workspace/profile.md present"
  else
    warn "workspace/profile.md missing — init copies a starter you fill in"
  fi
  if [[ -f "${WORKSPACE}/my-applications.csv" ]]; then
    ok "workspace/my-applications.csv present"
  else
    warn "workspace/my-applications.csv missing — init copies the tracker"
  fi

  printf "\n"
  if [[ "${REQUIRED_MISSING}" -ne 0 ]]; then
    err "Check failed. Install the missing required tools and re-run."
    return 1
  fi
  ok "Check passed. Point your agent at this repo and read AGENTS.md."
  return 0
}

copy_if_absent() {
  local src="$1"
  local dest="$2"
  if [[ ! -f "${src}" ]]; then
    err "missing starter file: ${src}"
    return 1
  fi
  if [[ -e "${dest}" ]]; then
    warn "kept existing $(basename "${dest}")"
    return 0
  fi
  cp "${src}" "${dest}"
  ok "created ${dest#${ROOT}/}"
}

init_workspace() {
  hdr "Initializing local workspace"
  mkdir -p "${WORKSPACE}"
  ok "workspace/ ready"
  copy_if_absent "${ROOT}/templates/application-tracker.csv" "${WORKSPACE}/my-applications.csv"
  copy_if_absent "${ROOT}/templates/profile.example.md" "${WORKSPACE}/profile.md"

  local readme="${WORKSPACE}/README.md"
  if [[ ! -e "${readme}" ]]; then
    cat > "${readme}" <<'EOF'
# Local workspace (gitignored)

This folder is yours. It is listed in `.gitignore` so a personal CV, tracker, and drafts stay off GitHub.

- `profile.md` — facts the agent is allowed to use. Replace every placeholder. Do not invent the rest.
- `my-applications.csv` — your hunt tracker. Update it with `python3 scripts/tracker.py`.
- Put tailored CVs here, for example `workspace/cv-acme.md`.

Nothing in this folder is an application. You submit. The agent drafts.
EOF
    ok "created workspace/README.md"
  else
    warn "kept existing workspace/README.md"
  fi

  printf "\n"
  ok "Init complete. Edit workspace/profile.md before hunting."
  printf "  Tracker: python3 scripts/tracker.py list\n"
  printf "  Score:   python3 scripts/ats_score.py <cv.md> <jd.txt>\n"
}

main() {
  local cmd="${1:---help}"
  case "${cmd}" in
    --check|-c)
      run_check
      ;;
    init)
      init_workspace
      ;;
    --help|-h|help)
      usage
      ;;
    *)
      err "Unknown command: ${cmd}"
      usage
      return 1
      ;;
  esac
}

main "$@"
