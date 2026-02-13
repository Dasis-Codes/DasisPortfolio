from django.shortcuts import render,HttpResponse
from port.models import Contact

# Create your views here.
from django.shortcuts import render, redirect
from port.models import Contact

def base(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        text = request.POST.get('text')

        if name and email and phone and text:
            Contact.objects.create(
                name=name,
                email=email,
                phone=phone,
                text=text
            )
            return redirect('base') 

    return render(request, 'base.html')
