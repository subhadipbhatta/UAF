"""
Playwright API File Upload/Download Handler
Provides utilities for handling file operations in Playwright API testing.
"""
import os
import mimetypes
from typing import Dict, Any, Optional, List, Union
from pathlib import Path

from collab.core.utils.logger_factory import LoggerFactory
from collab.restapi.exceptions.playwright_exceptions import PlaywrightFileException

logger = LoggerFactory.get_logger()


class PlaywrightFileHandler:
    """
    File operations handler for Playwright API.
    Manages file uploads, downloads, and multipart form data.
    """

    @staticmethod
    def prepare_file_upload(file_path: str, 
                           field_name: str = "file",
                           content_type: Optional[str] = None) -> Dict[str, Any]:
        """
        Prepare file for upload in multipart form.

        Args:
            file_path: Path to file
            field_name: Form field name
            content_type: Optional content type (auto-detected if None)

        Returns:
            Dictionary for multipart field

        Raises:
            PlaywrightFileException: If file doesn't exist or can't be read
        """
        try:
            if not os.path.exists(file_path):
                raise PlaywrightFileException(f"File not found: {file_path}", file_path=file_path)
            
            # Auto-detect content type if not provided
            if content_type is None:
                content_type, _ = mimetypes.guess_type(file_path)
                if content_type is None:
                    content_type = "application/octet-stream"
            
            file_name = os.path.basename(file_path)
            
            logger.debug(f"Preparing file upload: {file_path} as {field_name}")
            
            # Return format for Playwright multipart
            return {
                field_name: {
                    "name": file_name,
                    "mimeType": content_type,
                    "buffer": open(file_path, 'rb').read()
                }
            }
            
        except PlaywrightFileException:
            raise
        except Exception as e:
            logger.error(f"Failed to prepare file upload: {e}", exc_info=True)
            raise PlaywrightFileException(f"Failed to prepare file: {e}", file_path=file_path)

    @staticmethod
    def prepare_multiple_files(files: List[Dict[str, str]], 
                               field_name: str = "files") -> Dict[str, List[Dict[str, Any]]]:
        """
        Prepare multiple files for upload.

        Args:
            files: List of file dictionaries with 'path' and optional 'content_type'
            field_name: Form field name for files

        Returns:
            Dictionary for multipart field with multiple files

        Raises:
            PlaywrightFileException: If any file operation fails
        """
        try:
            file_list = []
            
            for file_info in files:
                file_path = file_info['path']
                content_type = file_info.get('content_type')
                
                if not os.path.exists(file_path):
                    raise PlaywrightFileException(f"File not found: {file_path}", file_path=file_path)
                
                if content_type is None:
                    content_type, _ = mimetypes.guess_type(file_path)
                    if content_type is None:
                        content_type = "application/octet-stream"
                
                file_name = os.path.basename(file_path)
                
                file_list.append({
                    "name": file_name,
                    "mimeType": content_type,
                    "buffer": open(file_path, 'rb').read()
                })
            
            logger.info(f"Prepared {len(file_list)} files for upload")
            
            return {field_name: file_list}
            
        except PlaywrightFileException:
            raise
        except Exception as e:
            logger.error(f"Failed to prepare multiple files: {e}", exc_info=True)
            raise PlaywrightFileException(f"Failed to prepare files: {e}")

    @staticmethod
    def create_multipart_data(fields: Dict[str, Any], 
                             files: Optional[Dict[str, str]] = None) -> Dict[str, Any]:
        """
        Create multipart form data with fields and files.

        Args:
            fields: Regular form fields (key-value pairs)
            files: Files to upload (key: field name, value: file path)

        Returns:
            Dictionary for Playwright multipart parameter

        Raises:
            PlaywrightFileException: If file operation fails
        """
        try:
            multipart_data = {}
            
            # Add regular fields
            for key, value in fields.items():
                multipart_data[key] = str(value)
            
            # Add files
            if files:
                for field_name, file_path in files.items():
                    if not os.path.exists(file_path):
                        raise PlaywrightFileException(f"File not found: {file_path}", file_path=file_path)
                    
                    content_type, _ = mimetypes.guess_type(file_path)
                    if content_type is None:
                        content_type = "application/octet-stream"
                    
                    file_name = os.path.basename(file_path)
                    
                    multipart_data[field_name] = {
                        "name": file_name,
                        "mimeType": content_type,
                        "buffer": open(file_path, 'rb').read()
                    }
            
            logger.debug(f"Created multipart data with {len(fields)} fields and {len(files) if files else 0} files")
            
            return multipart_data
            
        except PlaywrightFileException:
            raise
        except Exception as e:
            logger.error(f"Failed to create multipart data: {e}", exc_info=True)
            raise PlaywrightFileException(f"Failed to create multipart data: {e}")

    @staticmethod
    def save_response_to_file(response, file_path: str, overwrite: bool = True):
        """
        Save API response body to file.

        Args:
            response: Playwright APIResponse object or ResponseValidator
            file_path: Path to save file
            overwrite: Whether to overwrite existing file

        Returns:
            str: File path where content was saved

        Raises:
            PlaywrightFileException: If file operation fails
        """
        try:
            # Check if file exists
            if os.path.exists(file_path) and not overwrite:
                raise PlaywrightFileException(
                    f"File already exists and overwrite=False: {file_path}",
                    file_path=file_path
                )
            
            # Create directory if needed
            directory = os.path.dirname(file_path)
            if directory and not os.path.exists(directory):
                os.makedirs(directory)
                logger.debug(f"Created directory: {directory}")
            
            # Get response body
            if hasattr(response, 'response'):
                # It's a validator
                body = response.response.body()
            else:
                # It's a raw response
                body = response.body()
            
            # Write to file
            with open(file_path, 'wb') as f:
                f.write(body)
            
            file_size = len(body)
            logger.info(f"Saved response to file: {file_path} ({file_size} bytes)")
            
            return file_path
            
        except PlaywrightFileException:
            raise
        except Exception as e:
            logger.error(f"Failed to save response to file: {e}", exc_info=True)
            raise PlaywrightFileException(f"Failed to save response: {e}", file_path=file_path)

    @staticmethod
    def validate_file_exists(file_path: str):
        """
        Validate that file exists.

        Args:
            file_path: Path to file

        Raises:
            PlaywrightFileException: If file doesn't exist
        """
        if not os.path.exists(file_path):
            raise PlaywrightFileException(f"File not found: {file_path}", file_path=file_path)
        
        logger.debug(f"File exists: {file_path}")
        return True

    @staticmethod
    def validate_file_size(file_path: str, min_size: Optional[int] = None, 
                          max_size: Optional[int] = None):
        """
        Validate file size is within range.

        Args:
            file_path: Path to file
            min_size: Minimum size in bytes
            max_size: Maximum size in bytes

        Raises:
            PlaywrightFileException: If size validation fails
        """
        if not os.path.exists(file_path):
            raise PlaywrightFileException(f"File not found: {file_path}", file_path=file_path)
        
        actual_size = os.path.getsize(file_path)
        
        if min_size is not None and actual_size < min_size:
            raise PlaywrightFileException(
                f"File too small: {actual_size} bytes (minimum: {min_size})",
                file_path=file_path
            )
        
        if max_size is not None and actual_size > max_size:
            raise PlaywrightFileException(
                f"File too large: {actual_size} bytes (maximum: {max_size})",
                file_path=file_path
            )
        
        logger.debug(f"File size valid: {file_path} ({actual_size} bytes)")
        return True

    @staticmethod
    def get_file_info(file_path: str) -> Dict[str, Any]:
        """
        Get file information.

        Args:
            file_path: Path to file

        Returns:
            Dictionary with file info (name, size, type, etc.)

        Raises:
            PlaywrightFileException: If file doesn't exist
        """
        try:
            if not os.path.exists(file_path):
                raise PlaywrightFileException(f"File not found: {file_path}", file_path=file_path)
            
            path_obj = Path(file_path)
            content_type, _ = mimetypes.guess_type(file_path)
            
            info = {
                "name": path_obj.name,
                "path": str(path_obj.absolute()),
                "size": os.path.getsize(file_path),
                "extension": path_obj.suffix,
                "content_type": content_type or "application/octet-stream",
                "exists": True
            }
            
            logger.debug(f"File info: {info}")
            return info
            
        except PlaywrightFileException:
            raise
        except Exception as e:
            logger.error(f"Failed to get file info: {e}", exc_info=True)
            raise PlaywrightFileException(f"Failed to get file info: {e}", file_path=file_path)

    @staticmethod
    def create_temp_file(content: Union[str, bytes], 
                        suffix: str = ".tmp",
                        prefix: str = "playwright_api_") -> str:
        """
        Create temporary file with content.

        Args:
            content: File content (string or bytes)
            suffix: File extension
            prefix: File name prefix

        Returns:
            str: Path to created temp file

        Raises:
            PlaywrightFileException: If file creation fails
        """
        try:
            import tempfile
            
            # Create temp file
            fd, temp_path = tempfile.mkstemp(suffix=suffix, prefix=prefix)
            
            # Write content
            if isinstance(content, str):
                content = content.encode('utf-8')
            
            os.write(fd, content)
            os.close(fd)
            
            logger.info(f"Created temp file: {temp_path}")
            return temp_path
            
        except Exception as e:
            logger.error(f"Failed to create temp file: {e}", exc_info=True)
            raise PlaywrightFileException(f"Failed to create temp file: {e}")

    @staticmethod
    def cleanup_temp_file(file_path: str):
        """
        Delete temporary file.

        Args:
            file_path: Path to temp file
        """
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
                logger.debug(f"Deleted temp file: {file_path}")
        except Exception as e:
            logger.warning(f"Failed to delete temp file {file_path}: {e}")

    @staticmethod
    def read_file_as_bytes(file_path: str) -> bytes:
        """
        Read file contents as bytes.

        Args:
            file_path: Path to file

        Returns:
            bytes: File contents

        Raises:
            PlaywrightFileException: If file read fails
        """
        try:
            if not os.path.exists(file_path):
                raise PlaywrightFileException(f"File not found: {file_path}", file_path=file_path)
            
            with open(file_path, 'rb') as f:
                content = f.read()
            
            logger.debug(f"Read {len(content)} bytes from: {file_path}")
            return content
            
        except PlaywrightFileException:
            raise
        except Exception as e:
            logger.error(f"Failed to read file: {e}", exc_info=True)
            raise PlaywrightFileException(f"Failed to read file: {e}", file_path=file_path)

    @staticmethod
    def read_file_as_text(file_path: str, encoding: str = 'utf-8') -> str:
        """
        Read file contents as text.

        Args:
            file_path: Path to file
            encoding: Text encoding

        Returns:
            str: File contents

        Raises:
            PlaywrightFileException: If file read fails
        """
        try:
            if not os.path.exists(file_path):
                raise PlaywrightFileException(f"File not found: {file_path}", file_path=file_path)
            
            with open(file_path, 'r', encoding=encoding) as f:
                content = f.read()
            
            logger.debug(f"Read {len(content)} characters from: {file_path}")
            return content
            
        except PlaywrightFileException:
            raise
        except Exception as e:
            logger.error(f"Failed to read file: {e}", exc_info=True)
            raise PlaywrightFileException(f"Failed to read file: {e}", file_path=file_path)
