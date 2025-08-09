from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from .forms import TaskForm
from .models import Task
from django.utils import timezone
from django.contrib.auth.decorators import login_required

# Create your views here.

def home(request):
    return render(request, 'home.html')

def signup(request):
    if request.method == 'GET':
        print("Método GET: mostrar formulario")
        return render(request, 'signup.html', {'form': UserCreationForm()})

    print("Método POST: procesar formulario")
    form = UserCreationForm(request.POST)

    if form.is_valid():
        print("Formulario válido")

        nombre_completo = request.POST.get('nombre_completo', '').strip()
        telefono = request.POST.get('telefono', '').strip()
        direccion = request.POST.get('direccion', '').strip()

        if not nombre_completo or not telefono or not direccion:
            print("Campos vacíos personalizados")
            messages.error(request, 'Todos los campos son obligatorios.')
            return render(request, 'signup.html', {'form': form})

        try:
            partes_nombre = nombre_completo.split(' ', 1)
            first_name = partes_nombre[0]
            last_name = partes_nombre[1] if len(partes_nombre) > 1 else ''

            user = form.save(commit=False)
            user.first_name = first_name
            user.last_name = last_name
            user.email = request.POST.get('email')
            user.save()

            Task.objects.create(
                user=user,
                telefono=telefono,
                dirrecion=direccion,
                nombre_completo=nombre_completo
            )

            login(request, user)
            messages.success(request, '¡Registro exitoso!')
            print("Redirigiendo a 'task'")
            return redirect('task')

        except Exception as e:
            print("Error al crear usuario:", str(e))
            messages.error(request, 'Ocurrió un error al crear el usuario: ' + str(e))
            return render(request, 'signup.html', {'form': form})

    else:
        print("Formulario inválido")
        messages.error(request, 'Corrige los errores del formulario.')
        return render(request, 'signup.html', {'form': form})

        
@login_required
def task(request):
    tasks = Task.objects.filter(user=request.user, datecomplete__isnull=True)
    return render(request, 'task.html', {'tasks': tasks})

@login_required
def task_completed(request):
    tasks = Task.objects.filter(user=request.user, datecomplete__isnull=False).order_by
    ('-datecomplete')
    return render(request, 'task.html', {'tasks': tasks})

@login_required
def create_task(request):
    
    if request.method == 'GET':
        return render (request, 'create_task.html', {
        'form': TaskForm
    })
    
    else:
        try:
            form = TaskForm(request.POST)
            new_task = form.save(commit=False)
            new_task.user = request.user
            new_task.save()
            return redirect('task')
        except ValueError:
            return render (request, 'create_task.html', {
            'error': 'Por favor proporciona datos validos'
            })

@login_required      
def task_detail(request, task_id):
    if request.method == 'GET':
        task = get_object_or_404(Task, pk=task_id, user=request.user)
        form = TaskForm(instance=task)
        return render(request,'task_detail.html', {'task': task, 'form': form})
    else:
        try:
            task = get_object_or_404(Task, pk=task_id, user=request.user)
            form = TaskForm(request.POST, instance = task)
            form.save()
            return redirect('task')
        except ValueError:
            return render(request, 'task_detail.html', {'task': task, 'form': form, 'error': "Error al actualizar"}) # type: ignore

@login_required
def complete_task(request, task_id):
    task = get_object_or_404(Task, pk=task_id, user=request.user)
    if request.method == 'POST':
        task.datecomplete = timezone.now()
        task.save()
        return redirect('task')
  
@login_required
def delete_task(request, task_id):
    task = get_object_or_404(Task, pk=task_id, user=request.user)
    task = Task.objects.filter(user=request.user, datecomplete__isnull=False).order_by('-datecomplete')
    if request.method == 'POST':
        task.delete()
        return redirect('task')


@login_required
def signout(request):
    logout(request)
    return redirect('home')

def signin(request):
    if request.method == 'GET':
        return render(request, 'signin.html', {
        'form': AuthenticationForm
    })
    else:
        user = authenticate(request, username=request.POST['username'], password=request.POST['password'])
        if user is None:
           return render(request, 'signin.html', {
        'form': AuthenticationForm,
        'error': 'Usuario o contraseña incorrecta'
    })
        else: 
             login(request, user)
             return redirect('task')
