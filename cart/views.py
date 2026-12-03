from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Cart,CartItem
from products.models import Product

# Create your views here.
def addtocart(request,pk):
    if request.method=='POST':
        pqty=int(request.POST['qty'])
        cart=Cart.objects.filter(user=request.user)
        prdobj=Product.objects.get(prdno=pk)
        if len(cart)==0:
            #insert into cart values(1,vcube);
            cartobj=Cart.objects.create(user=request.user)
            CartItem.objects.create(product=prdobj,qty=pqty, cart=cartobj)
        else:
            CartItem.objects.create(product=prdobj,qty=pqty, cart=list(cart)[0])
        return redirect('viewcart')
def viewcart(request):
    if request.method == 'GET':
        cartobj = Cart.objects.filter(user=request.user).first()

        if cartobj:
            items = CartItem.objects.filter(cart=cartobj)
        else:
            items = []

        return render(request, 'cart/cart.html', {
            'cartitems': items
        })
def updatecart(request, pk):
    if request.method == 'POST':
        item = CartItem.objects.get(cartitemno=pk)

        action = request.POST['action']
        qty = int(item.qty)

        if action == 'increase':
            qty += 1

        elif action == 'decrease':
            qty -= 1

        if qty == 0:
            item.delete()
        else:
            item.qty = qty
            item.save()

    return redirect('viewcart')