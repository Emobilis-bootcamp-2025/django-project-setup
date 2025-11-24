from django.shortcuts import render
from django.contrib import messages
from . import models

# Create your views here.
def index(request):
    if request.method == "POST":
        brand = request.POST['brand']
        model = request.POST['model']
        price = request.POST['price']
        stock = request.POST['stock']

        # Create and save a new Phone instance
        new_phone = models.Phone(
            brand=brand,
            model=model,
            price=price,
            stock=stock
        )
        if models.Phone.objects.filter(brand=brand, model=model).exists():
            messages.info(request, "Phone already exists.")
            return render(request, 'index.html', {'messages': messages})
        new_phone.save()
        messages.success(request, "Phone added successfully.")
        return render(request, 'index.html', {'messages': messages})
    else:
        return render(request, 'index.html', {})