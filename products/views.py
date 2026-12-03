from django.shortcuts import render
from django.http import HttpResponse
from .models import Product
from django.contrib.auth.decorators import login_required
# Create your views here.
@login_required(login_url='login')
def home(request):
    if request.method=='GET':
        #select*from product
        prds=Product.objects.all()
        return render(request,'products/home.html',{'products':prds})
def detailpage(request,pk):
    if request.method=='GET':
        #select*from product where prdno=pk
        prd=Product.objects.get(prdno=pk)
    return render(request,'products/detail.html',{'product':prd})
