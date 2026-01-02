# Todo CLI

A simple, elegant command-line interface for managing your todo tasks. Built with Python and designed for quick, efficient task tracking.

![Python Version](https://img.shields.io/badge/python-3.13+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-phase_1-yellow.svg)

## 📋 Overview

Todo CLI is a console-based todo application that helps you manage tasks efficiently through an intuitive menu-driven interface. Perfect for developers and terminal enthusiasts who prefer keyboard-driven productivity tools.

### Key Features

- ✅ **Add Tasks** - Create tasks with titles and optional descriptions
- 📝 **View Tasks** - List all tasks with ID, title, and completion status
- ✏️ **Update Tasks** - Modify task titles and descriptions
- 🗑️ **Delete Tasks** - Remove tasks you no longer need
- ✅ **Toggle Status** - Mark tasks as pending or completed
- 🚀 **Fast & Lightweight** - All operations complete in under 1 second
- 💾 **In-Memory Storage** - Simple, fast data management (Phase 1 limitation)

## 🎯 Demo

```
==================================================
TODO CLI APPLICATION
==================================================
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete / Incomplete
0. Exit
==================================================

Select an option (0-5): 1

--- Add New Task ---
Enter task title: Learn Python
Enter task description (optional, press Enter to skip): Complete Python basics course

Success! Task added:
  ID: 1
  Title: Learn Python
  Description: Complete Python basics course
  Status: Pending
```

## 📦 Requirements

- **Python**: 3.13 or higher
- **UV Package Manager**: For dependency management (recommended)

## 🚀 Installation

### Option 1: Clone and Setup (Recommended)

```bash
# Clone the repository
git clone https://github.com/SabihMajid/todoproject.git
cd todoproject

# Install UV if you don't have it
# Visit: https://docs.astral.sh/uv/getting-started/installation/

# Install dependencies
uv sync
```

### Option 2: Manual Setup

```bash
# Clone the repository
git clone https://github.com/SabihMajid/todoproject.git
cd todoproject

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate

# Install package in editable mode
pip install -e .
```

## 💻 Usage

### Starting the Application

**Using UV (recommended)**:
```bash
uv run python -m todo_cli.main
```

**Using Python directly**:
```bash
# Make sure virtual environment is activated
python -m todo_cli.main
```

### Menu Options

| Option | Description |
|--------|-------------|
| **1** | Add a new task with title and optional description |
| **2** | View all tasks in a formatted list |
| **3** | Update task title and/or description |
| **4** | Delete a task permanently |
| **5** | Toggle task completion status |
| **0** | Exit application |

### Example Workflows

#### Adding a Task
```
1. Select option 1
2. Enter task title (required)
3. Enter description (optional, press Enter to skip)
4. Task created with unique ID and "Pending" status
```

#### Viewing Tasks
```
All Tasks
ID    Status      Title
----  ----------  -------------------------------
1     Pending     Learn Python
2     Completed   Write documentation
```

#### Updating a Task
```
1. Select option 3
2. Enter task ID to update
3. Enter new title (or leave empty to keep current)
4. Enter new description (or leave empty to keep current)
```

#### Deleting a Task
```
1. Select option 4
2. Enter task ID to delete
3. Task permanently removed from memory
```

#### Toggling Task Status
```
1. Select option 5
2. Enter task ID
3. Status toggles between Pending and Completed
```

## 🏗️ Project Structure

```
todoproject/
├── src/
│   └── todo_cli/
│       ├── __init__.py      # Package initialization
│       ├── main.py          # CLI application entry point
│       ├── models.py        # Task data model
│       └── services.py      # Task management logic
├── specs/                   # Feature specifications
│   └── 001-todo-cli/
│       ├── spec.md          # Feature specification
│       ├── plan.md          # Implementation plan
│       └── tasks.md         # Development tasks
├── history/                 # Prompt history and ADRs
├── .venv/                   # Virtual environment (created by UV)
├── pyproject.toml           # Project configuration
├── CLAUDE.md                # Development guidelines
└── README.md                # This file
```

## 🔧 Architecture

### Components

#### Data Model (`src/todo_cli/models.py`)
```python
@dataclass
class Task:
    id: int
    title: str
    description: Optional[str]
    completed: bool
```

#### Services (`src/todo_cli/services.py`)
- `TaskStore`: In-memory task management
  - `add_task()` - Create new task with validation
  - `get_all_tasks()` - Retrieve all tasks
  - `update_task()` - Update task details
  - `delete_task()` - Remove task
  - `toggle_task_status()` - Toggle completion status

#### CLI (`src/todo_cli/main.py`)
- `TodoCLI`: Command-line interface
  - Menu-driven navigation
  - Input validation
  - User-friendly prompts and error messages

## ⚠️ Current Limitations (Phase 1)

- **No Data Persistence**: Tasks are stored in memory only and are lost when the application exits
- **No User Authentication**: Single-user application
- **No Categories/Tags**: Tasks cannot be organized with tags or categories
- **No Search/Filter**: Cannot search or filter tasks
- **No Export**: Tasks cannot be exported to files

## 🗺️ Roadmap

### Phase 2 (Planned)
- [ ] File-based persistence (JSON/SQLite)
- [ ] Task categories and tags
- [ ] Search and filtering capabilities
- [ ] Priority levels for tasks
- [ ] Due dates and reminders

### Phase 3 (Future)
- [ ] Multi-user support
- [ ] Web interface
- [ ] Mobile app
- [ ] Cloud synchronization
- [ ] Task sharing and collaboration

## 🧪 Testing

Run the demo test file:

```bash
python test_demo.py
```

## 📊 Performance

All core operations meet the following performance targets:
- **Add Task**: < 0.1 seconds
- **View Tasks**: < 0.05 seconds
- **Update Task**: < 0.1 seconds
- **Delete Task**: < 0.1 seconds
- **Toggle Status**: < 0.1 seconds

## 🛠️ Development

### Setup Development Environment

```bash
# Clone repository
git clone https://github.com/SabihMajid/todoproject.git
cd todoproject

# Install UV
pip install uv

# Setup development environment
uv sync
```

### Running Tests

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=todo_cli
```

### Code Quality

The project follows:
- PEP 8 style guidelines
- Type hints for all functions
- Comprehensive docstrings
- Clean, modular architecture

## 📝 Error Handling

The application handles the following error cases gracefully:

- **Empty task titles**: Clear error message prompting for required input
- **Invalid task IDs**: User-friendly error when task doesn't exist
- **Non-numeric input**: Validates input type before processing
- **Invalid menu selections**: Clear guidance for valid choices
- **Empty updates**: Ensures at least one field is provided when updating

## 🤝 Contributing

This is a personal project. However, if you find issues or have suggestions:

1. Feel free to open an issue for bugs
2. Share your ideas for feature improvements
3. Fork the repository and submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👤 Author

**Sabih Majid**

- GitHub: [@SabihMajid](https://github.com/SabihMajid)
- Project: [Todo CLI](https://github.com/SabihMajid/todoproject)

## 🙏 Acknowledgments

- Built with Python 3.13
- Managed with UV package manager
- Designed using Spec-Driven Development (SDD)
- Follows clean architecture principles

## 📞 Support

For issues, questions, or suggestions:
- Open an issue on GitHub: [Issues](https://github.com/SabihMajid/todoproject/issues)
- Check the documentation in the `specs/` directory

## 🗺️ Changelog

### v0.1.0 (Current - Phase 1)
- ✅ Basic CRUD operations for tasks
- ✅ Menu-driven CLI interface
- ✅ In-memory task storage
- ✅ Input validation and error handling
- ✅ Task completion status toggle

---

**Note**: This is Phase 1 of the Todo CLI application. Future phases will add data persistence, advanced features, and enhanced user experience.
