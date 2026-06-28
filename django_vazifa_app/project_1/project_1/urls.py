"""
URL configuration for project_1 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from products.views import product_list,product_detail
from orders.views import create_order,order_history
from customers.views import customer_profil,customer_dashbord
urlpatterns = [
    path('admin/', admin.site.urls),
    path('mahsulotlar', product_list),
    path('mahsulot-haqida', product_detail),
    path('buyurtmalar', create_order),
    path('buyurtma-tarixi', order_history),
    path('mijoz', customer_profil),
    path('mijoz_panel', customer_dashbord)
]
