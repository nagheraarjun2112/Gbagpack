"""
URL configuration for Gbackpack project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from gbackpackapp import views
from django.conf import settings
from django.conf.urls.static import static

# Adds site header, site title, index title to the admin side.
admin.site.site_header = 'Geeks For Geeks'
admin.site.site_title = 'GFG'
admin.site.index_title = 'Welcome Geeks'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index),
    path('shop',views.shop),
    path('blog',views.blog),
    path('contact',views.contact),
    path('myaccount',views.myaccount),
    path('data', views.data),
    path('addtocart/<str:id>', views.addtocart),
    path('cart',views.cart),
    path('deletecart/<str:id>',views.deletecart),
    path('incrementcart/<str:id>',views.incrementcart),
    path('decrementcart/<str:id>',views.decrementcart),
    path('dont',views.dont),
    path('data1', views.data1),
    path('logincheck', views.logincheck),




]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,
                          document_root=settings.MEDIA_ROOT)