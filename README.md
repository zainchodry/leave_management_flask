# Leave Management System

## Project Description

The Leave Management System is a web application built using Flask. It allows employees to apply for leaves and managers to review and approve or reject leave requests. The system provides role-based access control, ensuring that employees and managers have distinct functionalities.

## Features

- User registration and login.
- Role-based access control (Employee and Manager roles).
- Employees can apply for leaves and view their leave history.
- Managers can view, approve, or reject leave requests.
- Dashboard for quick insights.

## Technologies Used

- Python
- Flask
- Flask-WTF
- Flask-SQLAlchemy
- Flask-Login
- SQLite (as the database)

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- Virtual environment (optional but recommended)

### Installation

1. Clone the repository:

   ```bash
   git leave_management_flask.git
   cd leave_management_flask
   ```

2. Create and activate a virtual environment:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Set up the database:

   ```bash
   flask db init
   flask db migrate -m "Initial migration."
   flask db upgrade
   ```

5. Run the application:

   ```bash
   flask run
   ```

6. Open your browser and navigate to `http://127.0.0.1:5000`.

## Usage

- Register as a new user and log in.
- Employees can apply for leaves and view their leave history.
- Managers can view all leave requests and approve or reject them.
- Use the dashboard for quick insights into pending leave requests.

## Folder Structure

- `app/`: Contains the main application code.
  - `routes/`: Contains route definitions for authentication and main functionalities.
  - `models.py`: Defines the database models.
  - `forms.py`: Contains form definitions using Flask-WTF.
  - `extenshions.py`: Initializes Flask extensions.
- `config.py`: Configuration file for the application.
- `run.py`: Entry point to run the application.

## Contribution Guidelines

1. Fork the repository.
2. Create a new branch for your feature or bug fix:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. Commit your changes:
   ```bash
   git commit -m "Add your message here"
   ```
4. Push to your branch:
   ```bash
   git push origin feature/your-feature-name
   ```
5. Create a pull request.

## License

This project is licensed under the MIT License. See the LICENSE file for details.

## Acknowledgments

- Flask documentation
- Open-source libraries used in this project
