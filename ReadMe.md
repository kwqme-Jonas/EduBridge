# **Quiz Game System Documentation**

## **Table of Contents**
1. [Introduction](#introduction)
2. [Technologies Used](#technologies-used)
3. [Installation](#installation)
4. [Running the Application](#running-the-application)


## **Introduction**

This E-LearngStem Platform is a Django-based web application designed for interactive learning with a competitive edge. The system has two types of users: admins and students. Admins can create topics, set quizzes, and manage questions. Students can sign up, take quizzes, score points, earn badges, and view their rankings. Quizzes are categorized by difficulty, and users must complete easier levels before unlocking harder ones.


## **Technologies Used**

- **Backend**: Django, Django REST Framework
- **Frontend**: HTML, CSS, Bootstrap, JavaScript
- **Database**: SQLite
- **Authentication**: Django’s built-in authentication system
- **Version Control**: Git


## **Installation**

### Prerequisites

- Python 3.8 or higher
- Django 4.0 or higher
- Git

### Steps to Install

1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-repo/E-learningStem.git
   cd E-learningStem
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv quiz_env
   ```

3. **Activate the virtual environment**:
   - On Windows:
     ```bash
     quiz_env\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source quiz_env/bin/activate
     ```

4. **Install the dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Run migrations**:
   ```bash
   python manage.py migrate
   ```
6. **Setup Badges**:
   ```bash
   python manage.py setup_badges
   ```

6. **Create a admin user**:
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

8. **Access the application**:
   `http://127.0.0.1:8000/`


