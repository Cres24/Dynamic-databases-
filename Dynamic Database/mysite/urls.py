# project/urls.py
from django.contrib import admin
from django.urls import path
from mysite.views import product_list, product_create, product_edit, product_delete
from mysite.views import product_list_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', product_list, name='product_list'),
    path('new/', product_create, name='product_create'),
    path('<int:pk>/edit/', product_edit, name='product_edit'),
    path('<int:pk>/delete/', product_delete, name='product_delete'),
    path('', product_list_view, name='product_list'),
]