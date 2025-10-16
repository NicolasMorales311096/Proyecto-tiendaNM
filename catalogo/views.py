from django.shortcuts import render, get_object_or_404
from .models import Categoria, Producto

def _ctx_categorias():
    # Para que el menú muestre siempre las categorías
    return {"categorias": Categoria.objects.all()}

def home(request):
    ctx = _ctx_categorias()
    ctx["productos"] = Producto.objects.filter(activo=True)
    return render(request, "home.html", ctx)

def por_categoria(request, slug):
    categoria = get_object_or_404(Categoria, slug=slug)
    ctx = _ctx_categorias()
    ctx.update({
        "categoria": categoria,
        "productos": Producto.objects.filter(activo=True, categoria=categoria),
    })
    return render(request, "categoria.html", ctx)

def detalle_producto(request, slug):
    producto = get_object_or_404(Producto, slug=slug, activo=True)
    ctx = _ctx_categorias()
    ctx["producto"] = producto
    return render(request, "detalle.html", ctx)
