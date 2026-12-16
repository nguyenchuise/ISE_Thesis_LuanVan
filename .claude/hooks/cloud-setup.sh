#!/usr/bin/env bash
# Installs the video tools that the Watch plugin and ffmpeg-skill need
# (ffmpeg/ffprobe, yt-dlp, Deno) in Claude Code cloud sessions.
# Does nothing on a local machine. Safe to run repeatedly: it skips what is
# already installed, and it never fails the session.

[ "${CLAUDE_CODE_REMOTE:-}" = "true" ] || exit 0

log() { echo "[cloud-setup] $*" >&2; }
have() { command -v "$1" >/dev/null 2>&1; }

SUDO=""
if [ "$(id -u)" -ne 0 ] && have sudo; then SUDO="sudo -n"; fi

# Make user-level installs visible to the rest of the session.
export PATH="$HOME/.local/bin:$HOME/.deno/bin:$PATH"
if [ -n "${CLAUDE_ENV_FILE:-}" ]; then
  echo 'export PATH="$HOME/.local/bin:$HOME/.deno/bin:$PATH"' >> "$CLAUDE_ENV_FILE"
fi

# ffmpeg + ffprobe
if ! have ffmpeg || ! have ffprobe; then
  log "installing ffmpeg"
  { $SUDO apt-get update -qq && DEBIAN_FRONTEND=noninteractive $SUDO apt-get install -y -qq ffmpeg; } >/dev/null 2>&1 \
    || log "ffmpeg install failed (check the environment's network access)"
fi

# yt-dlp (always upgrade: sites change often and old versions break)
if have python3; then
  log "installing/upgrading yt-dlp"
  python3 -m pip install -q -U --user "yt-dlp[default]" >/dev/null 2>&1 \
    || python3 -m pip install -q -U --user --break-system-packages "yt-dlp[default]" >/dev/null 2>&1 \
    || log "yt-dlp install failed"
fi

# Python libraries the docx/pptx document skills use to read Word and slide files
if have python3 && ! python3 -c "import docx, pptx, markitdown" >/dev/null 2>&1; then
  log "installing document-skill python libraries"
  python3 -m pip install -q --user python-docx python-pptx "markitdown[docx,pptx]" >/dev/null 2>&1 \
    || python3 -m pip install -q --user --break-system-packages python-docx python-pptx "markitdown[docx,pptx]" >/dev/null 2>&1 \
    || log "document-skill python libraries install failed"
fi

# Deno (yt-dlp uses it to solve YouTube's JavaScript challenges)
if ! have deno; then
  log "installing deno"
  if have npm; then
    npm install -g --silent deno >/dev/null 2>&1 || log "deno install via npm failed"
  else
    log "npm not found; skipping deno"
  fi
fi

for t in ffmpeg ffprobe yt-dlp deno; do
  have "$t" || log "missing after setup: $t"
done
exit 0
