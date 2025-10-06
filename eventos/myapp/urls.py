from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('registrar_evento/', views.registrar_evento, name='registrar_evento'),
    path('confirmacion/', views.confirmacion, name='confirmacion'),
    path('eliminar_evento/<int:evento_id>/', views.eliminar_evento, name='eliminar_evento'),
    path('eventos/', views.listar_eventos, name='listar_eventos'),
    path('eventos/<int:evento_id>/', views.detalle_evento, name='detalle_evento'),
    path('eventos/<int:evento_id>/editar/', views.editar_evento, name='editar_evento'),
]