"""
URL configuration for tienda project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    
    #Home
    path("", views.home, name="home"),
    
    path('admin/', admin.site.urls),
    
    # Categorías
    path("categorias/", views.categorias_list, name="categorias_list"),
    path("categorias/add/", views.categoria_add, name="categoria_add"),
    path("categorias/edit/<int:id>/", views.categoria_edit, name="categoria_edit"),

    # Productos
    path("productos/", views.productos_list, name="productos_list"),
    path("productos/add/", views.producto_add, name="producto_add"),
    path("productos/edit/<int:id>/", views.producto_edit, name="producto_edit"),

    # Créditos
    path("creditos/", views.creditos, name="creditos"),
]
