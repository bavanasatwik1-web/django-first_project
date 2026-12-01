from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from django.shortcuts import render

from myapp.models import Product


# Create your views here.
def home(request):
    # return HttpResponse("Welcome to My Django Application!")
    # p1=Product.objects.all()
    # return render(request,'home.html',{'Products':p1})
    p1=Product.objects.all()

    return render(request,'home.html',{'Product1':p1})
def about(request):
    return HttpResponse("About")
def get_product(request,id):
    p2=Product.objects.get(id=id)
    return render (request,'product.html',{'p':p2})


def home1(request):
    # return HttpResponse("Welcome to My Django Application!")
    # p1=Product.objects.all()
    # return render(request,'home.html',{'Products':p1})
    p1=Product.objects.all()

    return render(request,'p2.html',{'Product1':p1})