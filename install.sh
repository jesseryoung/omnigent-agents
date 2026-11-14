#!/bin/sh
set -eu

if [ "$#" -ne 1 ]; then
    printf 'Usage: %s <server-url>\n' "$0" >&2
    exit 2
fi

case "$1" in
    http://?*|https://?*) server_url=$1 ;;
    *) printf 'Provide an explicit http:// or https:// server URL.\n' >&2; exit 2 ;;
esac

if ! command -v omni >/dev/null 2>&1; then
    printf 'Install the Omnigent CLI (omni) before running this script.\n' >&2
    exit 1
fi

repo_dir=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
found=false
for agent_dir in "$repo_dir"/agents/*; do
    [ -f "$agent_dir/config.yaml" ] || continue
    found=true
    printf 'Installing %s\n' "${agent_dir##*/}"
    omni agent add "$agent_dir" --server "$server_url"
done

if [ "$found" = false ]; then
    printf 'No agent bundles found in %s/agents.\n' "$repo_dir" >&2
    exit 1
fi
