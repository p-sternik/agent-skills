#!/usr/bin/env bash
set -euo pipefail

if [[ $(uname -sm) != "Linux x86_64" ]]; then
  echo "Install actionlint and gitleaks on PATH for your platform." >&2
  exit 1
fi

mkdir -p .tools
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

install_tool() {
  local repo=$1 version=$2 arch=$3 digest=$4
  local name=${repo##*/}
  local archive="${name}_${version}_linux_${arch}.tar.gz"
  curl -fsSL "https://github.com/$repo/releases/download/v$version/$archive" -o "$tmp/$archive"
  echo "$digest  $tmp/$archive" | sha256sum --check
  tar -xzf "$tmp/$archive" -C "$tmp" "$name"
  install -m 755 "$tmp/$name" ".tools/$name"
}

install_tool rhysd/actionlint 1.7.10 amd64 f4c76b71db5755a713e6055cbb0857ed07e103e028bda117817660ebadb4386f
install_tool gitleaks/gitleaks 8.28.0 x64 a65b5253807a68ac0cafa4414031fd740aeb55f54fb7e55f386acb52e6a840eb
