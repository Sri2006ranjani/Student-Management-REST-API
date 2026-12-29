
# Student Management REST API using Flask and SQLite

## Project Overview
This project is a Python REST API developed using Flask and SQLite to manage student records. It supports CRUD operations, API key authentication and input validation.

## Features
- Add student records
- View all student records
- Update student information
- Delete student records
- API key authentication
- Input validation
- SQLite database storage
- REST API endpoints

## Technologies Used
- Python
- Flask
- SQLite
- Requests
- REST API
- JSON

## Project Structure

```text
Python_Application_Development/
│
├── app.py
├── database.py
├── test_all.py
├── test_auth.py
├── test_validation.py
├── students.db
├── requirements.txt
├── README.md
└── venv/
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Check API status |
| POST | /students | Add a student |
| GET | /students | View all students |
| PUT | /students/{id} | Update student |
| DELETE | /students/{id} | Delete student |

## Authentication

The API uses an API key for protected endpoints.

Header:
`X-API-Key: student123`

## Sample Student JSON

```json
{
  "name": "Sriranjani",
  "department": "ECE",
  "marks": 95
}
```

## Installation

1. Create and activate a virtual environment.
2. Install the required packages:

```bash
pip install -r requirements.txt
```

3. Create the database:

```bash
python database.py
```

4. Start the Flask application:

```bash
python app.py
```

## Testing

Keep the Flask server running and open another terminal.

Run the consolidated test file:

```bash
python test_all.py
```

The tests check API status, authentication, CRUD operations and input validation.

## Conclusion

This project demonstrates the development of a Python REST API using Flask and SQLite, including CRUD operations, authentication, validation and endpoint testing.
