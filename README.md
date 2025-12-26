# Task Manager CLI - GitHub Copilot Tutorials

A command-line task management application built progressively to demonstrate GitHub Copilot's capabilities in accelerating Python development from basic scripting to production-ready code with OOP, persistence, and security features.

## 🎯 Project Overview

This project showcases the evolution of a simple CLI application through three progressive lessons, each adding complexity and professional features using GitHub Copilot assistance.

## 📊 Learning Evidence

| Lesson | Copilot Time | Feature |
|--------|-------------|---------|
| 1 | 2 min | Basic CLI |
| 2 | 4 min | OOP CRUD |
| 3 | 5 min | JSON+Security |

**Total Development Time with Copilot: ~11 minutes**

### Demo Screenshot

![Task Manager Demo](evidence/task-manager-demo.png)
*Task Manager CLI application in action*

---

## 🚀 Features

### Lesson 1: Basic CLI Implementation
- ✅ Menu-driven interface (1-5 options)
- ✅ List tasks with completion status
- ✅ Add new tasks
- ✅ Mark tasks as completed
- ✅ Delete tasks
- ✅ Pre-loaded with 3 example tasks

### Lesson 2: Object-Oriented Design
- ✅ `Task` class with auto-incrementing IDs
- ✅ DateTime timestamps for task creation
- ✅ `TaskManager` class for CRUD operations
- ✅ Error handling with try/except blocks
- ✅ ID-based task operations (instead of index-based)

### Lesson 3: Persistence & Security
- ✅ JSON file persistence for tasks
- ✅ Auto-save after every operation
- ✅ Auto-load on application startup
- ✅ Input validation with regex patterns
- ✅ Filename sanitization (path traversal protection)
- ✅ Logging with timestamps and severity levels

---

## 📁 Project Structure

```
task-manager/
│
├── task_manager.py    # Core classes (Task, TaskManager)
├── utils.py           # Utility functions (JSON, validation, security)
├── main.py            # Application entry point with logging
├── tasks.json         # Persistent task storage (auto-generated)
├── README.md          # This file
└── evidence/          # Screenshots and demo evidence
    └── task-manager-demo.png
```

---

## 🛠️ Installation & Usage

### Prerequisites
- Python 3.7+
- No external dependencies (uses only standard library)

### Running the Application

```bash
# Clone or download the project
cd task-manager

# Run the application
python task_manager.py
```

### Main Menu Options

```
========================================
       TASK MANAGER
========================================
1) List tasks
2) Add new task
3) Mark task as completed
4) Delete task
5) Exit
========================================
```

---

## 💡 Prompts Used with GitHub Copilot

### Lesson 1: Basic CLI
```
Create a simple Python CLI application for task management. Display a numbered menu with 5 options:
1) List tasks
2) Add new task  
3) Mark task as completed
4) Delete task
5) Exit
```

**Follow-up refinement:**
```
Include 3 hardcoded example tasks. Use only input() and print(). 
Make a while loop until user selects 5. Keep tasks in a simple list of strings.
```

### Lesson 2: Object-Oriented Programming
```
Create two OOP classes for Task Manager:

class Task:
- id (int, unique auto-increment)
- description (str)
- completed (bool, default False) 
- created_at (datetime)

class TaskManager:
- tasks (list of Task)
- next_id (int)
- Methods: add_task(description), list_tasks(), complete_task(task_id), 
  delete_task(task_id), get_task_by_id(task_id)

Use datetime for timestamps. Return None if ID doesn't exist. 
Include basic error handling with try/except.
```

### Lesson 3: Persistence & Security
```
Create utils.py module with:
1. save_to_json(task_manager, filename="tasks.json") - save all tasks to JSON
2. load_from_json(filename="tasks.json") - return populated TaskManager or empty
3. validate_id(input_str) - regex to validate only positive integers
4. sanitize_filename(filename) - prevent path traversal (block ../ and directories)

Use native json module. Handle KeyError/ValueError. Serialize datetime as ISO string.
```

**Integration prompt:**
```
In main.py:
1. Load tasks from JSON on startup (or create empty)
2. Save to JSON after every add/complete/delete
3. Validate IDs with validate_id() before any operation
4. Use sanitize_filename("tasks.json")
5. Add basic logging: logging.info("Task added ID: X")
```

---

## 🔒 Security Features

1. **Path Traversal Prevention**: Filename sanitization blocks `../` patterns and directory separators
2. **Input Validation**: Regex-based validation for task IDs (positive integers only)
3. **Exception Handling**: Comprehensive try/except blocks for file I/O and JSON operations
4. **Encoding Safety**: UTF-8 encoding for JSON file operations

---

## 📈 Key Learnings

### Copilot Efficiency Gains
- **Code Generation Speed**: ~11 minutes for complete application vs. estimated 45-60 minutes manual coding
- **Best Practice Implementation**: Copilot suggested proper error handling and security patterns
- **Documentation**: Generated docstrings and comments automatically

### Development Patterns Learned
1. Progressive refinement: Start simple, add complexity incrementally
2. Separation of concerns: Classes, utilities, and main logic in separate files
3. Defensive programming: Input validation and sanitization before processing
4. Persistence patterns: Clean serialization/deserialization with datetime handling

---

## 🎓 Skills Demonstrated

- ✅ Python fundamentals (loops, conditionals, functions)
- ✅ Object-Oriented Programming (classes, methods, encapsulation)
- ✅ File I/O and JSON serialization
- ✅ Regular expressions for validation
- ✅ Security best practices (input sanitization)
- ✅ Logging and debugging
- ✅ Error handling and exception management
- ✅ DateTime manipulation
- ✅ GitHub Copilot prompt engineering

---

## 📝 License

This project is created for educational purposes as part of GitHub Copilot learning tutorials.

---

## 👤 Author

**Your Name**
- GitHub: [@Jhairki]
- LinkedIn: [\[linkedin.com/in/yourprofile\]](https://www.linkedin.com/in/jhairki/)

---

## 🙏 Acknowledgments

- Built with **GitHub Copilot** assistance
- Part of Visual Studio Code tutorials
- Created: December 26, 2025
