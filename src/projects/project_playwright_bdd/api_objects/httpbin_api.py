"""
HTTPBin API Object
Follows framework pattern: API endpoint methods with proper typing and error handling
"""
from typing import Dict, Any, Optional, List
from collab.core.utils.logger_factory import LoggerFactory

logger = LoggerFactory.get_logger("HTTPBIN_API")


class HTTPBinAPI:
    """
    API Object for HTTPBin endpoints.
    Provides methods for all HTTPBin API operations.
    """
    
    BASE_URL = "https://httpbin.org"
    
    def __init__(self, api_client, base_url: str = None):
        """
        Initialize HTTPBin API object.
        
        Args:
            api_client: Playwright API client (PlaywrightAPIWrapper)
            base_url: Optional base URL override
        """
        self.client = api_client
        self.base_url = base_url or self.BASE_URL
        self.logger = logger
        self.last_response = None
        self.last_status = None
    
    def _build_url(self, endpoint: str) -> str:
        """Build full URL from endpoint."""
        return f"{self.base_url}{endpoint}"
    
    def _handle_response(self, response) -> Dict[str, Any]:
        """Handle response and store for later verification."""
        self.last_response = response
        self.last_status = response.response.status
        return response
    
    # ===================================================================
    # HTTP Methods Endpoints
    # ===================================================================
    
    def get(self, params: Dict[str, str] = None) -> Dict[str, Any]:
        """
        Send GET request to /get endpoint.
        
        Args:
            params: Optional query parameters
            
        Returns:
            Response object
        """
        url = self._build_url("/get")
        if params:
            query_string = "&".join(f"{k}={v}" for k, v in params.items())
            url = f"{url}?{query_string}"
        
        self.logger.info(f"GET request to: {url}")
        response = self.client.get(url)
        return self._handle_response(response)
    
    def post(self, data: Dict[str, Any] = None, json_data: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Send POST request to /post endpoint.
        
        Args:
            data: Form data
            json_data: JSON data
            
        Returns:
            Response object
        """
        url = self._build_url("/post")
        self.logger.info(f"POST request to: {url}")
        
        if json_data:
            response = self.client.post(url, json=json_data)
        elif data:
            response = self.client.post(url, data=data)
        else:
            response = self.client.post(url)
        
        return self._handle_response(response)
    
    def put(self, data: Dict[str, Any] = None, json_data: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Send PUT request to /put endpoint.
        
        Args:
            data: Form data
            json_data: JSON data
            
        Returns:
            Response object
        """
        url = self._build_url("/put")
        self.logger.info(f"PUT request to: {url}")
        
        if json_data:
            response = self.client.put(url, json=json_data)
        elif data:
            response = self.client.put(url, data=data)
        else:
            response = self.client.put(url)
        
        return self._handle_response(response)
    
    def delete(self) -> Dict[str, Any]:
        """
        Send DELETE request to /delete endpoint.
        
        Returns:
            Response object
        """
        url = self._build_url("/delete")
        self.logger.info(f"DELETE request to: {url}")
        response = self.client.delete(url)
        return self._handle_response(response)
    
    def patch(self, json_data: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Send PATCH request to /patch endpoint.
        
        Args:
            json_data: JSON data
            
        Returns:
            Response object
        """
        url = self._build_url("/patch")
        self.logger.info(f"PATCH request to: {url}")
        response = self.client.patch(url, json=json_data)
        return self._handle_response(response)
    
    # ===================================================================
    # Request Inspection Endpoints
    # ===================================================================
    
    def get_headers(self) -> Dict[str, Any]:
        """
        Get request headers from /headers endpoint.
        
        Returns:
            Response with headers info
        """
        url = self._build_url("/headers")
        self.logger.info(f"Getting headers from: {url}")
        response = self.client.get(url)
        return self._handle_response(response)
    
    def get_ip(self) -> Dict[str, Any]:
        """
        Get origin IP from /ip endpoint.
        
        Returns:
            Response with origin IP
        """
        url = self._build_url("/ip")
        self.logger.info(f"Getting IP from: {url}")
        response = self.client.get(url)
        return self._handle_response(response)
    
    def get_user_agent(self) -> Dict[str, Any]:
        """
        Get user agent from /user-agent endpoint.
        
        Returns:
            Response with user agent
        """
        url = self._build_url("/user-agent")
        self.logger.info(f"Getting user agent from: {url}")
        response = self.client.get(url)
        return self._handle_response(response)
    
    # ===================================================================
    # Response Formats Endpoints
    # ===================================================================
    
    def get_html(self) -> Dict[str, Any]:
        """
        Get HTML response from /html endpoint.
        
        Returns:
            Response with HTML content
        """
        url = self._build_url("/html")
        self.logger.info(f"Getting HTML from: {url}")
        response = self.client.get(url)
        return self._handle_response(response)
    
    def get_json(self) -> Dict[str, Any]:
        """
        Get JSON response from /json endpoint.
        
        Returns:
            Response with JSON content
        """
        url = self._build_url("/json")
        self.logger.info(f"Getting JSON from: {url}")
        response = self.client.get(url)
        return self._handle_response(response)
    
    def get_xml(self) -> Dict[str, Any]:
        """
        Get XML response from /xml endpoint.
        
        Returns:
            Response with XML content
        """
        url = self._build_url("/xml")
        self.logger.info(f"Getting XML from: {url}")
        response = self.client.get(url)
        return self._handle_response(response)
    
    # ===================================================================
    # Dynamic Data Endpoints
    # ===================================================================
    
    def get_uuid(self) -> Dict[str, Any]:
        """
        Get random UUID from /uuid endpoint.
        
        Returns:
            Response with UUID
        """
        url = self._build_url("/uuid")
        self.logger.info(f"Getting UUID from: {url}")
        response = self.client.get(url)
        return self._handle_response(response)
    
    def decode_base64(self, encoded_string: str) -> Dict[str, Any]:
        """
        Decode base64 string from /base64/{value} endpoint.
        
        Args:
            encoded_string: Base64 encoded string
            
        Returns:
            Response with decoded content
        """
        url = self._build_url(f"/base64/{encoded_string}")
        self.logger.info(f"Decoding base64 from: {url}")
        response = self.client.get(url)
        return self._handle_response(response)
    
    def get_delayed_response(self, delay_seconds: int) -> Dict[str, Any]:
        """
        Get delayed response from /delay/{seconds} endpoint.
        
        Args:
            delay_seconds: Delay in seconds (max 10)
            
        Returns:
            Response after delay
        """
        url = self._build_url(f"/delay/{delay_seconds}")
        self.logger.info(f"Getting delayed response from: {url}")
        response = self.client.get(url)
        return self._handle_response(response)
    
    # ===================================================================
    # Status Codes Endpoints
    # ===================================================================
    
    def get_status(self, status_code: int) -> Dict[str, Any]:
        """
        Request specific status code from /status/{code} endpoint.
        
        Args:
            status_code: HTTP status code to return
            
        Returns:
            Response with specified status code
        """
        url = self._build_url(f"/status/{status_code}")
        self.logger.info(f"Requesting status {status_code} from: {url}")
        response = self.client.get(url)
        return self._handle_response(response)
    
    # ===================================================================
    # Response Headers Endpoints
    # ===================================================================
    
    def get_response_headers(self, headers: Dict[str, str]) -> Dict[str, Any]:
        """
        Get response with custom headers from /response-headers endpoint.
        
        Args:
            headers: Headers to include in response
            
        Returns:
            Response with custom headers
        """
        query_string = "&".join(f"{k}={v}" for k, v in headers.items())
        url = self._build_url(f"/response-headers?{query_string}")
        self.logger.info(f"Getting response headers from: {url}")
        response = self.client.get(url)
        return self._handle_response(response)
    
    # ===================================================================
    # Cookie Endpoints
    # ===================================================================
    
    def set_cookie(self, name: str, value: str) -> Dict[str, Any]:
        """
        Set cookie via /cookies/set/{name}/{value} endpoint.
        
        Args:
            name: Cookie name
            value: Cookie value
            
        Returns:
            Response (follows redirect to /cookies)
        """
        url = self._build_url(f"/cookies/set/{name}/{value}")
        self.logger.info(f"Setting cookie via: {url}")
        response = self.client.get(url)
        return self._handle_response(response)
    
    def get_cookies(self) -> Dict[str, Any]:
        """
        Get all cookies from /cookies endpoint.
        
        Returns:
            Response with cookies
        """
        url = self._build_url("/cookies")
        self.logger.info(f"Getting cookies from: {url}")
        response = self.client.get(url)
        return self._handle_response(response)
    
    def delete_cookies(self, *names) -> Dict[str, Any]:
        """
        Delete cookies via /cookies/delete endpoint.
        
        Args:
            names: Cookie names to delete
            
        Returns:
            Response
        """
        query_string = "&".join(f"{name}=" for name in names)
        url = self._build_url(f"/cookies/delete?{query_string}")
        self.logger.info(f"Deleting cookies via: {url}")
        response = self.client.get(url)
        return self._handle_response(response)
    
    # ===================================================================
    # Image Endpoints
    # ===================================================================
    
    def get_image(self, format: str = "png") -> Dict[str, Any]:
        """
        Get image from /image/{format} endpoint.
        
        Args:
            format: Image format (png, jpeg, webp, svg)
            
        Returns:
            Response with image
        """
        url = self._build_url(f"/image/{format}")
        self.logger.info(f"Getting image from: {url}")
        response = self.client.get(url)
        return self._handle_response(response)
    
    # ===================================================================
    # Redirect Endpoints
    # ===================================================================
    
    def get_redirect(self, num_redirects: int) -> Dict[str, Any]:
        """
        Follow redirects via /redirect/{n} endpoint.
        
        Args:
            num_redirects: Number of redirects
            
        Returns:
            Final response after redirects
        """
        url = self._build_url(f"/redirect/{num_redirects}")
        self.logger.info(f"Following {num_redirects} redirects from: {url}")
        response = self.client.get(url)
        return self._handle_response(response)
    
    def get_absolute_redirect(self, num_redirects: int) -> Dict[str, Any]:
        """
        Follow absolute redirects via /absolute-redirect/{n} endpoint.
        
        Args:
            num_redirects: Number of redirects
            
        Returns:
            Final response after redirects
        """
        url = self._build_url(f"/absolute-redirect/{num_redirects}")
        self.logger.info(f"Following {num_redirects} absolute redirects from: {url}")
        response = self.client.get(url)
        return self._handle_response(response)
    
    # ===================================================================
    # Anything Endpoint
    # ===================================================================
    
    def anything(self, method: str = "GET", **kwargs) -> Dict[str, Any]:
        """
        Send any request to /anything endpoint.
        Returns anything passed to request.
        
        Args:
            method: HTTP method
            **kwargs: Request parameters
            
        Returns:
            Response echoing request
        """
        url = self._build_url("/anything")
        self.logger.info(f"{method} request to: {url}")
        
        method = method.upper()
        if method == "GET":
            response = self.client.get(url, **kwargs)
        elif method == "POST":
            response = self.client.post(url, **kwargs)
        elif method == "PUT":
            response = self.client.put(url, **kwargs)
        elif method == "DELETE":
            response = self.client.delete(url, **kwargs)
        elif method == "PATCH":
            response = self.client.patch(url, **kwargs)
        else:
            response = self.client.get(url, **kwargs)
        
        return self._handle_response(response)
    
    # ===================================================================
    # Helper Methods
    # ===================================================================
    
    def get_last_status(self) -> int:
        """Get status code from last response."""
        return self.last_status
    
    def get_last_response_json(self) -> Dict[str, Any]:
        """Get JSON from last response."""
        if self.last_response:
            return self.last_response.get_json()
        return {}
    
    def get_last_response_text(self) -> str:
        """Get text from last response."""
        if self.last_response:
            return self.last_response.response.text()
        return ""
    
    def get_last_response_headers(self) -> Dict[str, str]:
        """Get headers from last response."""
        if self.last_response:
            return dict(self.last_response.response.headers)
        return {}
