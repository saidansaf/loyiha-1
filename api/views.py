from .models import Products
from django.shortcuts import render
from rest_framework import viewsets
from api.models import Products
from api.serializers import ProductSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

@api_view(['GET'])
def product_list_view(request):
    products = Products.objects.all()
    serializer = ProductSerializer(products, many=True, context={'request': request})
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(['POST'])
def product_create_view(request):
    serializer = ProductSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()  # Сохраняем новый продукт в базу данных
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
def product_delete_view(request, pk):
    product = Products.objects.get(pk=pk)
    product.delete()
    return Response({"message": "Product deleted successfully"},status=status.HTTP_200_OK)