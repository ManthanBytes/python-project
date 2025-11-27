# To-Do List Application

This is a simple To-Do list application built using Python and Tkinter. The application allows users to create, manage, and track their tasks through a graphical user interface.

## Features

- Add new tasks
- Mark tasks as completed
- View the list of tasks
- Simple and intuitive GUI

## Project Structure

```
todo-list-app
├── src
│   ├── main.py          # Entry point of the application
│   ├── gui              # Contains GUI related files
│   │   ├── __init__.py  # Marks the gui directory as a package
│   │   └── window.py    # Main application window
│   ├── models           # Contains data models
│   │   ├── __init__.py  # Marks the models directory as a package
│   │   └── task.py      # Task model
│   └── utils            # Contains utility functions
│       ├── __init__.py  # Marks the utils directory as a package
│       └── storage.py    # Functions to save and load tasks
├── requirements.txt      # Project dependencies
└── README.md             # Project documentation
```

## Requirements

To run this application, you need to have Python installed along with the following dependencies:

- tkinter

You can install the required packages using the following command:

```
pip install -r requirements.txt
```

## Running the Application

To start the application, run the following command in your terminal:

```
python src/main.py
```

## Contributing

Feel free to fork the repository and submit pull requests for any improvements or features you would like to add.