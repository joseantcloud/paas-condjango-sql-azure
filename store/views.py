from django.shortcuts import render
from django.http import JsonResponse
from .models import Product


# Create your views here.

def product_list(request):
    

    # queryset base para obtener todos los productos
    queryset = Product.objects.all()

    products = queryset[:100]

    # Data -> p(producto)
    data = []

    for p in products:
        data.append(
            {
                "ProductID": p.productid,
                "Name" : p.name,
                "ProductNumber" : p.productnumber,
                "Weight": p.productweight
            }
        )

    return JsonResponse(data, safe=False)
