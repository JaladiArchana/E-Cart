from django.urls import path
from . import views
urlpatterns=[
    path('add-cart/<int:pk>/',views.addtocart,name='addcart'),
    path('view-cart/',views.viewcart,name='viewcart'),
    path('update-cart/<int:pk>/', views.updatecart, name='updatecart'),
]