from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets, permissions, decorators, response, status
from .models import Todo
from .serializers import TodoSerializer
from .permissions import IsOwner

from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .serializers import RegisterSerializer

class TodoViewSet(viewsets.ModelViewSet):
    """
    Endpoints:
      - GET    /api/todos/           -> list current user's todos
      - POST   /api/todos/           -> create a todo
      - GET    /api/todos/{id}/      -> retrieve a todo
      - PUT    /api/todos/{id}/      -> update a todo
      - PATCH  /api/todos/{id}/      -> partial update
      - DELETE /api/todos/{id}/      -> delete a todo
      - POST   /api/todos/{id}/mark_read/ -> set is_read = True
    """
    serializer_class = TodoSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]

    def get_queryset(self):
        # Only show the authenticated user's todos
        return Todo.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    @decorators.action(detail=True, methods=["post"])
    def mark_read(self, request, pk=None):
        todo = self.get_object()
        if not todo.is_read:
            todo.is_read = True
            todo.save(update_fields=["is_read"])
        return response.Response(self.get_serializer(todo).data, status=status.HTTP_200_OK)


class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        s = RegisterSerializer(data=request.data)
        s.is_valid(raise_exception=True)
        user = s.save()
        return Response({"id": user.id, "username": user.username}, status=201)
