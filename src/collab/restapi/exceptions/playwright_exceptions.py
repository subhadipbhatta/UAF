"""
Custom exceptions for Playwright API testing.
Provides specific exception types for different error scenarios in Playwright API automation.
"""


class PlaywrightAPIException(Exception):
    """
    Base exception class for all Playwright API-related errors.
    All other Playwright API exceptions should inherit from this class.
    """

    def __init__(self, message="Playwright API error occurred", *args, **kwargs):
        self.message = message
        super().__init__(self.message, *args, **kwargs)

    def __str__(self):
        return f"PlaywrightAPIException: {self.message}"


class PlaywrightRequestException(PlaywrightAPIException):
    """
    Exception raised when a Playwright API request fails.
    This includes connection errors, timeout errors during request, and request configuration errors.
    """

    def __init__(self, message="Playwright API request failed", url=None, method=None, *args, **kwargs):
        self.url = url
        self.method = method
        error_msg = message
        if method and url:
            error_msg = f"{message} [{method} {url}]"
        super().__init__(error_msg, *args, **kwargs)


class PlaywrightResponseException(PlaywrightAPIException):
    """
    Exception raised when a Playwright API response validation fails.
    This includes status code validation, content validation, and header validation errors.
    """

    def __init__(self, message="Playwright API response validation failed", 
                 status_code=None, expected_status=None, *args, **kwargs):
        self.status_code = status_code
        self.expected_status = expected_status
        error_msg = message
        if status_code and expected_status:
            error_msg = f"{message} [Expected: {expected_status}, Got: {status_code}]"
        elif status_code:
            error_msg = f"{message} [Status code: {status_code}]"
        super().__init__(error_msg, *args, **kwargs)


class PlaywrightTimeoutException(PlaywrightAPIException):
    """
    Exception raised when a Playwright API request times out.
    This includes both connection timeouts and response timeouts.
    """

    def __init__(self, message="Playwright API request timed out", timeout=None, *args, **kwargs):
        self.timeout = timeout
        error_msg = message
        if timeout:
            error_msg = f"{message} [Timeout: {timeout}ms]"
        super().__init__(error_msg, *args, **kwargs)


class PlaywrightAuthException(PlaywrightAPIException):
    """
    Exception raised when Playwright API authentication fails.
    This includes invalid credentials, expired tokens, and permission errors.
    """

    def __init__(self, message="Playwright API authentication failed", auth_type=None, *args, **kwargs):
        self.auth_type = auth_type
        error_msg = message
        if auth_type:
            error_msg = f"{message} [Auth type: {auth_type}]"
        super().__init__(error_msg, *args, **kwargs)


class PlaywrightContextException(PlaywrightAPIException):
    """
    Exception raised when Playwright APIRequestContext initialization or disposal fails.
    This includes context creation errors and cleanup errors.
    """

    def __init__(self, message="Playwright API context error", *args, **kwargs):
        super().__init__(message, *args, **kwargs)


class PlaywrightFileException(PlaywrightAPIException):
    """
    Exception raised when file upload or download operations fail.
    This includes file not found errors, invalid file format errors, and file I/O errors.
    """

    def __init__(self, message="Playwright API file operation failed", file_path=None, *args, **kwargs):
        self.file_path = file_path
        error_msg = message
        if file_path:
            error_msg = f"{message} [File: {file_path}]"
        super().__init__(error_msg, *args, **kwargs)


class PlaywrightInterceptorException(PlaywrightAPIException):
    """
    Exception raised when network interception or mocking fails.
    This includes route registration errors and mock response errors.
    """

    def __init__(self, message="Playwright API interceptor error", pattern=None, *args, **kwargs):
        self.pattern = pattern
        error_msg = message
        if pattern:
            error_msg = f"{message} [Pattern: {pattern}]"
        super().__init__(error_msg, *args, **kwargs)
