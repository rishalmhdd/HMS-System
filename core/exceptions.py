from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status

def custom_exception_handler(exc, context):
    """
    Custom exception handler that returns the standard response format.
    """
    # Call REST framework's default exception handler first,
    # to get the standard error response.
    response = exception_handler(exc, context)

    # Now add the custom standard structure
    if response is not None:
        message = "An error occurred"
        
        # Extract meaningful message
        if isinstance(response.data, dict):
            if 'detail' in response.data:
                message = response.data['detail']
            else:
                # Could be a validation error dictionary
                message = "Validation Error"
                
        elif isinstance(response.data, list):
            message = response.data[0]
            
        custom_data = {
            "success": False,
            "message": message,
            "data": response.data
        }
        
        response.data = custom_data

    return response
