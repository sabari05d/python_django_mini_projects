from django.shortcuts import render, redirect
from .models import Task

# Create your views here.


def index(request):
    if request.method == 'POST':
        title = request.POST.get('title')

        if title:
            Task.objects.create(title=title)
            return redirect('/todo')

    tasks = Task.objects.all().order_by('-created_at')
    return render(request, 'index.html', {'tasks': tasks})


def delete_task(request, task_id):
    Task.objects.get(id=task_id).delete()
    return redirect('/todo')


def toggle_complete(request, task_id):
    task = Task.objects.get(id=task_id)
    task.completed = not task.completed
    task.save()
    return redirect('/todo')
