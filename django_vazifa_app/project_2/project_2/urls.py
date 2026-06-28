"""
URL configuration for project_2 project.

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
from table.views import table_list,book_table
from menu.views import menu_categories,dish_detail
from payments.views import checkout,paymet_history
urlpatterns = [
    path('admin/', admin.site.urls),
    path('stollar/', table_list),
    path('stol_band_qilish/', book_table),
    path('menu/', menu_categories),
    path('menular/', dish_detail),
    path('tolov/', checkout),
    path('tolov/tarixi/', paymet_history)
]
