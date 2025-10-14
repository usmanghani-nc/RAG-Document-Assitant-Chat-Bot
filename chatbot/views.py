from rest_framework.response import Response
from rest_framework import status, viewsets
from .serializers import UserQuerySerializer
from rest_framework.decorators import action
from .utils.indexed_document import prepare_index_document
from .utils.ai_assistant import ai_assistant
from django.shortcuts import render
import os

class ChatView(viewsets.ViewSet):
    def create(self, request):
        quer_serializer = UserQuerySerializer(data=request.data)
        
        if not quer_serializer.is_valid():
            return Response(
                {"error": "Please provide a 'query' in the request body."},
                status=status.HTTP_400_BAD_REQUEST
            )
            
        user_query = quer_serializer.validated_data['query']
        ai_response = ai_assistant(user_query)
        response_text = ai_response
        
        return Response({"chat": response_text}, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['post'], url_path='upload_document')
    def upload_document(self, request):
        # Construct the absolute path to your PDF
        file_path = os.path.join(os.path.dirname(__file__), '.', 'documents', 'document.pdf')
        file_path = os.path.abspath(file_path)
        if not os.path.isfile(file_path):
            return Response(
                {"error": "File path is not a valid file or url"},
                status=status.HTTP_400_BAD_REQUEST
        )
        is_document_uploaded = prepare_index_document(file_path)
        
        if is_document_uploaded:
            return Response({"response": "file uploaded" }, status=status.HTTP_200_OK)
        else:
            return Response({"error": "File not uploaded" }, status=status.HTTP_400_BAD_REQUEST)

def chat_interface(request):
    """Serve the HTML chat interface"""
    return render(request, 'chatbot/chat.html')
    