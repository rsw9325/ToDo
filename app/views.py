from django.shortcuts import render,redirect
from .models import *

# Create your views here.
def index(request):
    tasks = Task.objects.all()

    return render(request, 'index.html', {'tasks': tasks})

def confirm(request, task_id):
    tasks = Task.objects.all()
    return render(request, 'index.html', {'tasks': tasks, 'delete': True, 'task_id': int(task_id)})

def toggle_complete(request, task_id):
    task = Task.objects.get(id=task_id)
    task.completed = not task.completed
    task.save()
    return redirect('index')

def delete(request, task_id):
    task = Task.objects.get(id = task_id)
    task.delete()
    return redirect('index')

def edit(request, task_id):
    task = Task.objects.get(id = task_id)
    
    if request.method == 'POST':
        task.title = request.POST.get('title')
        task.description = request.POST.get('description')
        task.due_date = request.POST.get('due_date')
        task.due_time = request.POST.get('due_time')
        task.save()
        return redirect('index')
    return render(request, 'edit.html', {'task': task})

def add(request):
    
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        due_date = request.POST.get('due_date')
        due_time = request.POST.get('due_time')
        task = Task.objects.create(title = title, description = description, due_date = due_date, due_time = due_time)
        return redirect('index')
    return render(request, 'add.html')