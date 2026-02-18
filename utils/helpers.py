# utils/helpers.py

import os
from datetime import datetime
from typing import Any, Union

def get_current_timestamp() -> str:
    """
    Returns the current timestamp in ISO format.
    """
    return datetime.now().isoformat()

def format_timestamp(timestamp: Union[str, None]) -> Union[str, None]:
    """
    Converts a timestamp to a more readable format if it's not already.
    """
    if timestamp is None:
        return None
    try:
        dt = datetime.fromisoformat(timestamp)
        return dt.strftime("%Y-%m-%d %H:%M:%S")
    except ValueError:
        return timestamp

def ensure_directory(directory: str) -> bool:
    """
    Ensures that the specified directory exists, creating it if necessary.
    """
    try:
        os.makedirs(directory, exist_ok=True)
        return True
    except OSError as e:
        print(f"Failed to create directory {directory}: {e}")
        return False

def safe_division(numerator: float, denominator: float) -> Union[float, None]:
    """
    Divides two numbers safely, returning None if the denominator is zero.
    """
    if denominator == 0:
        return None
    return numerator / denominator