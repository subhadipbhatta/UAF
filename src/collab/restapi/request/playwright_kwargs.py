"""
Playwright API Request Parameters Management
Provides fluent API for building Playwright API request options.
"""
import copy
from typing import Dict, Any, Optional, Union


class PlaywrightParams:
    """Query parameters management."""

    def __init__(self):
        self.params: Dict[str, Any] = {}

    def reset_params(self):
        """Reset all query parameters."""
        self.params = {}
        return self

    def add_to_params(self, key: str, value: Any):
        """
        Add a query parameter.

        Args:
            key: Parameter name
            value: Parameter value

        Returns:
            self for chaining
        """
        self.params[key] = value
        return self

    def add_multiple_params(self, params: Dict[str, Any]):
        """
        Add multiple query parameters.

        Args:
            params: Dictionary of parameters

        Returns:
            self for chaining
        """
        self.params.update(params)
        return self


class PlaywrightData:
    """Request body data management."""

    def __init__(self):
        self.data: Any = None

    def reset_data(self):
        """Reset request data."""
        self.data = None
        return self

    def set_data(self, data: Any):
        """
        Set request data.

        Args:
            data: Request data (can be dict, string, bytes, etc.)

        Returns:
            self for chaining
        """
        self.data = data
        return self

    def add_to_data(self, key: str, value: Any):
        """
        Add to request data (dict only).

        Args:
            key: Data key
            value: Data value

        Returns:
            self for chaining
        """
        if self.data is None:
            self.data = {}
        if isinstance(self.data, dict):
            self.data[key] = value
        return self


class PlaywrightJSON:
    """JSON request body management."""

    def __init__(self):
        self.json: Dict[str, Any] = {}

    def reset_json(self):
        """Reset JSON data."""
        self.json = {}
        return self

    def set_json(self, json_data: Dict[str, Any]):
        """
        Set entire JSON body.

        Args:
            json_data: JSON dictionary

        Returns:
            self for chaining
        """
        self.json = json_data
        return self

    def add_to_json(self, key: str, value: Any):
        """
        Add to JSON body.

        Args:
            key: JSON key
            value: JSON value

        Returns:
            self for chaining
        """
        self.json[key] = value
        return self


class PlaywrightHeaders:
    """Request headers management."""

    def __init__(self):
        self.headers: Dict[str, str] = {}

    def reset_headers(self):
        """Reset all headers."""
        self.headers = {}
        return self

    def add_to_headers(self, key: str, value: str):
        """
        Add a header.

        Args:
            key: Header name
            value: Header value

        Returns:
            self for chaining
        """
        self.headers[key] = value
        return self

    def add_multiple_headers(self, headers: Dict[str, str]):
        """
        Add multiple headers.

        Args:
            headers: Dictionary of headers

        Returns:
            self for chaining
        """
        self.headers.update(headers)
        return self

    def add_to_headers_accept(self, value: str):
        """
        Add Accept header.

        Args:
            value: Accept header value

        Returns:
            self for chaining
        """
        self.headers["Accept"] = value
        return self

    def add_to_headers_no_cache_control(self):
        """
        Add no-cache control header.

        Returns:
            self for chaining
        """
        self.headers["Cache-Control"] = "no-cache"
        return self

    def add_to_headers_content_type(self, value: str):
        """
        Add Content-Type header.

        Args:
            value: Content type value

        Returns:
            self for chaining
        """
        self.headers["Content-Type"] = value
        return self

    def add_to_headers_authorization_bearer_token(self, access_token: str):
        """
        Add Bearer token authorization header.

        Args:
            access_token: Access token

        Returns:
            self for chaining
        """
        self.headers["Authorization"] = f"Bearer {access_token}"
        return self

    def add_to_headers_authorization_basic(self, username: str, password: str):
        """
        Add Basic authorization header.

        Args:
            username: Username
            password: Password

        Returns:
            self for chaining
        """
        import base64
        credentials = f"{username}:{password}"
        encoded = base64.b64encode(credentials.encode()).decode()
        self.headers["Authorization"] = f"Basic {encoded}"
        return self

    def add_to_headers_api_key(self, key: str, value: str):
        """
        Add API key header.

        Args:
            key: Header name for API key
            value: API key value

        Returns:
            self for chaining
        """
        self.headers[key] = value
        return self


class PlaywrightForm:
    """Form data management (application/x-www-form-urlencoded)."""

    def __init__(self):
        self.form: Dict[str, str] = {}

    def reset_form(self):
        """Reset form data."""
        self.form = {}
        return self

    def add_to_form(self, key: str, value: str):
        """
        Add to form data.

        Args:
            key: Form field name
            value: Form field value

        Returns:
            self for chaining
        """
        self.form[key] = value
        return self

    def add_multiple_to_form(self, form_data: Dict[str, str]):
        """
        Add multiple form fields.

        Args:
            form_data: Dictionary of form data

        Returns:
            self for chaining
        """
        self.form.update(form_data)
        return self


class PlaywrightMultipart:
    """Multipart form data management (multipart/form-data)."""

    def __init__(self):
        self.multipart: Dict[str, Any] = {}

    def reset_multipart(self):
        """Reset multipart data."""
        self.multipart = {}
        return self

    def add_to_multipart(self, key: str, value: Any):
        """
        Add to multipart data.

        Args:
            key: Field name
            value: Field value (can be string, bytes, or file-like object)

        Returns:
            self for chaining
        """
        self.multipart[key] = value
        return self

    def add_file_to_multipart(self, key: str, file_path: str, content_type: Optional[str] = None):
        """
        Add file to multipart data.

        Args:
            key: Field name
            file_path: Path to file
            content_type: Optional content type

        Returns:
            self for chaining
        """
        file_data = {
            "name": file_path.split('/')[-1],
            "file": file_path,
        }
        if content_type:
            file_data["mimeType"] = content_type
        
        self.multipart[key] = file_data
        return self


class PlaywrightRequestKwargs(PlaywrightParams, PlaywrightData, PlaywrightJSON, 
                               PlaywrightHeaders, PlaywrightForm, PlaywrightMultipart):
    """
    Comprehensive request parameters builder for Playwright API.
    Combines all parameter types into a fluent interface.
    """

    def __init__(self):
        """Initialize all parameter types."""
        PlaywrightParams.__init__(self)
        PlaywrightData.__init__(self)
        PlaywrightJSON.__init__(self)
        PlaywrightHeaders.__init__(self)
        PlaywrightForm.__init__(self)
        PlaywrightMultipart.__init__(self)
        
        self._timeout: Optional[float] = None
        self._fail_on_status_code: bool = True
        self._ignore_https_errors: bool = False
        self._max_redirects: Optional[int] = None
        self._kwargs: Dict[str, Any] = {}

    def set_timeout(self, timeout: float):
        """
        Set request timeout.

        Args:
            timeout: Timeout in milliseconds

        Returns:
            self for chaining
        """
        self._timeout = timeout
        return self

    def set_fail_on_status_code(self, fail: bool):
        """
        Set whether to fail on non-2xx status codes.

        Args:
            fail: True to fail on error status codes

        Returns:
            self for chaining
        """
        self._fail_on_status_code = fail
        return self

    def set_ignore_https_errors(self, ignore: bool):
        """
        Set whether to ignore HTTPS errors.

        Args:
            ignore: True to ignore HTTPS errors

        Returns:
            self for chaining
        """
        self._ignore_https_errors = ignore
        return self

    def set_max_redirects(self, max_redirects: int):
        """
        Set maximum number of redirects.

        Args:
            max_redirects: Maximum redirects

        Returns:
            self for chaining
        """
        self._max_redirects = max_redirects
        return self

    @property
    def kwargs(self) -> Dict[str, Any]:
        """
        Build and return all parameters as kwargs dictionary.

        Returns:
            Dictionary of all configured parameters
        """
        self._kwargs = {}
        
        # Add headers
        if self.headers:
            self._kwargs["headers"] = copy.deepcopy(self.headers)
        
        # Add params
        if self.params:
            self._kwargs["params"] = copy.deepcopy(self.params)
        
        # Add body data (priority: json > form > multipart > data)
        if self.json:
            self._kwargs["json"] = copy.deepcopy(self.json)
            # Ensure content-type for JSON
            if "headers" not in self._kwargs:
                self._kwargs["headers"] = {}
            if "Content-Type" not in self._kwargs["headers"]:
                self._kwargs["headers"]["Content-Type"] = "application/json"
        elif self.form:
            self._kwargs["form"] = copy.deepcopy(self.form)
        elif self.multipart:
            self._kwargs["multipart"] = copy.deepcopy(self.multipart)
        elif self.data is not None:
            self._kwargs["data"] = copy.deepcopy(self.data) if isinstance(self.data, dict) else self.data
        
        # Add timeout
        if self._timeout is not None:
            self._kwargs["timeout"] = self._timeout
        
        # Add fail on status code
        self._kwargs["fail_on_status_code"] = self._fail_on_status_code
        
        # Add ignore HTTPS errors
        if self._ignore_https_errors:
            self._kwargs["ignore_https_errors"] = self._ignore_https_errors
        
        # Add max redirects
        if self._max_redirects is not None:
            self._kwargs["max_redirects"] = self._max_redirects
        
        return self._kwargs

    @kwargs.setter
    def kwargs(self, kwargs: Dict[str, Any]):
        """
        Set kwargs directly.

        Args:
            kwargs: Dictionary of parameters
        """
        self._kwargs = kwargs

    @kwargs.deleter
    def kwargs(self):
        """Delete kwargs (reset all)."""
        self.__init__()

    def reset(self):
        """Reset all parameters to default state."""
        self.__init__()
        return self

    def clone(self):
        """
        Create a deep copy of this kwargs object.

        Returns:
            New PlaywrightRequestKwargs instance with same values
        """
        new_kwargs = PlaywrightRequestKwargs()
        new_kwargs.params = copy.deepcopy(self.params)
        new_kwargs.data = copy.deepcopy(self.data) if isinstance(self.data, dict) else self.data
        new_kwargs.json = copy.deepcopy(self.json)
        new_kwargs.headers = copy.deepcopy(self.headers)
        new_kwargs.form = copy.deepcopy(self.form)
        new_kwargs.multipart = copy.deepcopy(self.multipart)
        new_kwargs._timeout = self._timeout
        new_kwargs._fail_on_status_code = self._fail_on_status_code
        new_kwargs._ignore_https_errors = self._ignore_https_errors
        new_kwargs._max_redirects = self._max_redirects
        return new_kwargs

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert to dictionary (same as kwargs property).

        Returns:
            Dictionary of all parameters
        """
        return self.kwargs

    def __repr__(self) -> str:
        """String representation."""
        return f"PlaywrightRequestKwargs({self.kwargs})"
