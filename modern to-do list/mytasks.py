import customtkinter as ctk
from tkinter import messagebox
import json
import os
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import threading
import time
from plyer import notification

# Set appearance mode and default color theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class TodoItem:
    """Task item class with enhanced properties"""
    
    def __init__(self, title: str, description: str = "", priority: str = "medium", 
                 due_date: Optional[str] = None, category: str = "Personal", 
                 tags: List[str] = None, reminder: Optional[str] = None,
                 subtasks: List[Dict] = None):
        self.id = datetime.now().timestamp()
        self.title = title
        self.description = description
        self.priority = priority
        self.due_date = due_date
        self.category = category
        self.tags = tags or []
        self.reminder = reminder
        self.subtasks = subtasks or []
        self.completed = False
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.completed_at = None
        self.notes = ""
        self.attachments = []

    def to_dict(self) -> Dict:
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "priority": self.priority,
            "due_date": self.due_date,
            "category": self.category,
            "tags": self.tags,
            "reminder": self.reminder,
            "subtasks": self.subtasks,
            "completed": self.completed,
            "created_at": self.created_at,
            "completed_at": self.completed_at,
            "notes": self.notes,
            "attachments": self.attachments
        }

    @classmethod
    def from_dict(cls, data: Dict) -> 'TodoItem':
        item = cls(
            data["title"], 
            data.get("description", ""),
            data.get("priority", "medium"),
            data.get("due_date"),
            data.get("category", "Personal"),
            data.get("tags", []),
            data.get("reminder"),
            data.get("subtasks", [])
        )
        item.id = data["id"]
        item.completed = data["completed"]
        item.created_at = data["created_at"]
        item.completed_at = data.get("completed_at")
        item.notes = data.get("notes", "")
        item.attachments = data.get("attachments", [])
        return item

    def mark_completed(self):
        self.completed = True
        self.completed_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def mark_incomplete(self):
        self.completed = False
        self.completed_at = None

    def add_subtask(self, subtask_title: str) -> Dict:
        subtask = {
            "id": datetime.now().timestamp(),
            "title": subtask_title,
            "completed": False
        }
        self.subtasks.append(subtask)
        return subtask

    def get_priority_color(self) -> str:
        colors = {
            "low": "#4CAF50",
            "medium": "#FFA726",
            "high": "#EF5350",
            "urgent": "#D32F2F"
        }
        return colors.get(self.priority, "#757575")

    def get_status_emoji(self) -> str:
        return "✅" if self.completed else "⏳"


class MyTasksApp(ctk.CTk):
    """Main application class with modern UI"""
    
    def __init__(self):
        super().__init__()
        
        # Configure window
        self.title("📋 MyTasks - Modern To-Do List")
        self.geometry("1300x750")
        self.minsize(1100, 650)
        
        # Data
        self.filename = "tasks.json"
        self.items: List[TodoItem] = []
        self.current_filter = "All"
        self.search_text = ""
        
        # Category colors
        self.category_colors = {
            "Personal": "#4CAF50",
            "Work": "#2196F3",
            "Study": "#9C27B0",
            "Health": "#FF5722",
            "Finance": "#FF9800",
            "Shopping": "#E91E63",
            "Other": "#757575"
        }
        
        # Theme
        self.current_theme = "dark"
        
        # Load tasks
        self.load_tasks()
        
        # Setup UI
        self.setup_ui()
        self.refresh_task_list()
        self.update_stats()
        
        # Start reminder checker
        self.check_reminders()
        
        # Keyboard shortcuts
        self.bind('<Control-n>', lambda e: self.add_task_dialog())
        self.bind('<Control-f>', lambda e: self.search_entry.focus())
        self.bind('<Control-r>', lambda e: self.refresh_task_list())
        self.bind('<Control-q>', lambda e: self.quit_app())
        
        # Set status
        self.status_var.set("✨ Ready")
    
    def setup_ui(self):
        """Setup the modern UI layout"""
        
        # Main container
        self.main_container = ctk.CTkFrame(self, fg_color="transparent")
        self.main_container.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Left sidebar
        self.sidebar = ctk.CTkFrame(self.main_container, width=240, corner_radius=15)
        self.sidebar.pack(side="left", fill="y", padx=(0, 10))
        self.sidebar.pack_propagate(False)
        
        # Right main content
        self.content = ctk.CTkFrame(self.main_container, corner_radius=15)
        self.content.pack(side="right", fill="both", expand=True)
        
        # Setup sidebar
        self.setup_sidebar()
        
        # Setup content
        self.setup_content()
        
        # Status bar
        self.status_var = ctk.StringVar(value="Ready")
        self.status_bar = ctk.CTkLabel(
            self,
            textvariable=self.status_var,
            anchor="w",
            font=ctk.CTkFont(size=11),
            fg_color="gray20",
            corner_radius=8,
            height=30
        )
        self.status_bar.pack(side="bottom", fill="x", padx=10, pady=(0, 10))
    
    def setup_sidebar(self):
        """Setup the sidebar with navigation and stats"""
        
        # App title
        title_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        title_frame.pack(pady=(20, 10))
        
        ctk.CTkLabel(
            title_frame, 
            text="📋 MyTasks", 
            font=ctk.CTkFont(size=28, weight="bold")
        ).pack()
        
        ctk.CTkLabel(
            title_frame,
            text="Stay Organized & Productive",
            font=ctk.CTkFont(size=12),
            text_color="gray"
        ).pack()
        
        # Divider
        ctk.CTkFrame(self.sidebar, height=2, fg_color="gray20").pack(fill="x", padx=20, pady=10)
        
        # Quick add button
        self.add_btn = ctk.CTkButton(
            self.sidebar,
            text="➕ Add New Task",
            command=self.add_task_dialog,
            height=50,
            font=ctk.CTkFont(size=16, weight="bold"),
            corner_radius=10
        )
        self.add_btn.pack(pady=10, padx=20)
        
        # Categories section
        ctk.CTkLabel(
            self.sidebar,
            text="📂 Categories",
            font=ctk.CTkFont(size=15, weight="bold")
        ).pack(pady=(20, 10))
        
        self.category_buttons = {}
        categories = ["All", "Personal", "Work", "Study", "Health", "Finance", "Shopping", "Other"]
        for cat in categories:
            btn = ctk.CTkButton(
                self.sidebar,
                text=cat,
                command=lambda c=cat: self.filter_by_category(c),
                height=35,
                corner_radius=8,
                fg_color="transparent",
                hover_color="gray30"
            )
            btn.pack(pady=2, padx=20, fill="x")
            self.category_buttons[cat] = btn
        
        # Highlight "All" button initially
        self.category_buttons["All"].configure(fg_color="gray30")
        
        # Divider
        ctk.CTkFrame(self.sidebar, height=2, fg_color="gray20").pack(fill="x", padx=20, pady=10)
        
        # Stats section
        ctk.CTkLabel(
            self.sidebar,
            text="📊 Statistics",
            font=ctk.CTkFont(size=15, weight="bold")
        ).pack(pady=(0, 10))
        
        self.stats_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        self.stats_frame.pack(padx=20, fill="x")
        
        self.total_label = ctk.CTkLabel(self.stats_frame, text="📊 Total: 0", font=ctk.CTkFont(size=13))
        self.total_label.pack(anchor="w", pady=2)
        
        self.completed_label = ctk.CTkLabel(self.stats_frame, text="✅ Completed: 0", font=ctk.CTkFont(size=13))
        self.completed_label.pack(anchor="w", pady=2)
        
        self.pending_label = ctk.CTkLabel(self.stats_frame, text="⏳ Pending: 0", font=ctk.CTkFont(size=13))
        self.pending_label.pack(anchor="w", pady=2)
        
        self.urgent_label = ctk.CTkLabel(self.stats_frame, text="🔴 Urgent: 0", font=ctk.CTkFont(size=13))
        self.urgent_label.pack(anchor="w", pady=2)
        
        # Progress bar
        self.progress_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        self.progress_frame.pack(padx=20, pady=(15, 20), fill="x")
        
        self.progress_label = ctk.CTkLabel(self.progress_frame, text="Progress: 0%", font=ctk.CTkFont(size=13, weight="bold"))
        self.progress_label.pack()
        
        self.progress_bar = ctk.CTkProgressBar(self.progress_frame, height=12, corner_radius=6)
        self.progress_bar.pack(fill="x", pady=(5, 0))
        self.progress_bar.set(0)
        
        # Divider
        ctk.CTkFrame(self.sidebar, height=2, fg_color="gray20").pack(fill="x", padx=20, pady=10)
        
        # Theme toggle
        theme_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        theme_frame.pack(pady=10)
        
        self.theme_btn = ctk.CTkButton(
            theme_frame,
            text="🌙 Dark Mode",
            command=self.toggle_theme,
            width=120,
            height=35,
            corner_radius=8
        )
        self.theme_btn.pack()
        
        # Clear all completed tasks
        ctk.CTkButton(
            self.sidebar,
            text="🧹 Clear Completed",
            command=self.clear_completed,
            height=35,
            corner_radius=8,
            fg_color="#EF5350",
            hover_color="#C62828"
        ).pack(pady=5, padx=20, fill="x")
        
        # Version
        ctk.CTkLabel(
            self.sidebar,
            text="v2.0.0",
            font=ctk.CTkFont(size=10),
            text_color="gray"
        ).pack(side="bottom", pady=10)
    
    def setup_content(self):
        """Setup the main content area"""
        
        # Top bar with search and filters
        top_bar = ctk.CTkFrame(self.content, fg_color="transparent")
        top_bar.pack(fill="x", padx=20, pady=(20, 15))
        
        # Search
        search_frame = ctk.CTkFrame(top_bar, fg_color="transparent")
        search_frame.pack(side="left", fill="x", expand=True)
        
        self.search_entry = ctk.CTkEntry(
            search_frame,
            placeholder_text="🔍 Search tasks...",
            width=350,
            height=42
        )
        self.search_entry.pack(side="left", padx=(0, 10))
        self.search_entry.bind('<KeyRelease>', lambda e: self.search_tasks())
        
        # Filter dropdown
        self.filter_var = ctk.StringVar(value="All")
        filter_options = ["All", "Pending", "Completed", "Urgent"]
        filter_menu = ctk.CTkOptionMenu(
            search_frame,
            values=filter_options,
            variable=self.filter_var,
            command=lambda x: self.refresh_task_list(),
            width=130,
            height=42
        )
        filter_menu.pack(side="left", padx=5)
        
        # Sort options
        self.sort_var = ctk.StringVar(value="Date Created")
        sort_options = ["Date Created", "Due Date", "Priority", "Title"]
        sort_menu = ctk.CTkOptionMenu(
            search_frame,
            values=sort_options,
            variable=self.sort_var,
            command=lambda x: self.refresh_task_list(),
            width=130,
            height=42
        )
        sort_menu.pack(side="left", padx=5)
        
        # View toggle
        view_frame = ctk.CTkFrame(top_bar, fg_color="transparent")
        view_frame.pack(side="right")
        
        self.view_var = ctk.StringVar(value="List")
        view_toggle = ctk.CTkSegmentedButton(
            view_frame,
            values=["📋 List", "📊 Grid"],
            variable=self.view_var,
            command=self.toggle_view
        )
        view_toggle.pack()
        
        # Task list frame
        self.task_frame = ctk.CTkFrame(self.content, fg_color="transparent")
        self.task_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        # Scrollable task container
        self.task_scroll = ctk.CTkScrollableFrame(
            self.task_frame,
            fg_color="transparent"
        )
        self.task_scroll.pack(fill="both", expand=True)
        
        # No tasks message
        self.no_tasks_label = ctk.CTkLabel(
            self.task_scroll,
            text="✨ No tasks found\nClick 'Add New Task' to create one!",
            font=ctk.CTkFont(size=20),
            text_color="gray"
        )
    
    def add_task_dialog(self):
        """Show add task dialog with all fields"""
        
        dialog = ctk.CTkToplevel(self)
        dialog.title("➕ Add New Task")
        dialog.geometry("600x700")
        dialog.transient(self)
        dialog.grab_set()
        dialog.focus_force()
        
        # Main container
        container = ctk.CTkFrame(dialog, fg_color="transparent")
        container.pack(fill="both", expand=True, padx=30, pady=20)
        
        # Title
        ctk.CTkLabel(container, text="Task Title *", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", pady=(0, 5))
        title_entry = ctk.CTkEntry(container, placeholder_text="Enter task title...", height=40)
        title_entry.pack(fill="x", pady=(0, 15))
        title_entry.focus()
        
        # Description
        ctk.CTkLabel(container, text="Description", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", pady=(0, 5))
        desc_entry = ctk.CTkTextbox(container, height=80, wrap="word")
        desc_entry.pack(fill="x", pady=(0, 15))
        
        # Row 1 - Priority and Category
        row1 = ctk.CTkFrame(container, fg_color="transparent")
        row1.pack(fill="x", pady=(0, 10))
        
        ctk.CTkLabel(row1, text="Priority", font=ctk.CTkFont(size=12)).pack(side="left", padx=(0, 10))
        priority_var = ctk.StringVar(value="medium")
        priority_menu = ctk.CTkOptionMenu(
            row1,
            values=["Low", "Medium", "High", "Urgent"],
            variable=priority_var,
            width=120
        )
        priority_menu.pack(side="left")
        
        ctk.CTkLabel(row1, text="Category", font=ctk.CTkFont(size=12)).pack(side="left", padx=(20, 10))
        category_var = ctk.StringVar(value="Personal")
        category_menu = ctk.CTkOptionMenu(
            row1,
            values=["Personal", "Work", "Study", "Health", "Finance", "Shopping", "Other"],
            variable=category_var,
            width=120
        )
        category_menu.pack(side="left")
        
        # Row 2 - Due Date and Reminder
        row2 = ctk.CTkFrame(container, fg_color="transparent")
        row2.pack(fill="x", pady=(0, 10))
        
        ctk.CTkLabel(row2, text="Due Date", font=ctk.CTkFont(size=12)).pack(side="left", padx=(0, 10))
        due_date_var = ctk.StringVar()
        due_date_entry = ctk.CTkEntry(row2, placeholder_text="YYYY-MM-DD", textvariable=due_date_var, width=140)
        due_date_entry.pack(side="left")
        
        ctk.CTkLabel(row2, text="Reminder", font=ctk.CTkFont(size=12)).pack(side="left", padx=(20, 10))
        reminder_var = ctk.StringVar()
        reminder_entry = ctk.CTkEntry(row2, placeholder_text="YYYY-MM-DD HH:MM", textvariable=reminder_var, width=160)
        reminder_entry.pack(side="left")
        
        # Tags
        row3 = ctk.CTkFrame(container, fg_color="transparent")
        row3.pack(fill="x", pady=(0, 15))
        
        ctk.CTkLabel(row3, text="Tags (comma separated)", font=ctk.CTkFont(size=12)).pack(side="left", padx=(0, 10))
        tags_entry = ctk.CTkEntry(row3, placeholder_text="e.g., important, project, deadline", width=300)
        tags_entry.pack(side="left")
        
        # Subtasks
        ctk.CTkLabel(container, text="Subtasks (one per line)", font=ctk.CTkFont(size=12)).pack(anchor="w", pady=(0, 5))
        subtask_entry = ctk.CTkTextbox(container, height=60, wrap="word")
        subtask_entry.pack(fill="x", pady=(0, 15))
        
        # Buttons
        btn_frame = ctk.CTkFrame(container, fg_color="transparent")
        btn_frame.pack(fill="x", pady=(10, 0))
        
        def save_task():
            title = title_entry.get().strip()
            if not title:
                messagebox.showerror("Error", "Title is required!")
                return
            
            description = desc_entry.get("1.0", "end-1c").strip()
            priority = priority_var.get().lower()
            category = category_var.get()
            due_date = due_date_var.get().strip()
            reminder = reminder_var.get().strip()
            tags = [t.strip() for t in tags_entry.get().split(",") if t.strip()]
            subtasks_text = subtask_entry.get("1.0", "end-1c").strip()
            
            # Validate dates
            if due_date:
                try:
                    datetime.strptime(due_date, "%Y-%m-%d")
                except ValueError:
                    messagebox.showerror("Error", "Invalid due date format. Use YYYY-MM-DD")
                    return
            
            if reminder:
                try:
                    datetime.strptime(reminder, "%Y-%m-%d %H:%M")
                except ValueError:
                    messagebox.showerror("Error", "Invalid reminder format. Use YYYY-MM-DD HH:MM")
                    return
            
            # Create subtasks
            subtasks = []
            if subtasks_text:
                for line in subtasks_text.split("\n"):
                    if line.strip():
                        subtasks.append({"id": datetime.now().timestamp(), "title": line.strip(), "completed": False})
            
            # Create task
            item = TodoItem(
                title=title,
                description=description,
                priority=priority,
                due_date=due_date if due_date else None,
                category=category,
                tags=tags,
                reminder=reminder if reminder else None,
                subtasks=subtasks
            )
            
            self.items.append(item)
            self.save_tasks()
            self.refresh_task_list()
            self.update_stats()
            dialog.destroy()
            self.status_var.set(f"✅ Added: {title}")
        
        ctk.CTkButton(btn_frame, text="💾 Save Task", command=save_task, height=45, corner_radius=10, font=ctk.CTkFont(weight="bold")).pack(side="left", padx=5)
        ctk.CTkButton(btn_frame, text="❌ Cancel", command=dialog.destroy, height=45, corner_radius=10, fg_color="gray").pack(side="right", padx=5)
    
    def create_task_card(self, task: TodoItem) -> ctk.CTkFrame:
        """Create a beautiful task card"""
        
        card = ctk.CTkFrame(self.task_scroll, corner_radius=12, border_width=1, border_color="gray25")
        card.pack(fill="x", pady=6)
        
        # Priority color indicator
        priority_color = task.get_priority_color()
        color_bar = ctk.CTkFrame(card, width=8, fg_color=priority_color, corner_radius=0)
        color_bar.pack(side="left", fill="y", padx=(0, 10))
        
        # Main content
        content = ctk.CTkFrame(card, fg_color="transparent")
        content.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        
        # Header row
        header = ctk.CTkFrame(content, fg_color="transparent")
        header.pack(fill="x")
        
        # Title with completion status
        title_text = f"{task.get_status_emoji()} {task.title}"
        if task.completed:
            title_text = f"✅ ~~{task.title}~~"
        
        title_label = ctk.CTkLabel(
            header,
            text=title_text,
            font=ctk.CTkFont(size=17, weight="bold"),
            text_color="gray" if task.completed else None
        )
        title_label.pack(side="left")
        
        # Priority badge
        priority_badge = ctk.CTkFrame(
            header,
            fg_color=priority_color,
            corner_radius=10,
            width=70,
            height=28
        )
        priority_badge.pack(side="right", padx=5)
        priority_badge.pack_propagate(False)
        
        ctk.CTkLabel(
            priority_badge,
            text=task.priority.upper(),
            font=ctk.CTkFont(size=11, weight="bold"),
            text_color="white"
        ).pack(expand=True)
        
        # Category badge
        category_color = self.category_colors.get(task.category, "#757575")
        category_badge = ctk.CTkFrame(
            header,
            fg_color=category_color,
            corner_radius=10,
            width=80,
            height=28
        )
        category_badge.pack(side="right", padx=5)
        category_badge.pack_propagate(False)
        
        ctk.CTkLabel(
            category_badge,
            text=task.category,
            font=ctk.CTkFont(size=11, weight="bold"),
            text_color="white"
        ).pack(expand=True)
        
        # Description
        if task.description:
            desc_label = ctk.CTkLabel(
                content,
                text=task.description[:200] + ("..." if len(task.description) > 200 else ""),
                font=ctk.CTkFont(size=13),
                text_color="gray70",
                wraplength=600
            )
            desc_label.pack(anchor="w", pady=(5, 0))
        
        # Metadata row
        meta = ctk.CTkFrame(content, fg_color="transparent")
        meta.pack(fill="x", pady=(5, 0))
        
        # Due date
        if task.due_date:
            due_date = datetime.strptime(task.due_date, "%Y-%m-%d")
            today = datetime.now()
            days_left = (due_date - today).days
            
            date_color = "green" if days_left > 3 else "orange" if days_left >= 0 else "red"
            date_text = f"📅 {task.due_date}"
            if days_left > 0:
                date_text += f" ({days_left} days left)"
            elif days_left == 0:
                date_text += " ⚠️ Due today!"
            else:
                date_text += f" 🔴 Overdue by {-days_left} days!"
            
            ctk.CTkLabel(
                meta,
                text=date_text,
                font=ctk.CTkFont(size=12, weight="bold" if days_left <= 0 else "normal"),
                text_color=date_color
            ).pack(side="left", padx=(0, 15))
        
        # Created date
        ctk.CTkLabel(
            meta,
            text=f"🕐 Created: {task.created_at}",
            font=ctk.CTkFont(size=11),
            text_color="gray"
        ).pack(side="left")
        
        # Tags
        if task.tags:
            tags_frame = ctk.CTkFrame(content, fg_color="transparent")
            tags_frame.pack(anchor="w", pady=(5, 0))
            
            for tag in task.tags[:3]:
                tag_label = ctk.CTkLabel(
                    tags_frame,
                    text=f"#{tag}",
                    font=ctk.CTkFont(size=11),
                    text_color="gray",
                    fg_color="gray20",
                    corner_radius=8,
                    padx=10,
                    pady=3
                )
                tag_label.pack(side="left", padx=3)
            
            if len(task.tags) > 3:
                ctk.CTkLabel(
                    tags_frame,
                    text=f"+{len(task.tags) - 3} more",
                    font=ctk.CTkFont(size=11),
                    text_color="gray"
                ).pack(side="left", padx=3)
        
        # Subtasks
        if task.subtasks:
            subtask_frame = ctk.CTkFrame(content, fg_color="transparent")
            subtask_frame.pack(anchor="w", pady=(5, 0))
            
            completed_subtasks = sum(1 for st in task.subtasks if st["completed"])
            total_subtasks = len(task.subtasks)
            
            ctk.CTkLabel(
                subtask_frame,
                text=f"📋 Subtasks: {completed_subtasks}/{total_subtasks} completed",
                font=ctk.CTkFont(size=12),
                text_color="gray"
            ).pack(side="left")
        
        # Action buttons
        actions = ctk.CTkFrame(card, fg_color="transparent")
        actions.pack(side="right", padx=10)
        
        # Complete button
        complete_btn = ctk.CTkButton(
            actions,
            text="✓" if not task.completed else "↻",
            width=35,
            height=35,
            corner_radius=8,
            fg_color="#4CAF50" if not task.completed else "#FFA726",
            hover_color="#388E3C" if not task.completed else "#F57C00",
            font=ctk.CTkFont(size=16, weight="bold"),
            command=lambda: self.toggle_complete(task)
        )
        complete_btn.pack(side="top", pady=3)
        
        # Edit button
        edit_btn = ctk.CTkButton(
            actions,
            text="✎",
            width=35,
            height=35,
            corner_radius=8,
            fg_color="#2196F3",
            hover_color="#1976D2",
            font=ctk.CTkFont(size=16, weight="bold"),
            command=lambda: self.edit_task_dialog(task)
        )
        edit_btn.pack(side="top", pady=3)
        
        # Delete button
        delete_btn = ctk.CTkButton(
            actions,
            text="🗑",
            width=35,
            height=35,
            corner_radius=8,
            fg_color="#EF5350",
            hover_color="#C62828",
            font=ctk.CTkFont(size=14),
            command=lambda: self.delete_task(task)
        )
        delete_btn.pack(side="top", pady=3)
        
        return card
    
    def toggle_complete(self, task: TodoItem):
        """Toggle task completion status"""
        if task.completed:
            task.mark_incomplete()
            self.status_var.set(f"↻ Marked incomplete: {task.title}")
        else:
            task.mark_completed()
            self.status_var.set(f"✅ Completed: {task.title}")
        
        self.save_tasks()
        self.refresh_task_list()
        self.update_stats()
    
    def delete_task(self, task: TodoItem):
        """Delete task with confirmation"""
        if messagebox.askyesno("Delete Task", f"Are you sure you want to delete '{task.title}'?"):
            self.items = [item for item in self.items if item.id != task.id]
            self.save_tasks()
            self.refresh_task_list()
            self.update_stats()
            self.status_var.set(f"🗑️ Deleted: {task.title}")
    
    def edit_task_dialog(self, task: TodoItem):
        """Edit existing task"""
        
        dialog = ctk.CTkToplevel(self)
        dialog.title(f"✏️ Edit Task: {task.title}")
        dialog.geometry("600x700")
        dialog.transient(self)
        dialog.grab_set()
        
        container = ctk.CTkFrame(dialog, fg_color="transparent")
        container.pack(fill="both", expand=True, padx=30, pady=20)
        
        # Title
        ctk.CTkLabel(container, text="Task Title *", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", pady=(0, 5))
        title_entry = ctk.CTkEntry(container, placeholder_text="Enter task title...", height=40)
        title_entry.insert(0, task.title)
        title_entry.pack(fill="x", pady=(0, 15))
        
        # Description
        ctk.CTkLabel(container, text="Description", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", pady=(0, 5))
        desc_entry = ctk.CTkTextbox(container, height=80, wrap="word")
        desc_entry.insert("1.0", task.description)
        desc_entry.pack(fill="x", pady=(0, 15))
        
        # Row 1
        row1 = ctk.CTkFrame(container, fg_color="transparent")
        row1.pack(fill="x", pady=(0, 10))
        
        ctk.CTkLabel(row1, text="Priority", font=ctk.CTkFont(size=12)).pack(side="left", padx=(0, 10))
        priority_var = ctk.StringVar(value=task.priority.title())
        priority_menu = ctk.CTkOptionMenu(
            row1,
            values=["Low", "Medium", "High", "Urgent"],
            variable=priority_var,
            width=120
        )
        priority_menu.pack(side="left")
        
        ctk.CTkLabel(row1, text="Category", font=ctk.CTkFont(size=12)).pack(side="left", padx=(20, 10))
        category_var = ctk.StringVar(value=task.category)
        category_menu = ctk.CTkOptionMenu(
            row1,
            values=["Personal", "Work", "Study", "Health", "Finance", "Shopping", "Other"],
            variable=category_var,
            width=120
        )
        category_menu.pack(side="left")
        
        # Row 2
        row2 = ctk.CTkFrame(container, fg_color="transparent")
        row2.pack(fill="x", pady=(0, 10))
        
        ctk.CTkLabel(row2, text="Due Date", font=ctk.CTkFont(size=12)).pack(side="left", padx=(0, 10))
        due_date_var = ctk.StringVar(value=task.due_date or "")
        due_date_entry = ctk.CTkEntry(row2, placeholder_text="YYYY-MM-DD", textvariable=due_date_var, width=140)
        due_date_entry.pack(side="left")
        
        ctk.CTkLabel(row2, text="Reminder", font=ctk.CTkFont(size=12)).pack(side="left", padx=(20, 10))
        reminder_var = ctk.StringVar(value=task.reminder or "")
        reminder_entry = ctk.CTkEntry(row2, placeholder_text="YYYY-MM-DD HH:MM", textvariable=reminder_var, width=160)
        reminder_entry.pack(side="left")
        
        # Tags
        row3 = ctk.CTkFrame(container, fg_color="transparent")
        row3.pack(fill="x", pady=(0, 15))
        
        ctk.CTkLabel(row3, text="Tags (comma separated)", font=ctk.CTkFont(size=12)).pack(side="left", padx=(0, 10))
        tags_entry = ctk.CTkEntry(row3, placeholder_text="e.g., important, project, deadline", width=300)
        tags_entry.insert(0, ", ".join(task.tags) if task.tags else "")
        tags_entry.pack(side="left")
        
        # Subtasks
        ctk.CTkLabel(container, text="Subtasks (one per line)", font=ctk.CTkFont(size=12)).pack(anchor="w", pady=(0, 5))
        subtask_entry = ctk.CTkTextbox(container, height=60, wrap="word")
        if task.subtasks:
            subtask_entry.insert("1.0", "\n".join(st["title"] for st in task.subtasks))
        subtask_entry.pack(fill="x", pady=(0, 15))
        
        # Buttons
        btn_frame = ctk.CTkFrame(container, fg_color="transparent")
        btn_frame.pack(fill="x", pady=(10, 0))
        
        def save_changes():
            title = title_entry.get().strip()
            if not title:
                messagebox.showerror("Error", "Title is required!")
                return
            
            task.title = title
            task.description = desc_entry.get("1.0", "end-1c").strip()
            task.priority = priority_var.get().lower()
            task.category = category_var.get()
            task.due_date = due_date_var.get().strip() or None
            task.reminder = reminder_var.get().strip() or None
            task.tags = [t.strip() for t in tags_entry.get().split(",") if t.strip()]
            
            # Update subtasks
            new_subtasks = []
            for line in subtask_entry.get("1.0", "end-1c").strip().split("\n"):
                if line.strip():
                    existing = next((st for st in task.subtasks if st["title"] == line.strip()), None)
                    if existing:
                        new_subtasks.append(existing)
                    else:
                        new_subtasks.append({"id": datetime.now().timestamp(), "title": line.strip(), "completed": False})
            
            task.subtasks = new_subtasks
            
            self.save_tasks()
            self.refresh_task_list()
            self.update_stats()
            dialog.destroy()
            self.status_var.set(f"✏️ Updated: {task.title}")
        
        ctk.CTkButton(btn_frame, text="💾 Save Changes", command=save_changes, height=45, corner_radius=10, font=ctk.CTkFont(weight="bold")).pack(side="left", padx=5)
        ctk.CTkButton(btn_frame, text="❌ Cancel", command=dialog.destroy, height=45, corner_radius=10, fg_color="gray").pack(side="right", padx=5)
    
    def clear_completed(self):
        """Clear all completed tasks"""
        completed_tasks = [task for task in self.items if task.completed]
        if not completed_tasks:
            messagebox.showinfo("Info", "No completed tasks to clear!")
            return
        
        if messagebox.askyesno("Clear Completed", f"Are you sure you want to clear {len(completed_tasks)} completed tasks?"):
            self.items = [task for task in self.items if not task.completed]
            self.save_tasks()
            self.refresh_task_list()
            self.update_stats()
            self.status_var.set(f"🧹 Cleared {len(completed_tasks)} completed tasks")
    
    def filter_by_category(self, category: str):
        """Filter tasks by category"""
        self.current_filter = category
        # Highlight selected category
        for cat, btn in self.category_buttons.items():
            if cat == category:
                btn.configure(fg_color="gray30")
            else:
                btn.configure(fg_color="transparent")
        self.refresh_task_list()
    
    def search_tasks(self):
        """Search tasks by title or description"""
        self.search_text = self.search_entry.get().strip()
        self.refresh_task_list()
    
    def toggle_view(self, value: str):
        """Toggle between list and grid view"""
        self.view_var.set(value)
        self.refresh_task_list()
    
    def toggle_theme(self):
        """Toggle between dark and light theme"""
        if self.current_theme == "dark":
            ctk.set_appearance_mode("light")
            self.current_theme = "light"
            self.theme_btn.configure(text="☀️ Light Mode")
        else:
            ctk.set_appearance_mode("dark")
            self.current_theme = "dark"
            self.theme_btn.configure(text="🌙 Dark Mode")
    
    def refresh_task_list(self):
        """Refresh the task list with current filters and sorting"""
        
        # Clear existing cards
        for widget in self.task_scroll.winfo_children():
            if widget != self.no_tasks_label:
                widget.destroy()
        
        # Get filtered tasks
        tasks = self.get_filtered_tasks()
        
        if not tasks:
            self.no_tasks_label.pack(expand=True)
            return
        
        self.no_tasks_label.pack_forget()
        
        # Sort tasks
        sort_by = self.sort_var.get()
        if sort_by == "Date Created":
            tasks.sort(key=lambda x: x.created_at, reverse=True)
        elif sort_by == "Due Date":
            tasks.sort(key=lambda x: x.due_date or "9999-12-31")
        elif sort_by == "Priority":
            priority_order = {"urgent": 0, "high": 1, "medium": 2, "low": 3}
            tasks.sort(key=lambda x: priority_order.get(x.priority, 999))
        elif sort_by == "Title":
            tasks.sort(key=lambda x: x.title.lower())
        
        # Display tasks
        if self.view_var.get() == "📋 List":
            # List view
            for task in tasks:
                self.create_task_card(task)
        else:
            # Grid view (2 columns)
            grid_frame = ctk.CTkFrame(self.task_scroll, fg_color="transparent")
            grid_frame.pack(fill="both", expand=True)
            
            # Configure grid columns
            grid_frame.grid_columnconfigure(0, weight=1)
            grid_frame.grid_columnconfigure(1, weight=1)
            
            # Add tasks to grid
            for i, task in enumerate(tasks):
                col = i % 2
                row = i // 2
                
                # Create card in a container frame
                container = ctk.CTkFrame(grid_frame, fg_color="transparent")
                container.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")
                
                # Create task card inside container
                card = self.create_task_card(task)
                card.pack(in_=container, fill="x", expand=True)
    
    def get_filtered_tasks(self) -> List[TodoItem]:
        """Get tasks based on current filters"""
        tasks = self.items.copy()
        
        # Category filter
        if self.current_filter != "All":
            tasks = [t for t in tasks if t.category == self.current_filter]
        
        # Status filter
        if self.filter_var.get() == "Pending":
            tasks = [t for t in tasks if not t.completed]
        elif self.filter_var.get() == "Completed":
            tasks = [t for t in tasks if t.completed]
        elif self.filter_var.get() == "Urgent":
            tasks = [t for t in tasks if t.priority == "urgent" and not t.completed]
        
        # Search filter
        if self.search_text:
            tasks = [t for t in tasks if self.search_text.lower() in t.title.lower() or 
                    self.search_text.lower() in t.description.lower()]
        
        return tasks
    
    def update_stats(self):
        """Update statistics in sidebar"""
        total = len(self.items)
        completed = sum(1 for item in self.items if item.completed)
        pending = total - completed
        urgent = sum(1 for item in self.items if item.priority == "urgent" and not item.completed)
        
        self.total_label.configure(text=f"📊 Total: {total}")
        self.completed_label.configure(text=f"✅ Completed: {completed}")
        self.pending_label.configure(text=f"⏳ Pending: {pending}")
        self.urgent_label.configure(text=f"🔴 Urgent: {urgent}")
        
        # Update progress
        progress = (completed / total * 100) if total > 0 else 0
        self.progress_label.configure(text=f"Progress: {progress:.0f}%")
        self.progress_bar.set(progress / 100)
    
    def check_reminders(self):
        """Check for upcoming reminders"""
        def reminder_loop():
            while True:
                try:
                    now = datetime.now()
                    for task in self.items:
                        if task.reminder and not task.completed:
                            try:
                                reminder_time = datetime.strptime(task.reminder, "%Y-%m-%d %H:%M")
                                if now >= reminder_time and now < reminder_time + timedelta(minutes=1):
                                    self.show_notification(
                                        "⏰ Reminder",
                                        f"Task '{task.title}' is due now!"
                                    )
                            except ValueError:
                                continue
                    time.sleep(30)
                except:
                    pass
        
        thread = threading.Thread(target=reminder_loop, daemon=True)
        thread.start()
    
    def show_notification(self, title: str, message: str):
        """Show desktop notification"""
        try:
            notification.notify(
                title=title,
                message=message,
                app_name="MyTasks",
                timeout=5
            )
        except:
            # Fallback to console if plyer fails
            print(f"\n🔔 {title}: {message}")
    
    def save_tasks(self):
        """Save tasks to JSON file"""
        data = [item.to_dict() for item in self.items]
        with open(self.filename, 'w') as f:
            json.dump(data, f, indent=2)
    
    def load_tasks(self):
        """Load tasks from JSON file"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    data = json.load(f)
                    self.items = [TodoItem.from_dict(item) for item in data]
            except (json.JSONDecodeError, KeyError):
                self.items = []
        else:
            self.items = []
    
    def quit_app(self):
        """Quit the application"""
        if messagebox.askyesno("Quit", "Are you sure you want to quit?"):
            self.save_tasks()
            self.quit()


def main():
    """Main entry point"""
    try:
        import customtkinter
    except ImportError:
        print("Installing required packages...")
        os.system(f"{sys.executable} -m pip install customtkinter plyer")
        print("Packages installed! Please restart the application.")
        return
    
    app = MyTasksApp()
    app.mainloop()


if __name__ == "__main__":
    import sys
    main()