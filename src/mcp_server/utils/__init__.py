"""
Auto-correction utilities for MCP tools.
Provides decorators and helpers for self-healing tool behavior.
"""

import time
import logging
from functools import wraps
from typing import Callable, Dict, Any, Optional, List

logger = logging.getLogger(__name__)


class ToolError(Exception):
    """Base exception for tool errors."""
    def __init__(self, message: str, error_type: str = "unknown", recoverable: bool = True):
        super().__init__(message)
        self.error_type = error_type
        self.recoverable = recoverable


def classify_error(error_msg: str) -> str:
    """
    Classify error message to determine correction strategy.
    
    Args:
        error_msg: Error message string
        
    Returns:
        Error type classification
    """
    error_msg = error_msg.lower()
    
    if "no active page" in error_msg or "browser" in error_msg or "playwright" in error_msg:
        return "browser_not_started"
    elif "not found" in error_msg and ("file" in error_msg or "path" in error_msg):
        return "file_not_found"
    elif "timeout" in error_msg or "timed out" in error_msg:
        return "timeout"
    elif "selector" in error_msg or "element" in error_msg or "locator" in error_msg:
        return "element_not_found"
    elif "json" in error_msg or "decode" in error_msg:
        return "invalid_json"
    elif "import" in error_msg or "module" in error_msg:
        return "import_error"
    elif "permission" in error_msg or "access" in error_msg:
        return "permission_error"
    
    return "unknown"


def auto_correct(
    max_retries: int = 3,
    corrections: Optional[Dict[str, Callable]] = None,
    backoff_factor: float = 0.5
):
    """
    Decorator that enables tools to auto-correct and retry on failure.
    
    Args:
        max_retries: Maximum retry attempts
        corrections: Dict mapping error types to correction functions
        backoff_factor: Multiplier for exponential backoff
        
    Returns:
        Decorated function with auto-correction
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            last_error = None
            attempt = 0
            corrections_applied = []
            
            while attempt < max_retries:
                try:
                    result = func(*args, **kwargs)
                    
                    # Check if result indicates an error that can be corrected
                    if isinstance(result, dict) and "error" in result:
                        error_type = classify_error(str(result["error"]))
                        
                        if corrections and error_type in corrections:
                            logger.info(f"Auto-correcting {error_type} for {func.__name__}")
                            correction_result = corrections[error_type](*args, **kwargs)
                            corrections_applied.append({
                                "type": error_type,
                                "correction": str(correction_result)
                            })
                            attempt += 1
                            continue
                    
                    # Add correction info if any were applied
                    if corrections_applied and isinstance(result, dict):
                        result["_corrections_applied"] = corrections_applied
                    
                    return result
                    
                except Exception as e:
                    last_error = e
                    error_type = classify_error(str(e))
                    
                    logger.warning(f"Error in {func.__name__}: {e} (type: {error_type})")
                    
                    if corrections and error_type in corrections:
                        try:
                            correction_result = corrections[error_type](*args, **kwargs)
                            corrections_applied.append({
                                "type": error_type,
                                "correction": str(correction_result)
                            })
                        except Exception as ce:
                            logger.error(f"Correction failed: {ce}")
                    
                    attempt += 1
                    time.sleep(backoff_factor * attempt)
            
            return {
                "error": str(last_error),
                "error_type": classify_error(str(last_error)) if last_error else "unknown",
                "attempts": attempt,
                "corrections_attempted": corrections_applied,
                "auto_corrected": False
            }
        
        return wrapper
    return decorator


def retry_on_failure(max_retries: int = 3, delay: float = 1.0):
    """
    Simple retry decorator without correction logic.
    
    Args:
        max_retries: Maximum retry attempts
        delay: Delay between retries in seconds
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            last_error = None
            
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_error = e
                    if attempt < max_retries - 1:
                        time.sleep(delay)
            
            return {"error": str(last_error), "attempts": max_retries}
        
        return wrapper
    return decorator


def with_fallback(fallback_func: Callable):
    """
    Decorator that calls a fallback function if the main function fails.
    
    Args:
        fallback_func: Function to call on failure
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            try:
                result = func(*args, **kwargs)
                if isinstance(result, dict) and "error" in result:
                    return fallback_func(*args, **kwargs)
                return result
            except Exception:
                return fallback_func(*args, **kwargs)
        
        return wrapper
    return decorator


def ensure_list(value: Any) -> List:
    """Ensure value is a list."""
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]


def safe_get(data: Dict, *keys, default=None) -> Any:
    """Safely get nested dictionary values."""
    for key in keys:
        if isinstance(data, dict):
            data = data.get(key, default)
        else:
            return default
    return data
