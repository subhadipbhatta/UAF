"""
Playwright API Decorators and Utilities
Provides decorators for retry logic, logging, performance timing, and error handling.
"""
import time
import functools
from typing import Callable, Any, Optional, Type, Tuple
from collab.core.utils.logger_factory import LoggerFactory
from collab.restapi.exceptions.playwright_exceptions import (
    PlaywrightRequestException,
    PlaywrightTimeoutException
)

logger = LoggerFactory.get_logger()


def retry_on_failure(max_retries: int = 3, 
                    delay: float = 1.0,
                    backoff: float = 2.0,
                    exceptions: Tuple[Type[Exception], ...] = (PlaywrightRequestException,)):
    """
    Decorator to retry function on failure with exponential backoff.

    Args:
        max_retries: Maximum number of retry attempts
        delay: Initial delay between retries in seconds
        backoff: Backoff multiplier for exponential delay
        exceptions: Tuple of exception types to catch and retry

    Returns:
        Decorated function

    Example:
        @retry_on_failure(max_retries=3, delay=1.0, backoff=2.0)
        def make_api_request():
            return client.get("/api/endpoint")
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            current_delay = delay
            last_exception = None
            
            for attempt in range(max_retries + 1):
                try:
                    if attempt > 0:
                        logger.info(f"Retry attempt {attempt}/{max_retries} for {func.__name__}")
                    
                    result = func(*args, **kwargs)
                    
                    if attempt > 0:
                        logger.info(f"{func.__name__} succeeded on attempt {attempt + 1}")
                    
                    return result
                    
                except exceptions as e:
                    last_exception = e
                    
                    if attempt < max_retries:
                        logger.warning(
                            f"{func.__name__} failed (attempt {attempt + 1}/{max_retries + 1}): {e}"
                        )
                        logger.info(f"Retrying in {current_delay:.2f} seconds...")
                        time.sleep(current_delay)
                        current_delay *= backoff
                    else:
                        logger.error(
                            f"{func.__name__} failed after {max_retries + 1} attempts"
                        )
            
            # All retries exhausted, raise the last exception
            raise last_exception
        
        return wrapper
    return decorator


def log_request(include_response: bool = True, 
               include_timing: bool = True,
               log_level: str = "INFO"):
    """
    Decorator to log API request and optionally response details.

    Args:
        include_response: Whether to log response details
        include_timing: Whether to log request timing
        log_level: Log level (DEBUG, INFO, WARNING, ERROR)

    Returns:
        Decorated function

    Example:
        @log_request(include_response=True, include_timing=True)
        def make_api_request():
            return client.get("/api/endpoint")
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            func_name = func.__name__
            
            # Log request initiation
            log_func = getattr(logger, log_level.lower(), logger.info)
            log_func(f"[REQUEST] Executing {func_name}")
            
            # Log arguments if present
            if args or kwargs:
                logger.debug(f"[REQUEST] Args: {args}, Kwargs: {kwargs}")
            
            # Time the request if needed
            start_time = time.time() if include_timing else None
            
            try:
                # Execute the function
                result = func(*args, **kwargs)
                
                # Log timing
                if include_timing and start_time:
                    elapsed = (time.time() - start_time) * 1000  # Convert to ms
                    log_func(f"[REQUEST] {func_name} completed in {elapsed:.2f}ms")
                
                # Log response if needed
                if include_response and hasattr(result, 'response'):
                    status = result.response.status if hasattr(result.response, 'status') else 'N/A'
                    log_func(f"[RESPONSE] Status: {status}")
                
                return result
                
            except Exception as e:
                # Log error
                if include_timing and start_time:
                    elapsed = (time.time() - start_time) * 1000
                    logger.error(f"[REQUEST] {func_name} failed after {elapsed:.2f}ms: {e}")
                else:
                    logger.error(f"[REQUEST] {func_name} failed: {e}")
                raise
        
        return wrapper
    return decorator


def measure_performance(threshold_ms: Optional[float] = None,
                       warn_on_slow: bool = True):
    """
    Decorator to measure and log function performance.

    Args:
        threshold_ms: Threshold in milliseconds to trigger warning
        warn_on_slow: Whether to log warning if threshold exceeded

    Returns:
        Decorated function

    Example:
        @measure_performance(threshold_ms=1000, warn_on_slow=True)
        def make_api_request():
            return client.get("/api/endpoint")
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            func_name = func.__name__
            
            start_time = time.time()
            
            try:
                result = func(*args, **kwargs)
                return result
                
            finally:
                elapsed_ms = (time.time() - start_time) * 1000
                
                # Log timing
                logger.debug(f"[PERFORMANCE] {func_name} took {elapsed_ms:.2f}ms")
                
                # Warn if threshold exceeded
                if threshold_ms and elapsed_ms > threshold_ms and warn_on_slow:
                    logger.warning(
                        f"[PERFORMANCE] {func_name} exceeded threshold "
                        f"({elapsed_ms:.2f}ms > {threshold_ms}ms)"
                    )
        
        return wrapper
    return decorator


def handle_exceptions(default_return: Any = None,
                     exceptions: Tuple[Type[Exception], ...] = (Exception,),
                     log_error: bool = True,
                     reraise: bool = False):
    """
    Decorator to handle exceptions gracefully.

    Args:
        default_return: Value to return on exception
        exceptions: Tuple of exception types to catch
        log_error: Whether to log the error
        reraise: Whether to re-raise the exception after handling

    Returns:
        Decorated function

    Example:
        @handle_exceptions(default_return=None, log_error=True)
        def make_api_request():
            return client.get("/api/endpoint")
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            try:
                return func(*args, **kwargs)
                
            except exceptions as e:
                if log_error:
                    logger.error(
                        f"[ERROR] {func.__name__} raised {type(e).__name__}: {e}",
                        exc_info=True
                    )
                
                if reraise:
                    raise
                
                return default_return
        
        return wrapper
    return decorator


def timeout_handler(timeout_seconds: float,
                   timeout_exception: Type[Exception] = PlaywrightTimeoutException,
                   timeout_message: str = "Operation timed out"):
    """
    Decorator to enforce timeout on function execution.

    Args:
        timeout_seconds: Timeout in seconds
        timeout_exception: Exception to raise on timeout
        timeout_message: Message for timeout exception

    Returns:
        Decorated function

    Example:
        @timeout_handler(timeout_seconds=30.0)
        def make_api_request():
            return client.get("/api/endpoint")
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            import signal
            
            def timeout_signal_handler(signum, frame):
                raise timeout_exception(timeout_message, timeout=timeout_seconds * 1000)
            
            # Set the timeout handler (Unix only)
            try:
                old_handler = signal.signal(signal.SIGALRM, timeout_signal_handler)
                signal.alarm(int(timeout_seconds))
                
                try:
                    result = func(*args, **kwargs)
                    return result
                finally:
                    signal.alarm(0)
                    signal.signal(signal.SIGALRM, old_handler)
                    
            except AttributeError:
                # Windows doesn't support SIGALRM, fall back to simple timing check
                logger.warning("Timeout handler not available on Windows, using simple check")
                start_time = time.time()
                result = func(*args, **kwargs)
                
                if (time.time() - start_time) > timeout_seconds:
                    logger.warning(f"Operation took longer than {timeout_seconds}s but completed")
                
                return result
        
        return wrapper
    return decorator


def cache_response(cache_time_seconds: float = 60.0):
    """
    Decorator to cache function results for a specified time.

    Args:
        cache_time_seconds: How long to cache results in seconds

    Returns:
        Decorated function

    Example:
        @cache_response(cache_time_seconds=300.0)
        def get_static_data():
            return client.get("/api/static-data")
    """
    cache = {}
    
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            # Create cache key from function name and arguments
            cache_key = (func.__name__, str(args), str(sorted(kwargs.items())))
            
            # Check if cached result exists and is still valid
            if cache_key in cache:
                cached_result, cached_time = cache[cache_key]
                
                if (time.time() - cached_time) < cache_time_seconds:
                    logger.debug(f"[CACHE] Returning cached result for {func.__name__}")
                    return cached_result
                else:
                    logger.debug(f"[CACHE] Cache expired for {func.__name__}")
            
            # Execute function and cache result
            result = func(*args, **kwargs)
            cache[cache_key] = (result, time.time())
            logger.debug(f"[CACHE] Cached result for {func.__name__}")
            
            return result
        
        return wrapper
    return decorator


def validate_response_status(expected_status: int = 200,
                             raise_on_mismatch: bool = True):
    """
    Decorator to validate response status code.

    Args:
        expected_status: Expected HTTP status code
        raise_on_mismatch: Whether to raise exception on mismatch

    Returns:
        Decorated function

    Example:
        @validate_response_status(expected_status=200)
        def make_api_request():
            return client.get("/api/endpoint")
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            result = func(*args, **kwargs)
            
            # Get status code from result
            if hasattr(result, 'response'):
                status = result.response.status
            elif hasattr(result, 'status'):
                status = result.status
            else:
                logger.warning(f"Cannot validate status for {func.__name__}: no status attribute")
                return result
            
            # Validate status
            if status != expected_status:
                error_msg = f"Status code mismatch: expected {expected_status}, got {status}"
                logger.error(f"[VALIDATION] {error_msg}")
                
                if raise_on_mismatch:
                    from collab.restapi.exceptions.playwright_exceptions import PlaywrightResponseException
                    raise PlaywrightResponseException(error_msg, status_code=status, expected_status=expected_status)
            else:
                logger.debug(f"[VALIDATION] Status code validated: {status}")
            
            return result
        
        return wrapper
    return decorator


def rate_limit(calls_per_second: float = 1.0):
    """
    Decorator to rate limit function calls.

    Args:
        calls_per_second: Maximum calls per second

    Returns:
        Decorated function

    Example:
        @rate_limit(calls_per_second=2.0)
        def make_api_request():
            return client.get("/api/endpoint")
    """
    min_interval = 1.0 / calls_per_second
    last_call_time = [0.0]  # Use list to make it mutable in closure
    
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            # Calculate time since last call
            elapsed = time.time() - last_call_time[0]
            
            # Wait if needed to maintain rate limit
            if elapsed < min_interval:
                sleep_time = min_interval - elapsed
                logger.debug(f"[RATE_LIMIT] Waiting {sleep_time:.3f}s to maintain rate limit")
                time.sleep(sleep_time)
            
            # Update last call time
            last_call_time[0] = time.time()
            
            # Execute function
            return func(*args, **kwargs)
        
        return wrapper
    return decorator
