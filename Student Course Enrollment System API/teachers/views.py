from rest_framework import viewsets
from .models import Teacher
from .serializers import TeacherSerializer
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
import jwt
from datetime import datetime, timedelta

class TeacherLoginView(APIView):
    permission_classes = [AllowAny]
    def post(self,request):
        username = request.data.get("username")
        password = request.data.get("password")
        
        try:
            teacher = Teacher.objects.get(username=username)
        except Teacher.DoesNotExist:
            return Response({"detail": "Invalid credentials"},status=status.HTTP_401_UNAUTHORIZED)
        if not teacher.check_password(password):
            return Response({"detail": "Invalid credentials"},status=status.HTTP_401_UNAUTHORIZED)
        payload = {
            "teacher_id" : teacher.id,
            "exp" : datetime.utcnow() + timedelta(hours=1),
            "iat" : datetime.utcnow(),
        }
        token = jwt.encode(payload, settings.SECRET_KEY, algorithm="HS256")
        return Response({
            "access" : token,
            "teacher_id" : teacher.id,
            "teacher_name" : teacher.name
        })


class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
