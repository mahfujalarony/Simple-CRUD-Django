from django.shortcuts import render, redirect, get_object_or_404

from .models import Product, Category

def product_list(request):
    if request.method == 'POST':
        delete_id = request.POST.get('delete_id')
        if delete_id:
            product = get_object_or_404(Product, id=delete_id)
            product.delete()
            return redirect('product_list')

    products = Product.objects.select_related('category').all().order_by('id')
    return render(request, 'inventory/product_list.html', {'products': products})



def add_product(request):
    categories = Category.objects.all().order_by('name')
    selected_category_id = request.GET.get('category', '')

    if request.method == 'POST':
        name = request.POST['name']
        category_id = request.POST['category']
        price = request.POST['price']
        stock = request.POST['stock']

        category = get_object_or_404(Category, id=category_id)
        Product.objects.create(name=name, category=category, price=price, stock=stock)

        return redirect('product_list')

    return render(
        request,
        'inventory/add_product.html',
        {
            'categories': categories,
            'selected_category_id': selected_category_id,
        },
    )


def create_category(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        if name:
            Category.objects.get_or_create(name=name)
            return redirect('create_category')

    categories = Category.objects.all().order_by('name')
    return render(request, 'inventory/create_category.html', {'categories': categories})


def edit_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    categories = Category.objects.all()


    if request.method == 'POST':
        product.name = request.POST['name']
        product.price = request.POST['price']
        product.stock = request.POST['stock']
        product.category = get_object_or_404(Category, id=request.POST['category'])
        product.save()

        return redirect('product_list')
    return render(request, 'inventory/edit_product.html', {'product': product, 'categories': categories})
