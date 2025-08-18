# To-Do List Project

A simple To-Do List application I am building with Python and Flask.

### About This Project

I created this project to learn the fundamentals of web development with Python. This is my starting point for understanding how to build a basic web application, manage data, and handle user input.

### Folders

To-Do-project/
├── app/
│   ├── __init__.py          # Where you initialize the Flask app and register blueprints
│   ├── routes.py            # For website pages (like serving index.html)
│   ├── api/                 # <--- New folder for your API
│   │   ├── __init__.py      # Defines the API blueprint
│   │   └── routes.py        # Contains all your API endpoint logic (e.g., /api/tasks)
│   ├── static/
│   │   └── css/
│   │       └── style.css
│   └── templates/
│       └── index.html
├── run.py                     # Script to run the application
├── requirements.txt
└── README.md

