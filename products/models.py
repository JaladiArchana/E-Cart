from django.db import models

# Create your models here.
#create table product(prdno int,prdname varchar(20),price int,stock int)
#in mysql table is craeted like products_product(class name_table name)
class Catogery(models.Model):
    catid=models.IntegerField(primary_key=True)
    catname=models.CharField(max_length=20)
    def __str__(self):
        return self.catname

class Product(models.Model):
    prdno=models.IntegerField(primary_key=True)#every model should contain Primary key
    prdname=models.CharField(max_length=20)
    price=models.IntegerField()
    stock=models.IntegerField()
    catogery=models.ForeignKey(Catogery,null=True,on_delete=models.SET_NULL)#cascade-if parent record deleted, delete child record also #SET_NULL-if parent record deleted, child records become null not delete
    picture=models.ImageField(upload_to='images/',null=True)
    def __str__(self):
        return self.prdname