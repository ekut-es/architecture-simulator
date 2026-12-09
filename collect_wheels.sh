#!/bin/bash

# Collects archsim and its dependencies as pure python wheels in
# dist/pyodide-packages, from where the webgui loads them into pyodide.
# The dependencies are pinned with hashes in webgui/requirements.txt,
# regenerate it after changing the dependencies in pyproject.toml:
#   pip-compile --generate-hashes --strip-extras --output-file=webgui/requirements.txt pyproject.toml

# exit on error
set -e
cd "$(dirname "$0")"

# the major version of pyodide is the python version it runs, e.g. 314.0.8 -> 3.14
python_version=$(python -c '
import json
version = json.load(open("package-lock.json"))["packages"]["node_modules/pyodide"]["version"]
major = version.split(".")[0]
print(major[0] + "." + major[1:])
')

rm -rf dist/pyodide-packages
python -m pip wheel --no-deps --wheel-dir dist/pyodide-packages .
python -m pip download --require-hashes --no-deps --only-binary=:all: --platform any \
    --python-version "$python_version" --dest dist/pyodide-packages -r webgui/requirements.txt
