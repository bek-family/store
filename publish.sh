#!/bin/sh
# The store made again from apps.list: each app built at its commit with
# bek-app, signed by the publisher's key, and put here as
# <name>-<version>.wasm; then index.json listing them, signed by the
# repository's key into index.sig. Commit and push what changed: GitHub
# Pages serves this folder.
#
#   ./publish.sh
#
# BEK_APP names bek-app (else the one on the path); PUBLISHER_KEY and
# REPOSITORY_KEY the keys (else ~/.config/bek-family/keys/publisher.key and
# repository.key), never kept here. APPS names a folder of the apps'
# checkouts to build in, each at its listed commit; else each is cloned
# into work/. A Python app needs componentize-py (COMPONENTIZE_PY), a C# one
# the .NET SDK, as bek-app says.
set -eu

here=$(cd "$(dirname "$0")" && pwd)
keys=$HOME/.config/bek-family/keys
bek_app=${BEK_APP:-bek-app}
publisher=${PUBLISHER_KEY:-$keys/publisher.key}
repository=${REPOSITORY_KEY:-$keys/repository.key}

for key in "$publisher" "$repository"; do
    [ -f "$key" ] || { echo "publish.sh: no key $key" >&2; exit 1; }
done
command -v "$bek_app" >/dev/null || { echo "publish.sh: no bek-app (BEK_APP)" >&2; exit 1; }

# The app's folder at its commit: the checkout in APPS, or a clone.
checkout() {
    name=$1 url=$2 commit=$3
    if [ -n "${APPS:-}" ]; then
        folder=$APPS/$name
        at=$(git -C "$folder" rev-parse HEAD)
        if [ "$at" != "$commit" ]; then
            echo "publish.sh: $folder is at $at, apps.list says $commit" >&2
            exit 1
        fi
    else
        folder=$here/work/$name
        [ -d "$folder" ] || git clone -q "$url" "$folder"
        git -C "$folder" fetch -q origin
        git -C "$folder" checkout -q "$commit"
    fi
    echo "$folder"
}

rm -f "$here"/*.wasm
grep -v '^#' "$here/apps.list" | while read -r name url commit; do
    [ -n "$name" ] || continue
    folder=$(checkout "$name" "$url" "$commit")
    echo "$name: building at ${commit%"${commit#???????}"}…"
    signed=$("$bek_app" pack "$folder" --key "$publisher" | tail -n 1)
    cp "$signed" "$here/"
done
"$bek_app" index "$here" --key "$repository"
