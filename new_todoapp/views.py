from django.shortcuts import render

from rest_framework.views import APIView

from new_todoapp.serializers import UserregisterSerializer,TaskSerializer

from rest_framework.response import Response

from rest_framework import status

from django.shortcuts import get_object_or_404

from rest_framework.permissions import AllowAny,IsAuthenticated

from rest_framework.authentication import BasicAuthentication,TokenAuthentication

from rest_framework.authtoken.models import Token

from task_app.models import TaskModel

# # Create your views here.


class UserregisterView(APIView):

    permission_class = [AllowAny]

    def post(self,request):

        user_serializer = UserregisterSerializer(data = request.data)

        if user_serializer.is_valid():

            user = user_serializer.save()

            return Response(user_serializer.data,status=status.HTTP_201_CREATED)
        
        return Response(user_serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    

class UserLoginView(APIView):

        authentication_classes = [BasicAuthentication]

        permission_classes = [IsAuthenticated]

        def post(self,request):

          user = request.user

          token,create = Token.objects.get_or_create(user=user)
    
          return Response({"message":"login success","token":token.key},status=status.HTTP_200_OK)

   
class TaskAddListView(APIView):

    authentication_classes = [TokenAuthentication]

    permission_classes = [IsAuthenticated]

    def post(self,request):

        serializer = TaskSerializer(data = request.data)

        if serializer.is_valid():

            serializer.save(user = request.user)

            return Response(serializer.data,status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    
    def get(self,request):

        data = TaskModel.objects.filter(user = request.user)

        serializer = TaskSerializer(data,many = True)

        return Response(serializer.data,status = status.HTTP_201_CREATED)
    

class TaskRetrieveUpdateDeleteView(APIView):

    authentication_classes = [TokenAuthentication]

    permission_classes = [IsAuthenticated]

    def get(self,request,**kwargs):

        id = kwargs.get("pk")

        tasks = get_object_or_404(TaskModel,id = id,user = request.user)

        serializer = TaskSerializer(tasks,many = False)

        return Response(serializer.data,status = status.HTTP_200_OK)
    
    def put(self,request,**kwargs):

        id = kwargs.get("pk")

        tasks = get_object_or_404(TaskModel,id = id,user = request.user)

        serializer = TaskSerializer(tasks,data = request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data,status=status.HTTP_200_OK)
        
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    
    def delete(self,request,**kwargs):

        id=kwargs.get('pk')

        tasks =get_object_or_404(TaskModel,id=id,user=request.user)

        tasks.delete()

        return Response({"message":"Object deleted succssfully"},status=status.HTTP_200_OK)
    
