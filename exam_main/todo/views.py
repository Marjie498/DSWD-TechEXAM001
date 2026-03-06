from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login, logout
from .models import Todo

#VIEW ALL TASK
def todo_list(request):
    todo = Todo.objects.all()
    return render(request, 'list.html', {'todos': todo})

#ADD TASK
def add_task(request):
    if request.method == 'POST':
        task_name = request.POST['task_name']
        task_description = request.POST['task_description']
        task_assigned = request.POST['task_assigned']
        Todo.objects.create(task_name=task_name, task_description=task_description, task_assigned=task_assigned)
        return redirect('todo_list')
    return render(request, 'add.html')

#VIEW TASK DETAILS
def task_detail(request, id):
    todo = get_object_or_404(Todo, id=id)
    return render(request, 'detail.html', {'todo': todo})

#UPDATE TASK
def update_task(request, id):
    todo = get_object_or_404(Todo, id=id)
    if request.method == 'POST':
        todo.task_name = request.POST['task_name']
        todo.task_description = request.POST['task_description']
        todo.task_assigned = request.POST['task_assigned']
        todo.save()
        return redirect('todo_list')
    return render(request, 'update.html', {'todo': todo})

#DELETE TASK
def delete_task(request, id):
    todo = get_object_or_404(Todo, id=id)
    todo.delete()

    return redirect('todo_list')

#LOGIN VIEW
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('todo_list')
        else:
            error = 'Invalid username or password.'
            return render(request, 'login.html', {'error': error})
    return render(request, 'login.html')

#LOGOUT VIEW
def logout_view(request):
    logout(request)
    return redirect('todo_list')

#USER REGISTRATION
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('todo_list')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

# Create your views here.