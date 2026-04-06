from django.shortcuts import render

from .serializers import DroneSerializer
from .models import Drone
from rest_framework import viewsets
# Create your views here.
class DroneViewSet(viewsets.ModelViewSet):
    queryset = Drone.objects.all()
    serializer_class = DroneSerializer
    
