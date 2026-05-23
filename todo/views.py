from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Task
from .forms import TaskForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

# ==============================
# Register (Signup)
# ==============================
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('task_list')  # 👈 fixed redirect name
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})


# ==============================
# Show all tasks
# ==============================
@login_required
def task_list(request):
    tasks = Task.objects.filter(user=request.user)
    return render(request, 'task_list.html', {'tasks': tasks})


# ==============================
# Add a new task
# ==============================
@login_required
def add_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('task_list')  # 👈 fixed redirect name
    else:
        form = TaskForm()
    return render(request, 'add_task.html', {'form': form})


# ==============================
# Edit existing task
# ==============================
@login_required
def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list')  # 👈 fixed redirect name
    else:
        form = TaskForm(instance=task)
    return render(request, 'edit_task.html', {'form': form})


# ==============================
# Delete task
# ==============================
@login_required
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.delete()
    return redirect('task_list')  # 👈 fixed redirect name


# ==============================
# Toggle task completion
# ==============================
@login_required
def toggle_complete(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.completed = not task.completed
    task.save()
    return redirect('task_list')  # 👈 fixed redirect name
