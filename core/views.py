from django.shortcuts import render, redirect, get_object_or_404

# Create your views here.

from .models import Categoria, Producto
from .forms import CategoriaForm, ProductoForm


# --------------------------
# HOME
# --------------------------

def home(request):
    return render(request, "home.html")

# --------------------------
# CATEGORIAS
# --------------------------

def categorias_list(request):
    categorias = Categoria.objects.all()
    return render(request, "categorias/list.html", {"categorias": categorias})

def categoria_add(request):
    form = CategoriaForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("categorias_list")
    return render(request, "categorias/form.html", {"form": form})

def categoria_edit(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    form = CategoriaForm(request.POST or None, instance=categoria)
    if form.is_valid():
        form.save()
        return redirect("categorias_list")
    return render(request, "categorias/form.html", {"form": form})


# --------------------------
# PRODUCTOS
# --------------------------

def productos_list(request):
    productos = Producto.objects.all()
    return render(request, "productos/list.html", {"productos": productos})

def producto_add(request):
    form = ProductoForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("productos_list")
    return render(request, "productos/form.html", {"form": form})

def producto_edit(request, id):
    producto = get_object_or_404(Producto, id=id)
    form = ProductoForm(request.POST or None, instance=producto)
    if form.is_valid():
        form.save()
        return redirect("productos_list")
    return render(request, "productos/form.html", {"form": form})


# --------------------------
# CRÉDITOS
# --------------------------

def creditos(request):
    return render(request, "creditos.html")
