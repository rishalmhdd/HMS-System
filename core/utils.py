from rest_framework.response import Response

def standard_response(success=True, message="Operation successful", data=None, status_code=200):
    """
    Standardize the API response format across the entire application.
    """
    if data is None:
        data = {}
        
    return Response(
        {
            "success": success,
            "message": message,
            "data": data
        },
        status=status_code
    )
