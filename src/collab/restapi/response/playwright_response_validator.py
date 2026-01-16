"""
Playwright API Response Validation
Provides comprehensive validation utilities for Playwright API responses.
"""
import json
from typing import Any, Dict, List, Optional, Union
from jsonpath_ng import parse

from collab.core.utils.logger_factory import LoggerFactory
from collab.restapi.exceptions.playwright_exceptions import PlaywrightResponseException

logger = LoggerFactory.get_logger()


class PlaywrightResponseValidator:
    """
    Main validation class for Playwright API responses.
    Provides methods to validate status codes, headers, content, and more.
    """

    def __init__(self, response):
        """
        Initialize response validator with Playwright APIResponse.

        Args:
            response: Playwright APIResponse object
        """
        self.response = response
        self.json_validator = PlaywrightJSONValidator(self)
        self.csv_validator = PlaywrightCSVValidator(self)
        self.xml_validator = PlaywrightXMLValidator(self)
        self.binary_validator = PlaywrightBinaryValidator(self)

    def is_status_code(self, expected_status_code: int, response=None):
        """
        Validate response status code.

        Args:
            expected_status_code: Expected HTTP status code
            response: Optional APIResponse (uses self.response if None)

        Raises:
            PlaywrightResponseException: If status code doesn't match
        """
        if response is None:
            response = self.response
        
        actual_status = response.status
        
        if actual_status != expected_status_code:
            error_msg = f"Status code mismatch. Expected: {expected_status_code}, Got: {actual_status}"
            logger.error(error_msg)
            raise PlaywrightResponseException(
                error_msg,
                status_code=actual_status,
                expected_status=expected_status_code
            )
        
        logger.debug(f"Status code validation passed: {actual_status}")
        return True

    def is_status_code_in_range(self, min_status: int, max_status: int, response=None):
        """
        Validate response status code is within range.

        Args:
            min_status: Minimum acceptable status code
            max_status: Maximum acceptable status code
            response: Optional APIResponse

        Raises:
            PlaywrightResponseException: If status code is out of range
        """
        if response is None:
            response = self.response
        
        actual_status = response.status
        
        if not (min_status <= actual_status <= max_status):
            error_msg = f"Status code out of range. Expected: {min_status}-{max_status}, Got: {actual_status}"
            logger.error(error_msg)
            raise PlaywrightResponseException(error_msg, status_code=actual_status)
        
        return True

    def is_ok(self, response=None):
        """
        Validate response is OK (status code 200-299).

        Args:
            response: Optional APIResponse

        Returns:
            bool: True if OK
        """
        if response is None:
            response = self.response
        
        return response.ok

    def validate_status_text(self, expected_text: str, response=None):
        """
        Validate response status text.

        Args:
            expected_text: Expected status text
            response: Optional APIResponse

        Raises:
            PlaywrightResponseException: If status text doesn't match
        """
        if response is None:
            response = self.response
        
        actual_text = response.status_text
        
        if actual_text != expected_text:
            error_msg = f"Status text mismatch. Expected: {expected_text}, Got: {actual_text}"
            logger.error(error_msg)
            raise PlaywrightResponseException(error_msg)
        
        return True

    def validate_header(self, header_name: str, expected_value: str, response=None):
        """
        Validate specific response header value.

        Args:
            header_name: Header name to validate
            expected_value: Expected header value
            response: Optional APIResponse

        Raises:
            PlaywrightResponseException: If header value doesn't match
        """
        if response is None:
            response = self.response
        
        headers = response.headers
        actual_value = headers.get(header_name)
        
        if actual_value != expected_value:
            error_msg = f"Header '{header_name}' mismatch. Expected: {expected_value}, Got: {actual_value}"
            logger.error(error_msg)
            raise PlaywrightResponseException(error_msg)
        
        return True

    def validate_header_contains(self, header_name: str, expected_substring: str, response=None):
        """
        Validate response header contains substring.

        Args:
            header_name: Header name to check
            expected_substring: Expected substring in header value
            response: Optional APIResponse

        Raises:
            PlaywrightResponseException: If substring not found
        """
        if response is None:
            response = self.response
        
        headers = response.headers
        actual_value = headers.get(header_name, "")
        
        if expected_substring not in actual_value:
            error_msg = f"Header '{header_name}' doesn't contain '{expected_substring}'. Got: {actual_value}"
            logger.error(error_msg)
            raise PlaywrightResponseException(error_msg)
        
        return True

    def validate_header_exists(self, header_name: str, response=None):
        """
        Validate response header exists.

        Args:
            header_name: Header name to check
            response: Optional APIResponse

        Raises:
            PlaywrightResponseException: If header doesn't exist
        """
        if response is None:
            response = self.response
        
        headers = response.headers
        
        if header_name not in headers:
            error_msg = f"Header '{header_name}' not found in response"
            logger.error(error_msg)
            raise PlaywrightResponseException(error_msg)
        
        return True

    def validate_content_type(self, expected_content_type: str, response=None):
        """
        Validate response content type.

        Args:
            expected_content_type: Expected content type
            response: Optional APIResponse

        Raises:
            PlaywrightResponseException: If content type doesn't match
        """
        return self.validate_header_contains("content-type", expected_content_type, response)

    def get_json(self) -> Dict:
        """
        Get response body as JSON.

        Returns:
            Dict: Parsed JSON response

        Raises:
            PlaywrightResponseException: If response is not valid JSON
        """
        try:
            return self.response.json()
        except Exception as e:
            logger.error(f"Failed to parse JSON response: {e}")
            raise PlaywrightResponseException(f"Invalid JSON response: {e}")

    def get_text(self) -> str:
        """
        Get response body as text.

        Returns:
            str: Response text
        """
        return self.response.text()

    def get_body(self) -> bytes:
        """
        Get response body as bytes.

        Returns:
            bytes: Response body
        """
        return self.response.body()

    def get_headers(self) -> Dict[str, str]:
        """
        Get all response headers.

        Returns:
            Dict: Response headers
        """
        return self.response.headers

    def get_url(self) -> str:
        """
        Get response URL.

        Returns:
            str: Response URL
        """
        return self.response.url


class PlaywrightJSONValidator:
    """
    JSON-specific validation utilities for Playwright API responses.
    """

    def __init__(self, ctrl_obj: PlaywrightResponseValidator):
        """
        Initialize JSON validator.

        Args:
            ctrl_obj: Parent PlaywrightResponseValidator instance
        """
        self.ctrl_obj = ctrl_obj

    def validate_node_in_response_body(self, node: str, expected_value=None, json_data=None):
        """
        Validate JSON node exists and optionally check its value.

        Args:
            node: JSON node key to validate
            expected_value: Optional expected value for the node
            json_data: Optional JSON data (uses response JSON if None)

        Raises:
            PlaywrightResponseException: If node doesn't exist or value doesn't match
        """
        if json_data is None:
            json_data = self.ctrl_obj.get_json()
        
        if node not in json_data:
            error_msg = f"JSON node '{node}' not found in response"
            logger.error(error_msg)
            raise PlaywrightResponseException(error_msg)
        
        if expected_value is not None:
            actual_value = json_data[node]
            if actual_value != expected_value:
                error_msg = f"JSON node '{node}' value mismatch. Expected: {expected_value}, Got: {actual_value}"
                logger.error(error_msg)
                raise PlaywrightResponseException(error_msg)
        
        return True

    def validate_node_with_jsonpath(self, json_path: str, expected_value: Any, json_data=None):
        """
        Validate JSON node using JSONPath expression.

        Args:
            json_path: JSONPath expression
            expected_value: Expected value at path
            json_data: Optional JSON data

        Raises:
            PlaywrightResponseException: If path doesn't exist or value doesn't match
        """
        if json_data is None:
            json_data = self.ctrl_obj.get_json()
        
        json_path_expr = parse(json_path)
        matches = json_path_expr.find(json_data)
        
        if not matches:
            error_msg = f"JSONPath '{json_path}' returned no matches"
            logger.error(error_msg)
            raise PlaywrightResponseException(error_msg)
        
        actual_value = matches[0].value
        if actual_value != expected_value:
            error_msg = f"JSONPath '{json_path}' value mismatch. Expected: {expected_value}, Got: {actual_value}"
            logger.error(error_msg)
            raise PlaywrightResponseException(error_msg)
        
        return True

    def validate_node_list_with_jsonpath(self, json_path: str, expected_list: List[Any], json_data=None):
        """
        Validate multiple JSON nodes using JSONPath expression.

        Args:
            json_path: JSONPath expression
            expected_list: List of expected values
            json_data: Optional JSON data

        Raises:
            PlaywrightResponseException: If values don't match
        """
        if json_data is None:
            json_data = self.ctrl_obj.get_json()
        
        json_path_expr = parse(json_path)
        matches = json_path_expr.find(json_data)
        
        if len(matches) != len(expected_list):
            error_msg = f"JSONPath '{json_path}' returned {len(matches)} matches, expected {len(expected_list)}"
            logger.error(error_msg)
            raise PlaywrightResponseException(error_msg)
        
        for match, expected in zip(matches, expected_list):
            if match.value != expected:
                error_msg = f"JSONPath value mismatch. Expected: {expected}, Got: {match.value}"
                logger.error(error_msg)
                raise PlaywrightResponseException(error_msg)
        
        return True

    def validate_if_node_does_not_exist(self, node: str, json_data=None):
        """
        Validate JSON node does not exist.

        Args:
            node: JSON node key
            json_data: Optional JSON data

        Raises:
            PlaywrightResponseException: If node exists
        """
        if json_data is None:
            json_data = self.ctrl_obj.get_json()
        
        if node in json_data:
            error_msg = f"JSON node '{node}' should not exist but was found"
            logger.error(error_msg)
            raise PlaywrightResponseException(error_msg)
        
        return True

    def get_value_by_jsonpath(self, json_path: str, json_data=None) -> Any:
        """
        Get value from JSON using JSONPath.

        Args:
            json_path: JSONPath expression
            json_data: Optional JSON data

        Returns:
            Value at JSONPath
        """
        if json_data is None:
            json_data = self.ctrl_obj.get_json()
        
        json_path_expr = parse(json_path)
        matches = json_path_expr.find(json_data)
        
        if not matches:
            return None
        
        return matches[0].value

    @staticmethod
    def validate_json_schema(actual_json: Union[str, Dict], expected_json: Union[str, Dict]):
        """
        Validate JSON matches expected structure.

        Args:
            actual_json: Actual JSON (string or dict)
            expected_json: Expected JSON (string or dict)

        Raises:
            PlaywrightResponseException: If JSONs don't match
        """
        if isinstance(actual_json, str):
            actual = json.loads(actual_json)
        else:
            actual = actual_json
        
        if isinstance(expected_json, str):
            expected = json.loads(expected_json)
        else:
            expected = expected_json
        
        if sorted(actual.items()) != sorted(expected.items()):
            error_msg = "JSON schemas do not match"
            logger.error(error_msg)
            raise PlaywrightResponseException(error_msg)
        
        return True


class PlaywrightCSVValidator:
    """
    CSV-specific validation utilities for Playwright API responses.
    """

    def __init__(self, ctrl_obj: PlaywrightResponseValidator):
        """Initialize CSV validator."""
        self.ctrl_obj = ctrl_obj

    @staticmethod
    def validate_header_list(csv_data: List[List[str]], expected_list: List[str]):
        """
        Validate CSV header row.

        Args:
            csv_data: CSV data as list of lists
            expected_list: Expected header values

        Raises:
            PlaywrightResponseException: If headers don't match
        """
        if not csv_data:
            raise PlaywrightResponseException("CSV data is empty")
        
        actual_headers = csv_data[0]
        
        for actual, expected in zip(actual_headers, expected_list):
            if actual != expected:
                error_msg = f"CSV header mismatch. Expected: {expected}, Got: {actual}"
                logger.error(error_msg)
                raise PlaywrightResponseException(error_msg)
        
        return True

    def validate_column_list(self, csv_data: List[List[str]], column_index: int, expected_list: List[str]):
        """
        Validate CSV column values.

        Args:
            csv_data: CSV data as list of lists
            column_index: Column index to validate
            expected_list: Expected column values

        Raises:
            PlaywrightResponseException: If values don't match
        """
        actual_values = [row[column_index] for row in csv_data[1:]]  # Skip header
        
        for actual, expected in zip(actual_values, expected_list):
            if actual != expected:
                error_msg = f"CSV column value mismatch. Expected: {expected}, Got: {actual}"
                logger.error(error_msg)
                raise PlaywrightResponseException(error_msg)
        
        return True


class PlaywrightXMLValidator:
    """
    XML-specific validation utilities for Playwright API responses.
    Stub implementation for future expansion.
    """

    def __init__(self, ctrl_obj: PlaywrightResponseValidator):
        """Initialize XML validator."""
        self.ctrl_obj = ctrl_obj

    def validate_xpath(self, xpath: str, expected_value: str):
        """
        Validate XML node using XPath (stub).

        Args:
            xpath: XPath expression
            expected_value: Expected value

        Raises:
            NotImplementedError: XML validation not yet implemented
        """
        raise NotImplementedError("XML validation will be implemented in future release")


class PlaywrightBinaryValidator:
    """
    Binary/file-specific validation utilities for Playwright API responses.
    """

    def __init__(self, ctrl_obj: PlaywrightResponseValidator):
        """Initialize binary validator."""
        self.ctrl_obj = ctrl_obj

    def validate_file_size(self, expected_size: int, tolerance: int = 0):
        """
        Validate response body size.

        Args:
            expected_size: Expected size in bytes
            tolerance: Acceptable size difference in bytes

        Raises:
            PlaywrightResponseException: If size doesn't match within tolerance
        """
        body = self.ctrl_obj.get_body()
        actual_size = len(body)
        
        if abs(actual_size - expected_size) > tolerance:
            error_msg = f"File size mismatch. Expected: {expected_size}±{tolerance}, Got: {actual_size}"
            logger.error(error_msg)
            raise PlaywrightResponseException(error_msg)
        
        return True

    def validate_content_starts_with(self, expected_bytes: bytes):
        """
        Validate response body starts with expected bytes.

        Args:
            expected_bytes: Expected starting bytes

        Raises:
            PlaywrightResponseException: If content doesn't start with expected bytes
        """
        body = self.ctrl_obj.get_body()
        
        if not body.startswith(expected_bytes):
            error_msg = "Response body doesn't start with expected bytes"
            logger.error(error_msg)
            raise PlaywrightResponseException(error_msg)
        
        return True

    def save_to_file(self, file_path: str):
        """
        Save response body to file.

        Args:
            file_path: Path to save file

        Returns:
            str: File path
        """
        body = self.ctrl_obj.get_body()
        
        with open(file_path, 'wb') as f:
            f.write(body)
        
        logger.info(f"Response body saved to: {file_path}")
        return file_path
