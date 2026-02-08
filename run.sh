#!/bin/bash

# install uv if not already installed
pip install uv --quiet

# create venv only if it doesn't exist
if [ ! -d "cyberprotect_env" ]; then
    echo "Creating new environment with uv..."
    uv venv cyberprotect_env
fi

# activate venv (for windows only)
source cyberprotect_env/Scripts/activate
# if you are using unix/macOS, use the following line instead
# source cyberprotect_env/bin/activate

# sync requirements
uv pip install --only-binary=:all: -r requirements.txt

# create a directory to store the results
if [ ! -d "results" ]; then
    mkdir results
    echo "Created results directory."
fi

# run the pipeline
cd src
python main.py