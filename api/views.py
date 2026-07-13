from django.shortcuts import render
from rest_framework import viewsets
from api.models import Products
from api.serializers import ProductSerializer

# Create your views here.

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Products.objects.all()
    serializer_class = ProductSerializer