#!/bin/zsh
cd -- "${0:A:h}" || exit 1
# Finder may start Terminal without the usual user and Homebrew paths.
export PATH="$PATH:$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin"
exec uv run main.py
