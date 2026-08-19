
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Student
from .serializer import StudentSerializer

class StudentAPIView(APIView):
    
    def get(self, request, id):
        student = Student.objects.get(id=id)
        json = StudentSerializer(student)
        return Response(json.data)