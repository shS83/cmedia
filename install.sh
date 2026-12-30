#!/usr/bin/env bash
# Install the selected source tree without rewriting it.
set -Eeuo pipefail

fail() { printf 'Virhe: %s\n' "$*" >&2; exit 1; }
command -v uv >/dev/null || fail 'uv puuttuu'
script_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
project=${1:-}
if [[ -z $project ]]; then
    if [[ -f "$script_dir/src/cmedia/app.py" ]]; then
        project=$script_dir
    elif [[ -f ./src/cmedia/app.py ]]; then
        project=$PWD
    else
        project=$(mktemp -d -t cmedia-install-XXXXXXXX)
        trap 'rm -rf -- "$project"' EXIT
        git clone --quiet --depth=1 --branch root https://github.com/shS83/cmedia.git "$project"
    fi
fi
project=$(realpath -e -- "$project")
[[ -f "$project/src/cmedia/app.py" && -f "$project/pyproject.toml" ]] || fail 'Anna cmedia-projektin juurihakemisto.'
bin="$HOME/.local/bin"
mkdir -p "$bin"
printf 'Asennetaan Cmedia hakemistosta %s\n' "$project"
UV_TOOL_BIN_DIR="$bin" uv tool install --force --reinstall-package cmedia "$project"
[[ -x "$bin/cmedia" ]] || fail 'Käynnistin puuttuu asennuksen jälkeen.'
"$bin/cmedia" --help >/dev/null || fail 'Asennettu Cmedia ei käynnisty.'
if "$bin/cmedia" --version 2>/dev/null; then
    printf 'Käynnistin: %s/cmedia\n' "$bin"
else
    printf 'Asennettu vanhempi Cmedia ilman --version-valintaa: %s/cmedia\n' "$bin"
fi
if [[ $(type -P cmedia || true) != "$bin/cmedia" ]]; then
    printf 'Lisää PATHin alkuun: export PATH="$HOME/.local/bin:$PATH"\n'
fi
