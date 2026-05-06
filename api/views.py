from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .tasks import add_numbers, say_hello


class TestCeleryView(APIView):
    def get(self, request):
        # Send tasks to Celery
        task1 = add_numbers.delay(10, 20)
        task2 = say_hello.delay("Docker Student")

        return Response({
            "message": "Tasks sent to Celery!",
            "task1_id": task1.id,
            "task2_id": task2.id,
        }, status=status.HTTP_200_OK)