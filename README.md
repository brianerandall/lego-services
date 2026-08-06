# lego-services
This is a REST API created using FastAPI,  It will allow a user to search a database for lego parts, sets and more.

# After pulling down the project

1. Setup a virtual environment for development:
  - `python3 -m venv venv` \
  - `source venv/bin/activate  (On Windows use: venv\Scripts\activate)`

2. Install the dependencies:
  - `pip install -r requirements.txt`

3. Install sqlite:
  - `sudo apt install sqlite3`

4. Setup the data using migrations:
  - `alembic upgrade head`
