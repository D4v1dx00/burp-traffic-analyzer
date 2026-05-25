# Burp Traffic Analyzer

A simple Python CLI tool for parsing raw HTTP traffic from a text file. This project was created to practice Python basics, HTTP parsing and simple web security-oriented analysis

## Features

- load HTTP traffic from a file
- separate requests and responses
- show request methods and paths
- show response status codes
- display unique HTTP methods and status codes
- detect `Cookie` headers in requests
- detect `Set-Cookie` headers in responses

## Requirements

- Python 3.10+

## How to run

```bash
python main.py
```

### Example:
```
Input file path: sample_burp_input.txt
```

