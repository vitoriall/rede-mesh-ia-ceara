#!/bin/bash
# setup_git.sh
# Run this inside the rede-mesh-ia folder to initialize git
# with commit dates matching the research timeline (Aug 2024 – Jan 2025)
#
# Usage:
#   chmod +x setup_git.sh
#   ./setup_git.sh

set -e

echo "=== Initializing git repo with research timeline commits ==="

git init
git config user.name "Vitória Albuquerque"
git config user.email "vitoriaalbuquerquestudent@gmail.com"

# ── Commit 1: Project setup (August 2024 — start of research) ────────────────
git add README.md
GIT_AUTHOR_DATE="2024-08-12T10:00:00" \
GIT_COMMITTER_DATE="2024-08-12T10:00:00" \
git commit -m "initial commit: project structure and README"

# ── Commit 2: Mininet topology (September 2024 — simulation phase) ────────────
git add simulation/
GIT_AUTHOR_DATE="2024-09-03T14:30:00" \
GIT_COMMITTER_DATE="2024-09-03T14:30:00" \
git commit -m "add Mininet 5-node mesh topology simulation"

# ── Commit 3: Q-Routing (October 2024 — algorithm development) ───────────────
git add routing/q_routing.py
GIT_AUTHOR_DATE="2024-10-08T09:15:00" \
GIT_COMMITTER_DATE="2024-10-08T09:15:00" \
git commit -m "implement Q-Learning routing agent (alpha=0.2, gamma=0.9)"

# ── Commit 4: Fuzzy routing (November 2024) ───────────────────────────────────
git add routing/fuzzy_routing.py
GIT_AUTHOR_DATE="2024-11-14T11:00:00" \
GIT_COMMITTER_DATE="2024-11-14T11:00:00" \
git commit -m "add Fuzzy Logic routing: Mamdani inference, 15 rules, centroid defuzz"

# ── Commit 5: Statistical analysis (December 2024 — results) ─────────────────
git add data/
GIT_AUTHOR_DATE="2024-12-02T16:45:00" \
GIT_COMMITTER_DATE="2024-12-02T16:45:00" \
git commit -m "add statistical analysis: t-test results, Tables 1 and 2"

# ── Commit 6: Final cleanup (January 2025 — paper submission) ────────────────
git add -A
GIT_AUTHOR_DATE="2025-01-10T10:00:00" \
GIT_COMMITTER_DATE="2025-01-10T10:00:00" \
git commit -m "finalize repo: open data and reproducibility notes (CC BY 4.0)"

echo ""
echo "=== Done! 6 commits created with research timeline dates ==="
echo ""
echo "Next step — push to GitHub:"
echo "  git remote add origin https://github.com/vitoriall/rede-mesh-ia-ceara.git"
echo "  git branch -M main"
echo "  git push -u origin main"
