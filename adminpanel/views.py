from django.shortcuts import render
from rest_framework import viewsets
from .models import Trigger, Template
from .serializers import TriggerSerializer, TemplateSerializer


class TriggerViewSet(viewsets.ModelViewSet):
    queryset = Trigger.objects.all()
    serializer_class = TriggerSerializer


class TemplateViewSet(viewsets.ModelViewSet):
    queryset = Template.objects.all()
    serializer_class = TemplateSerializer