# from django.urls import path
# from .views import hello_api, product_list, product_detail

# urlpatterns = [
#     path('hello/', hello_api),
#     path('products/', product_list),
#     path('products/<int:pk>/', product_detail),
# ]

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, hello_api

router = DefaultRouter()
router.register(r'products', ProductViewSet)

urlpatterns = [
    path('hello/', hello_api),
    path('', include(router.urls)),
]