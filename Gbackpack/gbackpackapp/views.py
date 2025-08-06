from django.shortcuts import render,HttpResponse,redirect
from django.http import JsonResponse
from django.contrib import messages
from gbackpackapp.models import *


# Create your views here.

def index(request):
    return render(request, "index.html")

def shop(request):
    data = list(ImageData.objects.values())  # Converts queryset to list of dictionaries
    # return JsonResponse(data, safe=False)
    return render(request,"shop.html",{'obj':data})
    
def blog(request):
    return render(request,"blog.html")
def contact(request):
    return render(request,"contact.html")
def myaccount(request):
    return render(request,"myaccount.html")

def cart(request):
    return render(request,"cart.html")
def dont(request):
    return render(request,"dont.html")



def data(request):
    if request.method == "POST":
        a=request.POST.get('nm')
        b=request.POST.get('ln')
        c=request.POST.get('emil')
        d=request.POST.get('msg')

        obj=UserData(name=a, lastname=b, email=c, message=d )
        obj.save()
        messages.success(request, "Contact submitted success...")

    return redirect("/contact")    

def addtocart(request,id):
    obj=ImageData.objects.get(id=id)

    obj2=CartModel.objects.filter(name=obj.name)

    if(obj2):
        obj2[0].quantity = obj2[0].quantity+1
        obj2[0].subtotal = obj2[0].subtotal + obj2[0].price
        obj2[0].save()
    else:
        obj3=CartModel(image=obj.image, name=obj.name, price= obj.price, quantity=1, subtotal=obj.price)
        obj3.save()

    return redirect("/shop")

def deletecart(request,id):
    obj=CartModel.objects.get(id=id)
    obj.delete()
    return redirect("/cart")

def incrementcart(request,id):
    obj=CartModel.objects.get(id=id)
    
    obj.quantity = obj.quantity+1
    obj.subtotal = obj.subtotal + obj.price
    obj.save()
    return redirect("/cart")


def decrementcart(request, id):
    obj = CartModel.objects.get(id=id)

    if obj.quantity <= 1:
        obj.delete()
    else:
        obj.quantity -= 1
        obj.subtotal -= obj.price
        obj.save()
          
    return redirect("/cart")

def data1(request):
    a=request.POST.get('nm')
    b=request.POST.get('email')
    c=request.POST.get('pass')

    obj=UserData1(name=a, email=b, password=c)
    obj.save()

    return redirect("/myaccount")

def logincheck(request):
    a=request.POST.get('nm')
    b=request.POST.get('pwd')

    b = int(b)

    data=UserData1.objects.all()

    isRegister = False

    for i in data : 
        if a == i.name and b == i.password:
            isRegister=True

    if isRegister :
        
        return redirect("/")
    else:
        
        return redirect("/myaccount")





 