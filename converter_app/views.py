"""
Views for the XML converter API.
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.renderers import JSONRenderer
from .renderers import XMLRenderer


class ConvertToXMLView(APIView):
    """
    API view that converts text to XML format.
    """
    renderer_classes = [XMLRenderer, JSONRenderer]

    def post(self, request, *args, **kwargs):
        """
        Handle POST requests with text input.
        
        Parameters:
        - text: The text to be converted to XML
        
        Returns:
        - XML response with the text wrapped in <text> tags
        """
        text = request.data.get('text')
        
        if not text:
            return Response(
                {"error": "Missing 'text' parameter in request"},
                status=status.HTTP_400_BAD_REQUEST
            )
            
        return Response(text)
        
    def get(self, request, *args, **kwargs):
        """
        Handle GET requests with appropriate error message.
        """
        return Response(
            {"error": "Method not allowed. Use POST with a 'text' parameter."},
            status=status.HTTP_405_METHOD_NOT_ALLOWED
        )