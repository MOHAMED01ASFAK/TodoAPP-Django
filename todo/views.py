from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm

def home(request):
    tasks = Task.objects.all()

    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = TaskForm()

    context = {
        'tasks': tasks,
        'form': form,
    }

    return render(request, 'todo/home.html', context)


# NEW FUNCTION
def delete_task(request, id):
    task = get_object_or_404(Task, id=id)
    task.delete()
    return redirect('/')
