
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Student
from .serializer import StudentSerializer

class StudentAPIView(APIView):
    
    def get(self, request, id):

        try:
            student = Student.objects.get(id=id)
            json = StudentSerializer(student)
            return Response(json.data)
        except Student.DoesNotExist:
            return Response(status=status.HTTP_204_NO_CONTENT)


    def delete(self, request, id):
        try:
            student = Student.objects.get(id=id)
            student.delete()
            return Response(id)
        except Student.DoesNotExist:
            return Response(status=status.HTTP_204_NO_CONTENT)

    def post(self, request, id):

        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(status=200)
        else:
            return Response(serializer.errors, status=500)