"""
Playwright API Response History Tracking
Provides history tracking and logging for Playwright API requests and responses.
"""
from typing import List, Dict, Any, Optional
from datetime import datetime
import json

from collab.core.utils.datetime_handler import TimeZoneConvertor
from collab.core.utils.logger_factory import LoggerFactory

logger = LoggerFactory.get_logger()


class PlaywrightHistory:
    """
    History tracking class for Playwright API requests and responses.
    Maintains a stack of request/response pairs for debugging and analysis.
    """

    HISTORY_STACK: List[Dict[str, Any]] = []

    @classmethod
    def push(cls, value: Dict[str, Any]):
        """
        Push a history item to the stack.

        Args:
            value: History item dictionary
        """
        cls.HISTORY_STACK.append(value)
        logger.debug(f"Added item to history stack. Total items: {len(cls.HISTORY_STACK)}")

    @classmethod
    def format_and_push(cls, method: str, url: str, kwargs: Dict[str, Any], response):
        """
        Format request/response data and push to history stack.

        Args:
            method: HTTP method
            url: Request URL
            kwargs: Request options/parameters
            response: Playwright APIResponse object or None
        """
        history_item = PlaywrightHistoryItemFormat(method, url, kwargs, response).history_item
        cls.HISTORY_STACK.append(history_item)
        logger.debug(f"Formatted and added item to history. Method: {method}, URL: {url}")

    @classmethod
    def get(cls, index: int = -1) -> Optional[Dict[str, Any]]:
        """
        Get history item by index.

        Args:
            index: Stack index (default -1 for most recent)

        Returns:
            History item dictionary or None
        """
        if len(cls.HISTORY_STACK) > 0 and -len(cls.HISTORY_STACK) <= index < len(cls.HISTORY_STACK):
            return cls.HISTORY_STACK[index]
        return None

    @classmethod
    def get_last(cls) -> Optional[Dict[str, Any]]:
        """
        Get the most recent history item.

        Returns:
            Most recent history item or None
        """
        return cls.get(-1)

    @classmethod
    def get_all(cls) -> List[Dict[str, Any]]:
        """
        Get all history items.

        Returns:
            List of all history items
        """
        return cls.HISTORY_STACK.copy()

    @classmethod
    def clear(cls):
        """Clear the history stack."""
        cls.HISTORY_STACK.clear()
        logger.debug("History stack cleared")

    @classmethod
    def count(cls) -> int:
        """
        Get number of items in history.

        Returns:
            Count of history items
        """
        return len(cls.HISTORY_STACK)

    @classmethod
    def print_history(cls):
        """Print all history items to logger."""
        logger.info(f"=== Playwright API History ({len(cls.HISTORY_STACK)} items) ===")
        for idx, item in enumerate(cls.HISTORY_STACK):
            logger.info(f"--- Item {idx + 1} ---")
            logger.info(json.dumps(item, indent=2, default=str))

    @classmethod
    def print_last(cls):
        """Print the most recent history item."""
        last_item = cls.get_last()
        if last_item:
            logger.info("=== Last Playwright API Request/Response ===")
            logger.info(json.dumps(last_item, indent=2, default=str))
        else:
            logger.info("No history items available")

    @classmethod
    def save_to_file(cls, output_file: str):
        """
        Save history to a JSON file.

        Args:
            output_file: Output file path
        """
        try:
            with open(output_file, 'w') as f:
                json.dump(cls.HISTORY_STACK, f, indent=2, default=str)
            logger.info(f"History saved to file: {output_file}")
        except Exception as e:
            logger.error(f"Failed to save history to file: {e}", exc_info=True)

    @classmethod
    def filter_by_method(cls, method: str) -> List[Dict[str, Any]]:
        """
        Filter history by HTTP method.

        Args:
            method: HTTP method to filter by

        Returns:
            List of matching history items
        """
        return [item for item in cls.HISTORY_STACK 
                if item.get('request', {}).get('method', '').upper() == method.upper()]

    @classmethod
    def filter_by_url_pattern(cls, pattern: str) -> List[Dict[str, Any]]:
        """
        Filter history by URL pattern.

        Args:
            pattern: URL pattern to match (substring)

        Returns:
            List of matching history items
        """
        return [item for item in cls.HISTORY_STACK 
                if pattern in item.get('request', {}).get('url', '')]

    @classmethod
    def filter_by_status_code(cls, status_code: int) -> List[Dict[str, Any]]:
        """
        Filter history by response status code.

        Args:
            status_code: Status code to filter by

        Returns:
            List of matching history items
        """
        return [item for item in cls.HISTORY_STACK 
                if item.get('response', {}).get('status_code') == status_code]


class PlaywrightHistoryItemFormat:
    """
    Formatter class for individual history items.
    Converts request/response data into structured history format.
    """

    def __init__(self, method: str, url: str, kwargs: Dict[str, Any], response):
        """
        Initialize history item formatter.

        Args:
            method: HTTP method
            url: Request URL
            kwargs: Request options/parameters
            response: Playwright APIResponse object or None
        """
        self.method = method
        self.url = url
        self.kwargs = kwargs
        self.response_obj = response
        self.request: Dict[str, Any] = {}
        self.response: Dict[str, Any] = {}
        self.history_item: Dict[str, Any] = {}
        self.build()

    def reset(self):
        """Reset formatter state."""
        self.request = {}
        self.response = {}
        self.history_item = {}

    def build(self):
        """Build the history item from request/response data."""
        # Build request data
        self.request = {
            "timestamp": TimeZoneConvertor.now_in_utc_as_string(),
            "method": self.method,
            "url": self.url,
            "headers": self.kwargs.get('headers', {}),
            "params": self.kwargs.get('params', {}),
            "data": self._format_request_data(),
            "timeout": self.kwargs.get('timeout'),
        }

        # Build response data
        if self.response_obj:
            try:
                self.response = {
                    "timestamp": TimeZoneConvertor.now_in_utc_as_string(),
                    "url": self.response_obj.url,
                    "status_code": self.response_obj.status,
                    "status_text": self.response_obj.status_text,
                    "ok": self.response_obj.ok,
                    "headers": dict(self.response_obj.headers),
                    "body": self._format_response_body(),
                    "timing": self._get_timing_info(),
                }
            except Exception as e:
                logger.error(f"Error formatting response: {e}", exc_info=True)
                self.response = {
                    "timestamp": TimeZoneConvertor.now_in_utc_as_string(),
                    "error": f"Error formatting response: {str(e)}",
                    "status_code": None,
                }
        else:
            self.response = {
                "timestamp": TimeZoneConvertor.now_in_utc_as_string(),
                "url": None,
                "status_code": None,
                "status_text": None,
                "ok": False,
                "headers": {},
                "body": None,
                "error": "No response received",
            }

        # Combine into history item
        self.history_item = {
            "request": self.request,
            "response": self.response,
            "duration_ms": self._calculate_duration(),
        }

    def _format_request_data(self) -> Any:
        """
        Format request data for history.

        Returns:
            Formatted request data
        """
        # Check for JSON data
        if 'json' in self.kwargs:
            return {"type": "json", "content": self.kwargs['json']}
        
        # Check for form data
        if 'data' in self.kwargs:
            data = self.kwargs['data']
            if isinstance(data, dict):
                return {"type": "form", "content": data}
            else:
                return {"type": "raw", "content": str(data)[:500]}  # Truncate large data
        
        # Check for form data (Playwright specific)
        if 'form' in self.kwargs:
            return {"type": "form", "content": self.kwargs['form']}
        
        # Check for multipart data
        if 'multipart' in self.kwargs:
            return {"type": "multipart", "content": "multipart/form-data"}
        
        return None

    def _format_response_body(self) -> Any:
        """
        Format response body for history.

        Returns:
            Formatted response body
        """
        try:
            content_type = self.response_obj.headers.get('content-type', '')
            
            # Try JSON first
            if 'json' in content_type.lower():
                try:
                    return {"type": "json", "content": self.response_obj.json()}
                except:
                    pass
            
            # Try text
            if 'text' in content_type.lower() or 'html' in content_type.lower() or 'xml' in content_type.lower():
                text = self.response_obj.text()
                # Truncate large text responses
                if len(text) > 10000:
                    return {"type": "text", "content": text[:10000] + "... (truncated)"}
                return {"type": "text", "content": text}
            
            # Binary data
            body_size = len(self.response_obj.body())
            return {"type": "binary", "size_bytes": body_size}
            
        except Exception as e:
            logger.debug(f"Error formatting response body: {e}")
            return {"type": "error", "content": str(e)}

    def _get_timing_info(self) -> Dict[str, Any]:
        """
        Get timing information from response.

        Returns:
            Timing information dictionary
        """
        # Playwright doesn't expose detailed timing info like requests library
        # But we can include basic info
        return {
            "note": "Playwright API doesn't expose detailed timing metrics"
        }

    def _calculate_duration(self) -> Optional[float]:
        """
        Calculate request duration if possible.

        Returns:
            Duration in milliseconds or None
        """
        # Would need to track start time separately
        # For now, return None
        return None

    def to_dict(self) -> Dict[str, Any]:
        """
        Get history item as dictionary.

        Returns:
            History item dictionary
        """
        return self.history_item

    def to_json(self) -> str:
        """
        Get history item as JSON string.

        Returns:
            JSON string
        """
        return json.dumps(self.history_item, indent=2, default=str)

    def __str__(self) -> str:
        """String representation of history item."""
        return self.to_json()

    def __repr__(self) -> str:
        """Repr of history item."""
        return f"PlaywrightHistoryItem(method={self.method}, url={self.url}, status={self.response.get('status_code')})"
