from django.shortcuts import render,redirect
from django.views import View
from cart.models import Cart,CartItem
from .models import Order, OrderItem

# Create your views here.
class CheckoutView(View):
    def get(self, request):
        return render(request, 'orders/checkout.html')

    def post(self, request):
        cartobj = Cart.objects.get(user=request.user)
        cartitems = CartItem.objects.filter(cart=cartobj)

        orderobj = Order.objects.create(
            user=request.user,
            status='Success'
        )

        total = 0

        for item in cartitems:
            amount = item.product.price * item.qty

            OrderItem.objects.create(
                order=orderobj,
                product=item.product,
                quantity=item.qty,
                amount=amount
            )

            total += amount
            item.delete()

        orderobj.totalamount = total
        orderobj.save()

        cartobj.delete()

        return redirect('generatebill', ordno=orderobj.orderno)
class GenerateBillView(View):
    def get(self, request, ordno):
        orderobj = Order.objects.get(orderno=ordno)
        orderitems = OrderItem.objects.filter(order=orderobj)

        return render(request, 'orders/bill.html', {
            'orderitems': orderitems,
            'order': orderobj
        })