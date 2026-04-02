from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse

from .models import About as AboutModel

# Create your views here.
def Home(request):

    if(request.method == 'POST'):
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        phone = request.POST.get('phone')

        AboutModel.objects.create(
            name=name,
            email=email,
            password=password,
            phone=phone
            )

        #print(name,email,password,phone)
    #return render(request,'core/About.html',{'name':name,'email':email,'password':password,'phone':phone})
        return redirect('/about')

    return render(request,'core/Home.html')

def About(request):

    result=AboutModel.objects.all()
    return render(request,'core/About.html',{'data':result})

def delete(request,id):
    
    

    result=get_object_or_404(AboutModel,id=id)
    result.delete()
    #return HttpResponse('Delete')
    return redirect('/about')

def edit(request,id):

    if(request.method == 'POST'):
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        phone = request.POST.get('phone')

        user = get_object_or_404(AboutModel,id=id)
        user.name = name
        user.email = email
        user.password = password
        user.phone = phone
        user.save()

        return redirect('/about')

    user = get_object_or_404(AboutModel,id=id)

    #return HttpResponse('Edit')
    return render(request,'core/edit.html',{'user':user})

def Services(request):
    return render(request,'core/Services.html')

def Contact(request):
    return render(request,'core/Contact.html')