# lego-services

## Motivation

This is a REST API created using FastAPI.  It will allow a user to search a database for lego parts, sets and more.  I created it as a way to support the web app I made to track the sets and pieces I've accumulated over the years.  I thought others may find it useful as well.

## Quick Start

1. Navigate to localhost to start sending REST requests to the service.

## Usage

1. Setup a virtual environment for development:

- `python3 -m venv venv` \
- `source venv/bin/activate  (On Windows use: venv\Scripts\activate)`

2. Install the dependencies:

- `pip install -r requirements.txt`

3. Install sqlite:
  
- `sudo apt install sqlite3`

4. Setup the data using migrations:

- `alembic upgrade head`

5. Run the API locally:

The application is exposed from the package entrypoint at `app.main:app`, so start it with:

- `uvicorn app.main:app --reload`

This means the FastAPI app object is defined in `app/main.py` and imported as the `app` module within the `app` package.

## Contributing

If you would like to contribute to this project, let me know!

