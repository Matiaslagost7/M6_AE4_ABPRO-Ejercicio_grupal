from django.shortcuts import render, redirect
from .models import Evento, Participante
from django.forms import modelformset_factory
from .forms import EventoForm, ParticipanteFormSet

def index(request):
    return render(request, 'index.html')

def registrar_evento(request):
    error_participantes = None

    if request.method == 'POST':
        evento_form = EventoForm(request.POST)
        participante_formset = ParticipanteFormSet(request.POST, prefix='participantes')

        if evento_form.is_valid():
            # Guardar el evento primero
            evento = evento_form.save()

            # Validar que al menos un participante tenga datos
            participantes_validos = False
            for form in participante_formset:
                if form.is_valid() and form.has_changed() and form.cleaned_data.get('nombre') and form.cleaned_data.get('correo'):
                    participantes_validos = True
                    break

            if participantes_validos:
                # Guardar los participantes
                for form in participante_formset:
                    if form.is_valid() and form.has_changed() and form.cleaned_data.get('nombre') and form.cleaned_data.get('correo'):
                        participante = form.save(commit=False)
                        participante.evento = evento  # Asignar el evento al participante
                        participante.save()
                return render(request, 'confirmacion.html', {'evento': evento})
            else:
                # Eliminar el evento si no hay participantes válidos
                evento.delete()
                error_participantes = "Debe registrar al menos un participante con nombre y correo válidos."
    else:
        evento_form = EventoForm()
        participante_formset = ParticipanteFormSet(prefix='participantes')

    return render(request, 'registrar_evento.html', {
        'evento_form': evento_form,
        'participante_formset': participante_formset,
        'error_participantes': error_participantes,
        'participantes': participante_formset.forms,
        'evento_id': None
    })

def confirmacion(request):
    return render(request, 'confirmacion.html')

def listar_eventos(request):
    from .models import Evento
    eventos = Evento.objects.all()
    return render(request, 'listar_eventos.html', {'eventos': eventos})

def detalle_evento(request, evento_id):
    from .models import Evento
    evento = Evento.objects.get(id=evento_id)
    participantes = evento.participantes.all()
    return render(request, 'detalle_evento.html', {'evento': evento, 'participantes': participantes})

def eliminar_evento(request, evento_id):
    from .models import Evento
    evento = Evento.objects.get(id=evento_id)
    evento.delete()
    return redirect('listar_eventos')

def editar_evento(request, evento_id):
    from .models import Evento
    evento = Evento.objects.get(id=evento_id)
    error_participantes = None

    if request.method == 'POST':
        evento_form = EventoForm(request.POST, instance=evento)
        participante_formset = ParticipanteFormSet(request.POST, prefix='participantes')

        if evento_form.is_valid():
            evento = evento_form.save()

            participantes_validos = False
            for form in participante_formset:
                if form.is_valid() and form.has_changed() and form.cleaned_data.get('nombre') and form.cleaned_data.get('correo'):
                    participantes_validos = True
                    break

            if participantes_validos:
                # Eliminar participantes existentes y agregar los nuevos
                evento.participantes.all().delete()
                for form in participante_formset:
                    if form.is_valid() and form.has_changed() and form.cleaned_data.get('nombre') and form.cleaned_data.get('correo'):
                        participante = form.save(commit=False)
                        participante.evento = evento
                        participante.save()
                return render(request, 'confirmacion.html', {'evento': evento})
            else:
                error_participantes = "Debe registrar al menos un participante con nombre y correo válidos."
    else:
        evento_form = EventoForm(instance=evento)
        participantes_iniciales = [{'nombre': p.nombre, 'correo': p.correo} for p in evento.participantes.all()]
        participante_formset = ParticipanteFormSet(initial=participantes_iniciales, prefix='participantes')

    return render(request, 'registrar_evento.html', {
        'evento_form': evento_form,
        'participante_formset': participante_formset,
        'error_participantes': error_participantes,
        'participantes': participante_formset.forms,
        'evento_id': evento.id
    })