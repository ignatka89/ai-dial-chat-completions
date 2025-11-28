#!/bin/bash
# Run the application using the virtual environment Python

cd "$(dirname "$0")"
.venv/bin/python -m task.app

