
# Server Report

## Project Overview

Server Report is a Python automation project that
analyses server inventory data stored in a JSON file.

It identifies running and stopped servers, detects servers
without owner tags, flags servers with CPU usage of 80% or
higher, and exports flagged servers into a CSV report.

## Technologies Used

- Python 3
- JSON
- CSV
- Functions
- Loops and conditionals
- Exception handling

## Project Files

- inventory.py - Main Python script.
- servers.json - Sample server inventory.
- report.csv - Generated report of high CPU servers.

## How to Run

Make sure Python 3.10 or newer is installed.

Run the following command in the project folder:

python inventory.py

## Expected Results

- Total servers: 7
- Running servers: 5
- Stopped servers: 2
- Servers missing owner tags: web-03, cache-01
- High CPU servers: web-01, cache-01

The program generates report.csv automatically.

## Author

Nelson Delight
