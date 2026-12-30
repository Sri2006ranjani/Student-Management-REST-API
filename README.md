# Student Management System Using Python, Flask and SQLite

## 1. Project Overview

The Student Management System is a web-based Python application developed using Flask, SQLite, HTML, CSS and JavaScript.

It provides a simple and user-friendly interface to manage student records. Users can add, view, update and delete student information through a web dashboard.

The application also provides REST API endpoints, API key authentication, input validation, exception handling and application logging.

## 2. Key Features

- Add new student records
- View all student records
- Update existing student information
- Delete student records
- Interactive web-based dashboard
- REST API development using Flask
- API key authentication
- Input validation and error handling
- SQLite database integration
- Application logging
- Automated API testing

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Web framework and REST API |
| SQLite | Database management |
| HTML | Website structure |
| CSS | Website styling |
| JavaScript | Frontend functionality |
| Requests | API testing |
| Git and GitHub | Version control |

## 4. Project Architecture

The application follows a simple client-server architecture.

1. Frontend: HTML, CSS and JavaScript provide the student management dashboard.
2. Backend: Flask handles application routes, API requests and business logic.
3. Database: SQLite stores student information.
4. Authentication: API key authentication protects student management endpoints.
5. Logging: Application events and errors are recorded in a log file.

## 5. Project Folder Structure

```text
Python_Application_Development/
│
├── app.py
├── config.py
├── database.py
├── logger.py
├── requirements.txt
├── README.md
├── students.db
│
├── logs/
│   └── app.log
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   └── js/
│       └── script.js
│
├── tests/
│   ├── test_all.py
│   ├── test_api.py
│   ├── test_auth.py
│   ├── test_delete.py
│   ├── test_get.py
│   ├── test_update.py
│   └── test_validation.py
│
└── .gitignore
```

## 6. Database Schema

Database name: `students.db`

Table name: `students`

| Column | Data Type | Description |
|---|---|---|
| id | INTEGER | Primary key, auto-increment |
| name | TEXT | Student name |
| department | TEXT | Student department |
| marks | REAL | Student marks |

## 7. API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| GET | `/dashboard` | Open student dashboard |
| POST | `/students` | Add a student |
| GET | `/students` | Retrieve student records |
| PUT | `/students/<id>` | Update student information |
| DELETE | `/students/<id>` | Delete a student |

## 8. Authentication

The application uses API key authentication for protected student endpoints.

Required HTTP header:

`X-API-Key: student123`

The default key is intended for local development and demonstration. A secure environment variable should be configured for deployment.

## 9. Installation and Setup

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the project folder

```bash
cd Python_Application_Development
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Initialize the database

```bash
python database.py
```

### Step 7: Start the application

```bash
python app.py
```

### Step 8: Open the dashboard

Visit:

`http://127.0.0.1:5000/dashboard`

Enter the configured API key and click Load Students to retrieve student records.

## 10. Automated Testing

Run the consolidated test script from the project root:

```bash
python tests/test_all.py
```

The automated tests verify:

- API availability
- Authentication
- Adding student records
- Retrieving student records
- Updating student records
- Deleting student records
- Input validation

The application was tested successfully, with the expected HTTP responses returned by the test cases.

## 11. Exception Handling and Logging

The application uses exception handling to manage database errors and unexpected failures.

Application logs are maintained in:

`logs/app.log`

Logging helps track application activity, errors and debugging information.

## 12. Conclusion

The Student Management System demonstrates practical Python application development using Flask, SQLite and frontend web technologies.

It integrates REST API development, database operations, authentication, validation, logging and automated testing into one web-based application.

The project provides practical experience in developing and managing a complete Python web application.