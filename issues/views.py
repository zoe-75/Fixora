from django.shortcuts import render
from rest_framework import viewsets
from .models import Issue, Cause, Fix
from .serializers import IssueSerializer, CauseSerializer, FixSerializer
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny
from django.views.decorators.csrf import csrf_exempt
# Create your views here.


class IssueViewSet(viewsets.ModelViewSet):
    queryset = Issue.objects.all()
    serializer_class = IssueSerializer
    permission_classes = [AllowAny]  # for testing

class CauseViewSet(viewsets.ModelViewSet):
    queryset = Cause.objects.all()
    serializer_class = CauseSerializer
    permission_classes = [AllowAny]  # for testing

class FixViewSet(viewsets.ModelViewSet):
    queryset = Fix.objects.all()
    serializer_class = FixSerializer
    permission_classes = [AllowAny]  # for testing