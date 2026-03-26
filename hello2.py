#!/usr/bin/env python3
"""Second hello world test - testing the full workflow."""

import datetime

name = "nesint00"
now = datetime.datetime.now().strftime("%I:%M %p")

print(f"Hey {name}!")
print(f"This script was written by Claude and sent to your phone via GitHub.")
print(f"You're running it at {now} - the workflow is working!")
