from django.db import models
from django.contrib.auth.models import User
from products.models import Product
# Create your models here.
class Cart(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    cartid=models.AutoField(primary_key=True)

class CartItem(models.Model):
    cartitemno = models.AutoField(primary_key=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, null=True)
    qty = models.IntegerField()
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, null=True)

