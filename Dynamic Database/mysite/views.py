# mysite/views.py
from django.shortcuts import render, get_object_or_404, redirect
from .models import Product
from .forms import ProductForm

def product_list(request):
    products = Product.objects.all()
    return render(request, 'mysite/product_list.html', {'products': products})

def product_create(request):
    form = ProductForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('product_list')
    return render(request, 'mysite/product_form.html', {'form': form})

def product_edit(request, pk):
    product = get_object_or_404(Product, pk=pk)
    form = ProductForm(request.POST or None, instance=product)
    if form.is_valid():
        form.save()
        return redirect('product_list')
    return render(request, 'mysite/product_form.html', {'form': form})

def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        return redirect('product_list')
    return render(request, 'mysite/product_confirm_delete.html', {'product': product})
from django.shortcuts import render
from .models import Product

def product_list_view(request):
    search_query = request.GET.get('search', '').strip()
    highlight_id = None
    match_found = True  # Default to true

    if search_query:
        product = Product.objects.filter(name__iexact=search_query).first()

        if product:
            products = [product]
            highlight_id = product.id
        else:
            products = []
            match_found = False
    else:
        products = Product.objects.all()

    return render(request, 'product_list.html', {
        'products': products,
        'search_query': search_query,
        'highlight_id': highlight_id,
        'match_found': match_found
    })
