#!/bin/bash
# Hook SessionStart — rend les skills disponibles globalement, à jour.
#
# Pourquoi : le conteneur Claude Code est éphémère, seul le dépôt git survit.
# Et une session peut tourner sur une ancienne branche, ou garder une copie du
# repo ouverte avant qu'on ajoute un skill sur la branche principale. Ce hook
# installe donc dans ~/.claude/skills :
#   1) les skills de la branche PAR DÉFAUT, lus à jour sur GitHub (prioritaires) ;
#   2) puis ceux de la copie locale (skills propres à la branche courante).
# Copie non destructive (cp -rn) : n'écrase jamais un skill déjà présent
# (dont ceux gérés par le compte Claude : pdf, docx, skill-creator…).
#
# Le repo est la source de vérité : ajoute un skill dans .claude/skills/ sur la
# branche principale, et toute session (même ancienne) l'aura au démarrage.

set -u

GLOBAL_SKILLS="$HOME/.claude/skills"
REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"
PROJECT_SKILLS="$REPO_DIR/.claude/skills"
mkdir -p "$GLOBAL_SKILLS"

# 1) Skills de la branche par défaut, à jour sur GitHub.
SOURCE="locale seulement"
DEFAULT_BRANCH=$(timeout 20 git -C "$REPO_DIR" ls-remote --symref origin HEAD 2>/dev/null \
  | sed -n 's#^ref: refs/heads/\(.*\)[[:space:]]HEAD$#\1#p')
if [ -n "$DEFAULT_BRANCH" ]; then
  TIP=$(timeout 20 git -C "$REPO_DIR" ls-remote origin "refs/heads/$DEFAULT_BRANCH" 2>/dev/null | cut -f1)
  # Ne télécharge que si ce commit n'est pas déjà dans la copie locale.
  if [ -n "$TIP" ] && ! git -C "$REPO_DIR" cat-file -e "$TIP^{commit}" 2>/dev/null; then
    timeout 120 git -C "$REPO_DIR" fetch -q --depth=1 --no-write-fetch-head origin \
      "+refs/heads/$DEFAULT_BRANCH:refs/claude/skills-source" 2>/dev/null || TIP=""
  fi
  if [ -n "$TIP" ]; then
    TMP=$(mktemp -d)
    if git -C "$REPO_DIR" archive "$TIP" .claude/skills 2>/dev/null | tar -x -C "$TMP" 2>/dev/null; then
      cp -rn "$TMP/.claude/skills"/. "$GLOBAL_SKILLS"/ 2>/dev/null || true
      SOURCE="branche $DEFAULT_BRANCH à jour + copie locale"
    fi
    rm -rf "$TMP"
  fi
fi

# 2) Skills de la copie locale (branche courante).
cp -rn "$PROJECT_SKILLS"/. "$GLOBAL_SKILLS"/ 2>/dev/null || true

GLOBAL_COUNT=$(find "$GLOBAL_SKILLS" -maxdepth 1 -mindepth 1 -type d | wc -l | tr -d ' ')
echo "✅ Skills disponibles globalement : $GLOBAL_COUNT (source : $SOURCE)"
