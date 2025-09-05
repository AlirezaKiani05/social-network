from django.utils import timezone
from django.contrib.auth import get_user_model
from rest_framework.views import APIView
from rest_framework import generics
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegisterSerializer

User=get_user_model()
# class RegisterView(APIView):
#     def post(self ,request):
#        serializer=RegisterSerializer(data=request.data)
#        if serializer.is_valid():
#            serializer.save()
#            return Response(serializer.data,status=status.HTTP_201_CREATED)
#        return Response(status=status.HTTP_400_BAD_REQUEST)
class RegisteView(generics.CreateAPIView):
    queryset=User.objects.all()
    serializer_class=RegisterSerializer
           




    


