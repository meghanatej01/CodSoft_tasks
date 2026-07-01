# 📋 MyTasks - Modern To-Do List Application

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![CustomTkinter](https://img.shields.io/badge/CustomTkinter-5.2.0-purple.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg)

> A feature-rich, modern, and colorful To-Do List application built with Python and CustomTkinter.

## 📸 Screenshots

<div align="center">
  <img src="https://via.placeholder.com/800x400/1a1a1a/ffffff?text=MyTasks+Dark+Mode" alt="Dark Mode" width="80%">
  <br>
  <em>Dark Mode</em>
  <br><br>
  <img src="https://via.placeholder.com/800x400/f5f5f5/333333?text=MyTasks+Light+Mode" alt="Light Mode" width="80%">
  <br>
  <em>Light Mode</em>
  <br><br>
  <img src="https://via.placeholder.com/800x400/1a1a1a/ffffff?text=Add+Task+Dialog" alt="Add Task" width="80%">
  <br>
  <em>Add Task Dialog</em>
  <br><br>
  <img src="https://via.placeholder.com/800x400/1a1a1a/ffffff?text=Statistics+and+Progress" alt="Statistics" width="80%">
  <br>
  <em>Statistics & Progress Tracking</em>
</div>

## ✨ Features

### 📝 Task Management
- ✅ Create, Edit, Delete tasks
- ✅ Mark tasks as Complete/Incomplete
- ✅ Subtasks support for complex tasks
- ✅ Tags for better organization
- ✅ Priority levels (Low, Medium, High, Urgent)
- ✅ Categories (Personal, Work, Study, Health, Finance, Shopping, Other)

### 🎨 Modern UI
- 🌗 Dark/Light theme toggle
- 🎯 Color-coded priority indicators
- 📊 Category-based color coding
- 📱 Responsive design
- 🔄 List/Grid view toggle

### 🔍 Smart Features
- 🔎 Real-time search functionality
- 🎯 Filter by status (All, Pending, Completed, Urgent)
- 📊 Sort by (Date, Priority, Title, Due Date)
- 📈 Progress tracking with statistics
- ⏰ Reminders with desktop notifications

### ⌨️ Keyboard Shortcuts
| Shortcut | Action |
|----------|--------|
| `Ctrl+N` | Add New Task |
| `Ctrl+F` | Focus Search Bar |
| `Ctrl+R` | Refresh Task List |
| `Ctrl+Q` | Quit Application |

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/mytasks.git
cd mytasks

Install dependencies

bash
pip install -r requirements.txt
Run the application

bash
python mytasks.py
Dependencies
txt
customtkinter>=5.2.0
plyer>=2.0.0
Pillow>=9.0.0
📱 How to Use
Adding a Task
Click "Add New Task" button or press Ctrl+N

Fill in the details:

Title (required)

Description (optional)

Priority (Low/Medium/High/Urgent)

Category (Personal/Work/Study/etc.)

Due Date (YYYY-MM-DD)

Reminder (YYYY-MM-DD HH:MM)

Tags (comma separated)

Subtasks (one per line)

Click "Save Task"

Managing Tasks
✅ Complete/Incomplete: Click ✓/↻ button on task card

✏️ Edit: Click ✎ button to modify a task

🗑️ Delete: Click 🗑 button (confirmation required)

Filtering & Searching
🔍 Search: Type in the search bar

📊 Filter: Use dropdown to filter by status

📈 Sort: Use dropdown to reorder tasks

📂 Category: Click category buttons in sidebar

View Options
📋 List View: Tasks displayed as a list

📊 Grid View: Tasks displayed in a grid (2 columns)

🏗️ Project Structure
text
mytasks/
├── 📁 mytasks.py          # Main application file
├── 📁 tasks.json          # Task data storage (auto-generated)
├── 📁 requirements.txt    # Python dependencies
├── 📁 README.md          # Project documentation
├── 📁 LICENSE            # MIT License
└── 📁 .gitignore         # Git ignore file
🛠️ Technology Stack
Technology	Purpose
Python 3.8+	Core programming language
CustomTkinter	Modern GUI framework
JSON	Data persistence
Plyer	Desktop notifications
Threading	Background task processing
🎯 Features Showcase
Priority Levels
Priority	Color	Description
🟢 Low	Green	Optional tasks
🟡 Medium	Orange	Important but not urgent
🔴 High	Red	Important and urgent
🔴🔴 Urgent	Dark Red	Critical tasks
Categories
Category	Color	Use Case
Personal	🟢 Green	Personal tasks and errands
Work	🔵 Blue	Professional tasks
Study	🟣 Purple	Educational tasks
Health	🟠 Orange	Health and fitness
Finance	🟡 Yellow	Financial tasks
Shopping	🔴 Pink	Shopping lists
Other	⚪ Gray	Miscellaneous
📊 Statistics Dashboard
The sidebar displays real-time statistics:

📊 Total tasks

✅ Completed tasks

⏳ Pending tasks

🔴 Urgent tasks

📈 Progress percentage with visual bar

🔧 Development
Running in Development Mode
bash
python mytasks.py
Building Executable (Optional)
bash
# Install PyInstaller
pip install pyinstaller

# Create standalone executable
pyinstaller --onefile --windowed --name MyTasks mytasks.py
Code Structure
python
# Main classes
class TodoItem:        # Task data model
    - to_dict()        # Convert to dictionary
    - from_dict()      # Create from dictionary
    - mark_completed() # Mark task as done
    - get_priority_color() # Get priority color

class MyTasksApp:      # Main application
    - setup_ui()       # Setup the user interface
    - add_task()       # Add task functionality
    - edit_task()      # Edit task functionality
    - delete_task()    # Delete task functionality
    - save_tasks()     # Save to JSON
    - load_tasks()     # Load from JSON
    - refresh_task_list() # Refresh display
    - update_stats()   # Update statistics
🤝 Contributing
Contributions are welcome! Here's how you can help:

🍴 Fork the repository

🌿 Create your feature branch (git checkout -b feature/AmazingFeature)

💾 Commit your changes (git commit -m 'Add some AmazingFeature')

📤 Push to the branch (git push origin feature/AmazingFeature)

🔀 Open a Pull Request

Guidelines
Follow PEP 8 style guide

Write clear commit messages

Update documentation if needed

Test your changes before submitting

📝 License
This project is licensed under the MIT License - see the LICENSE file for details.

🙏 Acknowledgments
CustomTkinter - Modern GUI library

Plyer - Cross-platform notifications

CodSoft - Internship opportunity

📞 Contact
Developer: Meghana tej boyina

Email: bmeghanatej@email.com


🌟 Support
If you found this project helpful, please give it a ⭐️ on GitHub!

🗺️ Roadmap
Planned Features
Cloud sync support

Export/Import (CSV, PDF)

Recurring tasks

File attachments

Task dependencies

Time tracking

Mobile app version

Team collaboration

Known Issues
No known issues at this time