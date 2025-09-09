from django.shortcuts import render
from django.http import HttpResponse
from .models import Search, Contact, Product

# Create your views here.
def home(request):
    products = Product.objects.all()
    context  = {'products': products}
    return render(request,'index.html', context)

def deleteProduct(request, product_id):
    product = Product.objects.filter(id=product_id).first()
    product.delete()
    return HttpResponse("Product deleted successfully.")


def updateProduct(request, product_id):
    product = Product.objects.filter(id=product_id).first()
    if request.method == 'POST':
        product.name = request.POST.get('name')
        product.dce = escription = request.POST.get('description')
        product.prirequest.POST.get('price')
        if 'image' in request.FILES:
            product.image_url = request.FILES['image']
        product.save()
        return HttpResponse("Product updated successfully.")
    context = {'product': product}
    return render(request, 'update_product.html', context)


def search(request):
    if request.method == 'POST':
        queryFromForm =  request.POST['q']
        search_entry =  Search(query=queryFromForm)
        search_entry.save()
    return render(request,'search.html')