from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('product/<int:id>',views.get_product,name="pname"),
    path('a', views.home1, name='home1'),
]

