from django.urls import path
from . import views

urlpatterns = [
    path('consultar_comentarios/', views.consultar_comentarios, name='consultar_comentarios'),
    path('editar_comentario/<int:id>/', views.editar_comentario, name='editar_comentario'),
    path('eliminar_comentario/<int:id>/', views.eliminar_comentario, name='eliminar_comentario'),
    path('seguridad/', views.seguridad, name='seguridad'),
    path('formEditarComentario/<int:id>/', views.consultarComentarioIndividual, name='ConsultaIndividual'),
    path('editarComentario/<int:id>/', views.editarComentarioContacto, name='Editar'),
]
