from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio_live_side, name='inicio_live_side'),
    path('agregar_paciente/', views.agregar_paciente, name='agregar_paciente'),
    path('ver_pacientes/', views.ver_pacientes, name='ver_pacientes'),
    path('actualizar_paciente/<int:id>/', views.actualizar_paciente, name='actualizar_paciente'),
    path('realizar_actualizacion_paciente/<int:id>/', views.realizar_actualizacion_paciente, name='realizar_actualizacion_paciente'),
    path('borrar_paciente/<int:id>/', views.borrar_paciente, name='borrar_paciente'),
    path('agregar_terapeuta/', views.agregar_terapeuta, name='agregar_terapeuta'),
    path('ver_terapeuta/', views.ver_terapeuta, name='ver_terapeuta'),
    path('actualizar_terapeuta/<int:id>/', views.actualizar_terapeuta, name='actualizar_terapeuta'),
    path('realizar_actualizacion_terapeuta/<int:id>/', views.realizar_actualizacion_terapeuta, name='realizar_actualizacion_terapeuta'),
    path('borrar_terapeuta/<int:id>/', views.borrar_terapeuta, name='borrar_terapeuta'),
    path('ver_terapias/', views.ver_terapias, name='ver_terapias'),
    path('agregar_terapia/', views.agregar_terapia, name='agregar_terapia'),
    path('actualizar_terapia/<int:id>/', views.actualizar_terapia, name='actualizar_terapia'),
    path('realizar_actualizacion_terapia/<int:id>/', views.realizar_actualizacion_terapia, name='realizar_actualizacion_terapia'),
    path('borrar_terapia/<int:id>/', views.borrar_terapia, name='borrar_terapia'),
]

