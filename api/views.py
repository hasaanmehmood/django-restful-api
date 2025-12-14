from rest_framework import viewsets
from .models import Task
from .serializers import TaskSerializer
from rest_framework.permissions import IsAuthenticated


class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Task.objects.all().order_by('-id')
        completed = self.request.query_params.get('completed')
        title = self.request.query_params.get('title')

        if completed is not None:
            queryset = queryset.filter(completed=completed.lower() == 'true')

        if title:
            queryset = queryset.filter(
                title__icontains=title
            )

        return queryset



