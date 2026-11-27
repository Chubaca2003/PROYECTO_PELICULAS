from django.urls import path, include
from rest_framework import routers
from peliculas_app import views

# =====================================================================
# API REST
# =====================================================================

# El Router genera automáticamente las urls de cada ModelViewSet:
#   /api/<recurso>/        -> GET (list)     y POST (create)
#   /api/<recurso>/<pk>/   -> GET (retrieve), PUT, PATCH y DELETE
enrutador = routers.DefaultRouter()

enrutador.register(r'paises', views.PaisViewSet)
enrutador.register(r'generos', views.GeneroViewSet)
enrutador.register(r'idiomas', views.IdiomaViewSet)
enrutador.register(r'clasificaciones', views.ClasificacionViewSet)
enrutador.register(r'estados', views.EstadoViewSet)
enrutador.register(r'productoras', views.ProductoraViewSet)
enrutador.register(r'plataformas', views.PlataformaViewSet)
enrutador.register(r'titulos', views.TituloViewSet)
enrutador.register(r'temporadas', views.TemporadaViewSet)
enrutador.register(r'episodios', views.EpisodioViewSet)
enrutador.register(r'personas', views.PersonaViewSet)
enrutador.register(r'roles', views.RolProduccionViewSet)
enrutador.register(r'repartos', views.RepartoViewSet)
enrutador.register(r'usuarios', views.UsuarioViewSet)
enrutador.register(r'criticos', views.CriticoViewSet)
enrutador.register(r'resenas', views.ResenaViewSet)
enrutador.register(r'visualizaciones', views.VisualizacionViewSet)


# =====================================================================
# CRUD web (CBV)
# =====================================================================

# Las cinco vistas de cada entidad se registran con el mismo patrón:
#   /<recurso>/                -> ListView     (<entidad>_lista)
#   /<recurso>/nuevo/          -> CreateView   (<entidad>_crear)
#   /<recurso>/<pk>/           -> DetailView   (<entidad>_detalle)
#   /<recurso>/<pk>/editar/    -> UpdateView   (<entidad>_editar)
#   /<recurso>/<pk>/eliminar/  -> DeleteView   (<entidad>_eliminar)
#
# Los nombres son los que usan las plantillas de crud/ y el método
# get_success_url de CrudMixin, de modo que deben respetar ese patrón.

urlpatterns = [
    # Vista pública de bienvenida
    path('', views.inicio, name='inicio'),

    # API REST
    path('api/', include(enrutador.urls)),

    # Países
    path('paises/', views.PaisListView.as_view(), name='pais_lista'),
    path('paises/nuevo/', views.PaisCreateView.as_view(), name='pais_crear'),
    path('paises/<int:pk>/', views.PaisDetailView.as_view(), name='pais_detalle'),
    path('paises/<int:pk>/editar/', views.PaisUpdateView.as_view(), name='pais_editar'),
    path('paises/<int:pk>/eliminar/', views.PaisDeleteView.as_view(), name='pais_eliminar'),

    # Géneros
    path('generos/', views.GeneroListView.as_view(), name='genero_lista'),
    path('generos/nuevo/', views.GeneroCreateView.as_view(), name='genero_crear'),
    path('generos/<int:pk>/', views.GeneroDetailView.as_view(), name='genero_detalle'),
    path('generos/<int:pk>/editar/', views.GeneroUpdateView.as_view(), name='genero_editar'),
    path('generos/<int:pk>/eliminar/', views.GeneroDeleteView.as_view(), name='genero_eliminar'),

    # Idiomas
    path('idiomas/', views.IdiomaListView.as_view(), name='idioma_lista'),
    path('idiomas/nuevo/', views.IdiomaCreateView.as_view(), name='idioma_crear'),
    path('idiomas/<int:pk>/', views.IdiomaDetailView.as_view(), name='idioma_detalle'),
    path('idiomas/<int:pk>/editar/', views.IdiomaUpdateView.as_view(), name='idioma_editar'),
    path('idiomas/<int:pk>/eliminar/', views.IdiomaDeleteView.as_view(), name='idioma_eliminar'),

    # Clasificaciones
    path('clasificaciones/', views.ClasificacionListView.as_view(), name='clasificacion_lista'),
    path('clasificaciones/nuevo/', views.ClasificacionCreateView.as_view(), name='clasificacion_crear'),
    path('clasificaciones/<int:pk>/', views.ClasificacionDetailView.as_view(), name='clasificacion_detalle'),
    path('clasificaciones/<int:pk>/editar/', views.ClasificacionUpdateView.as_view(), name='clasificacion_editar'),
    path('clasificaciones/<int:pk>/eliminar/', views.ClasificacionDeleteView.as_view(), name='clasificacion_eliminar'),

    # Estados
    path('estados/', views.EstadoListView.as_view(), name='estado_lista'),
    path('estados/nuevo/', views.EstadoCreateView.as_view(), name='estado_crear'),
    path('estados/<int:pk>/', views.EstadoDetailView.as_view(), name='estado_detalle'),
    path('estados/<int:pk>/editar/', views.EstadoUpdateView.as_view(), name='estado_editar'),
    path('estados/<int:pk>/eliminar/', views.EstadoDeleteView.as_view(), name='estado_eliminar'),

    # Productoras
    path('productoras/', views.ProductoraListView.as_view(), name='productora_lista'),
    path('productoras/nuevo/', views.ProductoraCreateView.as_view(), name='productora_crear'),
    path('productoras/<int:pk>/', views.ProductoraDetailView.as_view(), name='productora_detalle'),
    path('productoras/<int:pk>/editar/', views.ProductoraUpdateView.as_view(), name='productora_editar'),
    path('productoras/<int:pk>/eliminar/', views.ProductoraDeleteView.as_view(), name='productora_eliminar'),

    # Plataformas
    path('plataformas/', views.PlataformaListView.as_view(), name='plataforma_lista'),
    path('plataformas/nuevo/', views.PlataformaCreateView.as_view(), name='plataforma_crear'),
    path('plataformas/<int:pk>/', views.PlataformaDetailView.as_view(), name='plataforma_detalle'),
    path('plataformas/<int:pk>/editar/', views.PlataformaUpdateView.as_view(), name='plataforma_editar'),
    path('plataformas/<int:pk>/eliminar/', views.PlataformaDeleteView.as_view(), name='plataforma_eliminar'),

    # Títulos
    path('titulos/', views.TituloListView.as_view(), name='titulo_lista'),
    path('titulos/nuevo/', views.TituloCreateView.as_view(), name='titulo_crear'),
    path('titulos/<int:pk>/', views.TituloDetailView.as_view(), name='titulo_detalle'),
    path('titulos/<int:pk>/editar/', views.TituloUpdateView.as_view(), name='titulo_editar'),
    path('titulos/<int:pk>/eliminar/', views.TituloDeleteView.as_view(), name='titulo_eliminar'),

    # Temporadas
    path('temporadas/', views.TemporadaListView.as_view(), name='temporada_lista'),
    path('temporadas/nuevo/', views.TemporadaCreateView.as_view(), name='temporada_crear'),
    path('temporadas/<int:pk>/', views.TemporadaDetailView.as_view(), name='temporada_detalle'),
    path('temporadas/<int:pk>/editar/', views.TemporadaUpdateView.as_view(), name='temporada_editar'),
    path('temporadas/<int:pk>/eliminar/', views.TemporadaDeleteView.as_view(), name='temporada_eliminar'),

    # Episodios
    path('episodios/', views.EpisodioListView.as_view(), name='episodio_lista'),
    path('episodios/nuevo/', views.EpisodioCreateView.as_view(), name='episodio_crear'),
    path('episodios/<int:pk>/', views.EpisodioDetailView.as_view(), name='episodio_detalle'),
    path('episodios/<int:pk>/editar/', views.EpisodioUpdateView.as_view(), name='episodio_editar'),
    path('episodios/<int:pk>/eliminar/', views.EpisodioDeleteView.as_view(), name='episodio_eliminar'),

    # Personas
    path('personas/', views.PersonaListView.as_view(), name='persona_lista'),
    path('personas/nuevo/', views.PersonaCreateView.as_view(), name='persona_crear'),
    path('personas/<int:pk>/', views.PersonaDetailView.as_view(), name='persona_detalle'),
    path('personas/<int:pk>/editar/', views.PersonaUpdateView.as_view(), name='persona_editar'),
    path('personas/<int:pk>/eliminar/', views.PersonaDeleteView.as_view(), name='persona_eliminar'),

    # Roles de producción
    path('roles/', views.RolProduccionListView.as_view(), name='rol_lista'),
    path('roles/nuevo/', views.RolProduccionCreateView.as_view(), name='rol_crear'),
    path('roles/<int:pk>/', views.RolProduccionDetailView.as_view(), name='rol_detalle'),
    path('roles/<int:pk>/editar/', views.RolProduccionUpdateView.as_view(), name='rol_editar'),
    path('roles/<int:pk>/eliminar/', views.RolProduccionDeleteView.as_view(), name='rol_eliminar'),

    # Repartos
    path('repartos/', views.RepartoListView.as_view(), name='reparto_lista'),
    path('repartos/nuevo/', views.RepartoCreateView.as_view(), name='reparto_crear'),
    path('repartos/<int:pk>/', views.RepartoDetailView.as_view(), name='reparto_detalle'),
    path('repartos/<int:pk>/editar/', views.RepartoUpdateView.as_view(), name='reparto_editar'),
    path('repartos/<int:pk>/eliminar/', views.RepartoDeleteView.as_view(), name='reparto_eliminar'),

    # Usuarios
    path('usuarios/', views.UsuarioListView.as_view(), name='usuario_lista'),
    path('usuarios/nuevo/', views.UsuarioCreateView.as_view(), name='usuario_crear'),
    path('usuarios/<int:pk>/', views.UsuarioDetailView.as_view(), name='usuario_detalle'),
    path('usuarios/<int:pk>/editar/', views.UsuarioUpdateView.as_view(), name='usuario_editar'),
    path('usuarios/<int:pk>/eliminar/', views.UsuarioDeleteView.as_view(), name='usuario_eliminar'),

    # Críticos
    path('criticos/', views.CriticoListView.as_view(), name='critico_lista'),
    path('criticos/nuevo/', views.CriticoCreateView.as_view(), name='critico_crear'),
    path('criticos/<int:pk>/', views.CriticoDetailView.as_view(), name='critico_detalle'),
    path('criticos/<int:pk>/editar/', views.CriticoUpdateView.as_view(), name='critico_editar'),
    path('criticos/<int:pk>/eliminar/', views.CriticoDeleteView.as_view(), name='critico_eliminar'),

    # Reseñas
    path('resenas/', views.ResenaListView.as_view(), name='resena_lista'),
    path('resenas/nuevo/', views.ResenaCreateView.as_view(), name='resena_crear'),
    path('resenas/<int:pk>/', views.ResenaDetailView.as_view(), name='resena_detalle'),
    path('resenas/<int:pk>/editar/', views.ResenaUpdateView.as_view(), name='resena_editar'),
    path('resenas/<int:pk>/eliminar/', views.ResenaDeleteView.as_view(), name='resena_eliminar'),

    # Visualizaciones
    path('visualizaciones/', views.VisualizacionListView.as_view(), name='visualizacion_lista'),
    path('visualizaciones/nuevo/', views.VisualizacionCreateView.as_view(), name='visualizacion_crear'),
    path('visualizaciones/<int:pk>/', views.VisualizacionDetailView.as_view(), name='visualizacion_detalle'),
    path('visualizaciones/<int:pk>/editar/', views.VisualizacionUpdateView.as_view(), name='visualizacion_editar'),
    path('visualizaciones/<int:pk>/eliminar/', views.VisualizacionDeleteView.as_view(), name='visualizacion_eliminar'),
]
