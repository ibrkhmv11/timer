from django.shortcuts import render , redirect
from .models import ChronoHub
from .form import ChronoHubForm
# Create your views here.
def krish(request):
    return render(request, 'kirish.html')

def list(request):
    timer = ChronoHub.objects.all()
    return render(request, 'royhat.html', context = {'timer': timer})

def add(request):
    form = ChronoHubForm()
    if request.method == 'POST':
        form = ChronoHubForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list')
        else:
            print(form.errors)
    return render(request, 'add.html', context = {'form': form})

def update(request , id ):
    timer = ChronoHub.objects.get(id = id)
    form = ChronoHubForm(instance = timer)
    if request.method == 'POST':
        form = ChronoHubForm(request.POST , instance = timer)
        if form.is_valid():
            form.save()
            return redirect('list')
        else:
            print(form.errors)
    return render(request, 'update.html', context = {'form': form})

def delete(request, id):
    timer = ChronoHub.objects.get(id = id)
    if request.method == 'POST':
        timer.delete()
        return redirect('list')
    return render(request, 'delete.html', context = {'timer': timer})

def detele(request , id ):
    timer = ChronoHub.objects.get(id = id)
    return render(request, 'detele.html', context = {'timer': timer})





