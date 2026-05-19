from django.shortcuts import render, redirect,get_object_or_404
from .models import task
from .forms import TaskForm
from django.contrib import messages

def task_list(request):
    tasks = task.objects.all().order_by('-created')
    form=TaskForm()
    return render(request, 'task_list.html', {'tasks': tasks,'form':form})
   

def add_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Task added successfully!')
    return redirect('task_list')

def edit_task(request, pk): 
    obj = get_object_or_404(task,pk=pk)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, 'Task updated successfully!')
            return redirect('task_list')
    else:
        form = TaskForm(instance=obj)
    return render(request, 'edit_task.html', {'form': form ,'task':obj})

def task_delete(request, pk):
    obj = get_object_or_404(task, pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'Task deleted successfully!')
    return redirect('task_list')

def task_toggle(request, pk):
    obj          = get_object_or_404(task, pk=pk)
    obj.completed = not obj.completed
    obj.save()
    return redirect('task_list')
