#!/usr/bin/env bash
# Copies a pinned Three.js (core plus the addons scene.js imports) into ./lib, so renders never fetch it.
set -euo pipefail
VERSION="${1:-0.181.0}"
here="$(cd "$(dirname "$0")" && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
(cd "$tmp" && npm pack "three@${VERSION}" --silent >/dev/null && tar -xzf "three-${VERSION}.tgz")
src="$tmp/package"
mkdir -p "$here/lib/jsm/lights"
cp "$src/build/three.module.js" "$src/build/three.core.js" "$here/lib/"
cp "$src/examples/jsm/environments/RoomEnvironment.js" "$here/lib/jsm/"
cp "$src/examples/jsm/lights/RectAreaLightUniformsLib.js" "$src/examples/jsm/lights/RectAreaLightTexturesLib.js" "$here/lib/jsm/lights/"
echo "three@${VERSION} vendored into $here/lib"
