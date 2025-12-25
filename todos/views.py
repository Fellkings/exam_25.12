from django.shortcuts import render, redirect

def task_list(request):
    from .models import Task
    tasks = Task.objects.all().order_by('-created_at')
    return render(request, 'todos/task_list.html', {'tasks': tasks})

def task_create(request):
    """Создание новой задачи"""
    # Импортируем формы и модели ВНУТРИ функции
    from .forms import TaskForm
    from .models import Task
    
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm()
    
    return render(request, 'todos/task_form.html', {'form': form})