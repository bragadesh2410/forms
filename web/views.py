# app_name/views.py
from django.shortcuts import render, redirect
from .forms import PersonForm

def create_person(request):
    if request.method == 'POST':
        form = PersonForm(request.POST)
        if form.is_valid():
            form.save()   # works if it's a ModelForm
            return redirect('success')  # create a success page / URL
    else:
        form = PersonForm()

    return render(request, 'create_person.html', {'form': form})

def success(request):
    return render(request, 'success.html')
