# Interview Tracker API

A backend API that helps job seekers keep track of interviews across multiple applications.

**Status:** Setup in progress. The Flask app structure and configuration are in place, and the interview endpoints are coming next.

## Setup

These steps are for macOS and were tested with Python 3.14.

1. Clone the repo and go into the folder:

   ```bash
   git clone https://github.com/cedarandcodestudio-commits/backend-project.git
   cd backend-project
   ```

2. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Create your own `.env` file from the example:

   ```bash
   cp .env.example .env
   ```

   Then open `.env` and replace `JWT_SECRET` with your own value.

5. Start the app:

   ```bash
   python -m flask --app app run
   ```

6. The Flask development server should now be running in your terminal. Open http://127.0.0.1:5000 and you should see `ok`.

## Environment variables

The app reads its settings from a `.env` file in the project root. Copy `.env.example` to `.env`, then change the values as needed:

- `JWT_SECRET=changeme`: the secret key for signing login tokens. Replace it with a long, random value.
- `DATABASE_URL=sqlite:///dev.db`: the database address. Development uses this local SQLite file by default, but production requires you to set your own.

**Never commit your real `.env` file.** It's listed in `.gitignore` because it holds your secrets. Only `.env.example` belongs in the repo.

## Database & migrations

In development, the app uses SQLite, a database stored in a single file. With the default `DATABASE_URL=sqlite:///dev.db`, that file will be `instance/dev.db`. The `instance/` folder is ignored by Git, so your local data stays on your computer.

**There are no migrations yet, so you don't need to run any database commands after cloning.** The app has no models or tables at this stage, and `instance/dev.db` won't be created until it does.

Flask-Migrate is already installed and connected. Once the first migration is added, this section will list the command to run.
