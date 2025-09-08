from django.shortcuts import render
from django.http import HttpResponse
from .models import Search

# Create your views here.
def home(request):
    return render(request,'index.html')


def search(request):
    if request.method == 'POST':
        queryFromForm =  request.POST['q']
        search_entry =  Search(query=queryFromForm)
        search_entry.save()
    return render(request,'search.html')