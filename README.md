# Multi-DB Platform

This project demonstrates a full-stack Python application using multiple databases:

- **PostgreSQL**: User data
- **MongoDB**: User profiles
- **Redis**: Session caching
- **ScyllaDB**: Event logging

## Project Structure
app/ ├─ config.py ├─ main.py ├─ db/ ├─ models/ ├─ routers/ └─ services/ tests/ ├─ test_user.py └─ test_connections.py .env requirements.txt

## Setup

1. Create a virtual environment:

```bash
python -m venv venv

2. Install dependencies

3. Configure .env with your database credentials.

Usage
Run tests:

python test_user.py
python test_connections.py

Start the main app:

python app/main.py

Notes
Ensure all databases are running before executing the scripts.
.gitignore excludes cache files, .env, and dumps.