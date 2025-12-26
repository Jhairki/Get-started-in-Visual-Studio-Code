# Utility functions for Task Manager
import json
import re
import os
from datetime import datetime
from task_manager import Task, TaskManager


def save_to_json(task_manager, filename="tasks.json"):
    """
    Save all tasks from TaskManager to a JSON file.
    Serializes datetime objects as ISO format strings.
    
    Args:
        task_manager: TaskManager instance
        filename: Name of the JSON file (default: tasks.json)
    
    Returns:
        True if successful, False otherwise
    """
    try:
        # Sanitize filename first
        safe_filename = sanitize_filename(filename)
        
        # Prepare data for serialization
        data = {
            "next_id": task_manager.next_id,
            "tasks": []
        }
        
        # Serialize each task
        for task in task_manager.tasks:
            task_data = {
                "id": task.id,
                "description": task.description,
                "completed": task.completed,
                "created_at": task.created_at.isoformat()  # Convert datetime to ISO string
            }
            data["tasks"].append(task_data)
        
        # Write to file
        with open(safe_filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
        
        print(f"Tasks saved successfully to {safe_filename}")
        return True
        
    except (KeyError, ValueError, IOError) as e:
        print(f"Error saving tasks: {e}")
        return False
    except Exception as e:
        print(f"Unexpected error saving tasks: {e}")
        return False


def load_from_json(filename="tasks.json"):
    """
    Load tasks from JSON file and return a populated TaskManager.
    
    Args:
        filename: Name of the JSON file (default: tasks.json)
    
    Returns:
        TaskManager instance (populated if file exists, empty otherwise)
    """
    try:
        # Sanitize filename first
        safe_filename = sanitize_filename(filename)
        
        # Check if file exists
        if not os.path.exists(safe_filename):
            print(f"File {safe_filename} not found. Creating new TaskManager.")
            return TaskManager()
        
        # Read from file
        with open(safe_filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Create new TaskManager
        manager = TaskManager()
        
        # Restore next_id
        if "next_id" in data:
            manager.next_id = data["next_id"]
        
        # Restore tasks
        if "tasks" in data:
            for task_data in data["tasks"]:
                task = Task(task_data["id"], task_data["description"])
                task.completed = task_data.get("completed", False)
                
                # Parse ISO datetime string back to datetime object
                if "created_at" in task_data:
                    task.created_at = datetime.fromisoformat(task_data["created_at"])
                
                manager.tasks.append(task)
        
        print(f"Tasks loaded successfully from {safe_filename}")
        return manager
        
    except (KeyError, ValueError, json.JSONDecodeError) as e:
        print(f"Error loading tasks: {e}. Creating new TaskManager.")
        return TaskManager()
    except Exception as e:
        print(f"Unexpected error loading tasks: {e}. Creating new TaskManager.")
        return TaskManager()


def validate_id(input_str):
    """
    Validate that input string is a positive integer using regex.
    
    Args:
        input_str: String to validate
    
    Returns:
        int if valid positive integer, None otherwise
    """
    try:
        # Regex pattern for positive integers (no leading zeros except for "0" itself)
        # ^[1-9]\d*$ matches 1-9 followed by any digits (positive integers)
        pattern = r'^[1-9]\d*$'
        
        if re.match(pattern, input_str.strip()):
            return int(input_str.strip())
        else:
            return None
            
    except (ValueError, AttributeError) as e:
        print(f"Validation error: {e}")
        return None
    except Exception as e:
        print(f"Unexpected validation error: {e}")
        return None


def sanitize_filename(filename):
    """
    Sanitize filename to prevent path traversal attacks.
    Blocks ../ patterns and directory separators.
    
    Args:
        filename: Filename to sanitize
    
    Returns:
        Sanitized filename (basename only)
    
    Raises:
        ValueError if filename is invalid or contains suspicious patterns
    """
    try:
        if not filename or not isinstance(filename, str):
            raise ValueError("Filename must be a non-empty string")
        
        # Remove any whitespace
        filename = filename.strip()
        
        # Check for path traversal patterns
        if ".." in filename:
            raise ValueError("Filename cannot contain '..' (path traversal blocked)")
        
        # Check for directory separators (both Unix and Windows)
        if "/" in filename or "\\" in filename:
            raise ValueError("Filename cannot contain directory separators")
        
        # Extract basename to ensure no path components
        safe_filename = os.path.basename(filename)
        
        # Additional check: ensure the result is not empty
        if not safe_filename:
            raise ValueError("Invalid filename after sanitization")
        
        # Optional: Restrict to alphanumeric, dots, underscores, hyphens
        if not re.match(r'^[\w\-. ]+$', safe_filename):
            raise ValueError("Filename contains invalid characters")
        
        return safe_filename
        
    except ValueError as e:
        print(f"Filename sanitization error: {e}")
        raise
    except Exception as e:
        print(f"Unexpected sanitization error: {e}")
        raise ValueError(f"Unable to sanitize filename: {e}")
