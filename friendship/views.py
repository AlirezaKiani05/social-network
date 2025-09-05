from django.contrib.auth import get_user_model
from rest_framework.response import Response
from rest_framework import status
from rest_framework.request import Request
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from .models import FriendShip
from .serializers import UserListSerializer

User= get_user_model()

class UserListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request:Request):
        q=request.query_params.get('q')
        if q:
            users = User.objects.filter(username__icontains=q)
            print(users.query)
        else:
            users = User.objects.filter(is_superuser=False,is_staff=False,is_active=True)
        serializer=UserListSerializer(users,many=True)
        return Response(serializer.data)
    
    
class RequestView(APIView):
    permission_classes=[IsAuthenticated]
    def post(self, request:Request):
        user_id=request.data.get('user')
        try:
            user=User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return Response({"detail":"User dose not exist!"},status=status.HTTP_400_BAD_REQUEST)  
        FriendShip.objects.get_or_create(request_from=request.user,request_to=user)  
        return Response({"detail":"Request sent"},status=status.HTTP_201_CREATED)
            
    
class RequestListView(APIView):
    permission_classes=[IsAuthenticated]
    def get(self, request):
        requests=FriendShip.objects.filter(request_to=request.user,is_accepted=False)
        users = [fr.request_from for fr in requests]
        serializer=UserListSerializer(users, many=True)
        return Response(serializer.data)
        
        
class AcceptView(APIView):
    permission_classes=[IsAuthenticated]
    def post(self ,request):
        user_id=request.data.get('user')
        try:
            user=User.objects.get(pk=user_id)
            friendship=FriendShip.objects.get(request_to=request.user,request_from=user,is_accepted=False)
        except (User.DoesNotExist , FriendShip.DoesNotExist):
            return Response({"detail":"User dose not exist!"},status=status.HTTP_400_BAD_REQUEST)
        friendship.is_accepted=True
        friendship.save()
        return Response({'detail':'Connected'})
    
    
class FriendListView(APIView):
    permission_classes=[IsAuthenticated]
    def get(self,request):
        friends=FriendShip.objects.filter(request_to=request.user,is_accepted=True)
        users=[fr.request_from for fr in friends]
        serializer=UserListSerializer(users,many=True)
        return Response(serializer.data)
        
          
        
