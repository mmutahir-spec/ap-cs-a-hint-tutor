# AP CS A Hint Tutor

AP CS A Hint Tutor is an educational application designed to help students analyze and solve Java programming problems while developing independent problem-solving skills.

## Overview

I developed this application to help AP Computer Science A students understand and debug programming errors rather than simply providing them with the correct solution.

Students can submit Java code along with a programming question or error. The application analyzes their submission and provides three levels of progressive hints to guide them toward solving the problem independently.

The goal is to encourage critical thinking, debugging, and independent learning.

## Features

- **Java Code Submission:** Students can enter Java code and describe the programming issue they are experiencing.
- **Progressive Hints:** Provides three levels of increasingly detailed guidance.
- **Rule-Based Hint Generation:** Uses Python logic to recognize programming concepts, including arrays, loops, conditionals, methods, and String comparisons.
- **Basic Code Validation:** Checks for mismatched opening and closing braces and parentheses.
- **Session History:** Stores previous tutoring sessions using SQLite.
- **Frontend and Backend Integration:** Connects the React frontend to the FastAPI backend through REST API requests.

## Technologies Used

- **Python:** Backend logic and hint generation.
- **FastAPI:** REST API development.
- **React:** Frontend user interface.
- **JavaScript:** Frontend functionality.
- **Vite:** Frontend development environment.
- **SQLite:** Database and session storage.
- **Git and GitHub:** Version control and project management.

## Application Workflow

1. Students enter Java code and a programming question through the React frontend.
2. The frontend sends an HTTP POST request to the FastAPI backend.
3. The Python backend analyzes the submission and generates an appropriate hint.
4. The backend returns the hint in JSON format.
5. The frontend displays the hint to the student.
6. The tutoring session is stored in the SQLite database.

## Running Locally

### Prerequisites

The following tools are required:

- Python 3.10 or newer
- Node.js and npm
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/mmutahir-spec/ap-cs-a-hint-tutor.git
cd ap-cs-a-hint-tutor
```

### 2. Set Up the Backend

Navigate to the backend directory:

```bash
cd backend
```

Create a Python virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Start the backend server:

```bash
uvicorn app.main:app --reload
```

The backend runs at:

http://localhost:8000

API documentation is available at:

http://localhost:8000/docs

### 3. Set Up the Frontend

Open a second terminal and navigate to the frontend directory from the project root:

```bash
cd frontend
```

Install the dependencies:

```bash
npm install
```

Start the frontend development server:

```bash
npm run dev
```

The application can then be accessed at:

http://localhost:5173

## Future Improvements

- Integrate an AI model to generate more personalized and context-aware hints based on students' Java code.
- Improve programming error detection and debugging recommendations.
- Implement automated testing for the backend and frontend.
- Deploy the application online so students can access it through a web browser.

## Motivation

My interest in both computer science and education inspired me to develop this project. As an AP Computer Science A teacher, I wanted to create a practical tool that helps students understand their programming mistakes, strengthen their problem-solving abilities, and become more independent programmers.
