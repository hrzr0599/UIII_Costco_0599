from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import Usuario

def inicio_costco(request):
    return render(request, 'inicio.html')

# Mostrar formulario para agregar usuario y procesar POST
def agregar_usuario(request):
    if request.method == 'POST':
        nombre_usuario = request.POST.get('nombre_usuario', '').strip()
        email = request.POST.get('email', '').strip()
        nombre = request.POST.get('nombre', '').strip()
        apellido = request.POST.get('apellido', '').strip()
        direccion = request.POST.get('direccion', '').strip()
        telefono = request.POST.get('telefono', '').strip()

        usuario = Usuario(
            nombre_usuario=nombre_usuario,
            email=email,
            nombre=nombre,
            apellido=apellido,
            direccion=direccion,
            telefono=telefono
        )
        usuario.save()
        return redirect('ver_usuario')
    # GET -> mostrar formulario
    return render(request, 'usuario/agregar_usuario.html')

# Ver lista de usuarios
def ver_usuario(request):
    usuarios = Usuario.objects.all().order_by('-fecha_registro')
    return render(request, 'usuario/ver_usuario.html', {'usuarios': usuarios})

# Mostrar formulario de actualización (carga datos)
def actualizar_usuario(request, usuario_id):
    usuario = get_object_or_404(Usuario, id=usuario_id)
    return render(request, 'usuario/actualizar_usuario.html', {'usuario': usuario})

# Procesar actualización (POST)
def realizar_actualizacion_usuario(request, usuario_id):
    usuario = get_object_or_404(Usuario, id=usuario_id)
    if request.method == 'POST':
        usuario.nombre_usuario = request.POST.get('nombre_usuario', usuario.nombre_usuario).strip()
        usuario.email = request.POST.get('email', usuario.email).strip()
        usuario.nombre = request.POST.get('nombre', usuario.nombre).strip()
        usuario.apellido = request.POST.get('apellido', usuario.apellido).strip()
        usuario.direccion = request.POST.get('direccion', usuario.direccion).strip()
        usuario.telefono = request.POST.get('telefono', usuario.telefono).strip()
        usuario.save()
        return redirect('ver_usuario')
    return redirect('actualizar_usuario', usuario_id=usuario_id)

# Confirmar y borrar usuario
def borrar_usuario(request, usuario_id):
    usuario = get_object_or_404(Usuario, id=usuario_id)
    if request.method == 'POST':
        usuario.delete()
        return redirect('ver_usuario')
    return render(request, 'usuario/borrar_usuario.html', {'usuario': usuario})