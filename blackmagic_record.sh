#!/bin/bash

# Virtual environment activation
source venv/bin/activate

# Python script call
python3 blackmagic_record.py "$@"

# Disable variables definition to be exported