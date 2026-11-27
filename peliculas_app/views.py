from django import forms as django_forms
from django.conf import settings
from django.db import models as db_models
from django.shortcuts import render
from django.urls import reverse
from django.utils.formats import date_format
from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from rest_framework import viewsets

from .models import Pais, Genero, Idioma, Clasificacion, Estado, Productora
from .models import Plataforma, Titulo, Temporada, Episodio, Persona
from .models import RolProduccion, Reparto, Usuario, Critico, Resena
from .models import Visualizacion

from .serializer import PaisSerializer, GeneroSerializer, IdiomaSerializer
from .serializer import ClasificacionSerializer, EstadoSerializer
from .serializer import ProductoraSerializer, PlataformaSerializer
from .serializer import TituloSerializer, TemporadaSerializer
from .serializer import EpisodioSerializer, PersonaSerializer
from .serializer import RolProduccionSerializer, RepartoSerializer
from .serializer import UsuarioSerializer, CriticoSerializer, ResenaSerializer
from .serializer import VisualizacionSerializer

from .forms import PaisForm, GeneroForm, IdiomaForm, ClasificacionForm
from .forms import EstadoForm, ProductoraForm, PlataformaForm, TituloForm
from .forms import TemporadaForm, EpisodioForm, PersonaForm, RolProduccionForm
from .forms import RepartoForm, UsuarioForm, CriticoForm, ResenaForm
from .forms import VisualizacionForm


# =====================================================================
# Vista pública
# =====================================================================

# inicio es una vista basada en función (FBV) que entrega la portada.
def inicio(request):
    if not settings.SISTEMA_ABIERTO:
        return render(request, 'no_dispo.html', status=503)
    return render(request, 'index.html')


# =====================================================================
# API REST: vistas basadas en clase (CBV) de Django REST Framework.
# ModelViewSet entrega el CRUD completo para cada clase del modelo:
# GET (list/retrieve), POST (create), PUT (update),
# PATCH (partial_update) y DELETE (destroy).
# =====================================================================

class PaisViewSet(viewsets.ModelViewSet):
    queryset = Pais.objects.all()
    serializer_class = PaisSerializer

class GeneroViewSet(viewsets.ModelViewSet):
    queryset = Genero.objects.all()
    serializer_class = GeneroSerializer

class IdiomaViewSet(viewsets.ModelViewSet):
    queryset = Idioma.objects.all()
    serializer_class = IdiomaSerializer

class ClasificacionViewSet(viewsets.ModelViewSet):
    queryset = Clasificacion.objects.all()
    serializer_class = ClasificacionSerializer

class EstadoViewSet(viewsets.ModelViewSet):
    queryset = Estado.objects.all()
    serializer_class = EstadoSerializer

class ProductoraViewSet(viewsets.ModelViewSet):
    queryset = Productora.objects.all()
    serializer_class = ProductoraSerializer

class PlataformaViewSet(viewsets.ModelViewSet):
    queryset = Plataforma.objects.all()
    serializer_class = PlataformaSerializer

class TituloViewSet(viewsets.ModelViewSet):
    queryset = Titulo.objects.all()
    serializer_class = TituloSerializer

class TemporadaViewSet(viewsets.ModelViewSet):
    queryset = Temporada.objects.all()
    serializer_class = TemporadaSerializer

class EpisodioViewSet(viewsets.ModelViewSet):
    queryset = Episodio.objects.all()
    serializer_class = EpisodioSerializer

class PersonaViewSet(viewsets.ModelViewSet):
    queryset = Persona.objects.all()
    serializer_class = PersonaSerializer

class RolProduccionViewSet(viewsets.ModelViewSet):
    queryset = RolProduccion.objects.all()
    serializer_class = RolProduccionSerializer

class RepartoViewSet(viewsets.ModelViewSet):
    queryset = Reparto.objects.all()
    serializer_class = RepartoSerializer

class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer

class CriticoViewSet(viewsets.ModelViewSet):
    queryset = Critico.objects.all()
    serializer_class = CriticoSerializer

class ResenaViewSet(viewsets.ModelViewSet):
    queryset = Resena.objects.all()
    serializer_class = ResenaSerializer

class VisualizacionViewSet(viewsets.ModelViewSet):
    queryset = Visualizacion.objects.all()
    serializer_class = VisualizacionSerializer


# =====================================================================
# CRUD web con vistas basadas en clase (CBV) nativas de Django
# =====================================================================

# Las cuatro plantillas de crud/ son genéricas: sirven a las 17 entidades.
# Para lograrlo, las vistas base arman las columnas y los valores a mostrar
# leyendo los metadatos del modelo (_meta), de modo que no hay que escribir
# una plantilla por entidad.

# Campos que Django mantiene por su cuenta y no aportan a los listados.
CAMPOS_AUTOMATICOS = ('id', 'created_at', 'updated_at')


def campos_lista(modelo):
    """Campos que se muestran como columnas del ListView.

    Se omiten los automáticos y los TextField (sinopsis, biografía,
    comentario), porque su largo deformaría la tabla.
    """
    return [campo for campo in modelo._meta.fields
            if campo.name not in CAMPOS_AUTOMATICOS
            and not isinstance(campo, db_models.TextField)]


def campos_detalle(modelo):
    """Campos que se muestran en el DetailView: todos, salvo la llave."""
    return [campo for campo in modelo._meta.fields if campo.name != 'id']


def valor_legible(objeto, campo):
    """Convierte el valor de un campo en texto presentable."""
    if campo.name == 'contrasenia':
        return '••••••••'
    if campo.choices:
        return getattr(objeto, f'get_{campo.name}_display')()
    valor = getattr(objeto, campo.name)
    if isinstance(campo, db_models.BooleanField):
        return 'Sí' if valor else 'No'
    if valor is None or valor == '':
        return '—'
    if isinstance(campo, (db_models.DateTimeField, db_models.DateField)):
        return date_format(valor, 'SHORT_DATETIME_FORMAT'
                           if isinstance(campo, db_models.DateTimeField) else 'SHORT_DATE_FORMAT')
    return str(valor)


class SistemaAbiertoMixin:
    """Aplica el interruptor SISTEMA_ABIERTO de settings.py a las CBV."""

    def dispatch(self, request, *args, **kwargs):
        if not settings.SISTEMA_ABIERTO:
            return render(request, 'no_dispo.html', status=503)
        return super().dispatch(request, *args, **kwargs)


class CrudMixin(SistemaAbiertoMixin):
    """Contexto y redirección comunes a las cinco vistas de cada entidad.

    Cada entidad define entidad, entidad_plural y ruta; con 'ruta' se
    resuelven los nombres de url registrados en urls.py
    (<ruta>_lista, <ruta>_detalle, <ruta>_crear, <ruta>_editar,
    <ruta>_eliminar), lo que permite que las plantillas sean genéricas.
    """

    entidad = ''
    entidad_plural = ''
    ruta = ''
    accion = ''

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto['entidad'] = self.entidad
        contexto['entidad_plural'] = self.entidad_plural
        contexto['ruta'] = self.ruta
        contexto['accion'] = self.accion
        return contexto

    def get_success_url(self):
        """Tras crear, editar o eliminar se vuelve al listado."""
        return reverse(f'{self.ruta}_lista')


class CrudListView(CrudMixin, ListView):
    """Listado paginado con las columnas del modelo."""

    template_name = 'crud/lista.html'
    context_object_name = 'registros'
    paginate_by = 15
    ordering = ['pk']

    def get_queryset(self):
        """select_related evita una consulta por cada llave foránea."""
        relaciones = [campo.name for campo in self.model._meta.fields if campo.is_relation]
        consulta = super().get_queryset()
        return consulta.select_related(*relaciones) if relaciones else consulta

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        campos = campos_lista(self.model)
        contexto['columnas'] = [campo.verbose_name for campo in campos]
        contexto['filas'] = [
            {'objeto': objeto, 'valores': [valor_legible(objeto, campo) for campo in campos]}
            for objeto in contexto['registros']
        ]
        return contexto


class CrudDetailView(CrudMixin, DetailView):
    """Ficha de un registro con todos sus campos."""

    template_name = 'crud/detalle.html'
    context_object_name = 'registro'

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto['campos'] = [
            {'etiqueta': campo.verbose_name, 'valor': valor_legible(self.object, campo)}
            for campo in campos_detalle(self.model)
        ]
        return contexto


class CrudCreateView(CrudMixin, CreateView):
    """Alta de un registro mediante el ModelForm de forms.py."""

    template_name = 'crud/formulario.html'
    accion = 'Crear'


class CrudUpdateView(CrudMixin, UpdateView):
    """Modificación de un registro mediante el ModelForm de forms.py."""

    template_name = 'crud/formulario.html'
    accion = 'Editar'


class CrudDeleteView(CrudMixin, DeleteView):
    """Baja de un registro, con confirmación previa en pantalla."""

    template_name = 'crud/confirmar_eliminar.html'
    context_object_name = 'registro'

    def get_form_class(self):
        """Desde Django 4.0 DeleteView usa un formulario para confirmar el
        POST. Aquí basta un formulario vacío: el ModelForm de la entidad
        corresponde a Create y Update, no a la eliminación."""
        return django_forms.Form


# ---------------------------------------------------------------------
# Países
# ---------------------------------------------------------------------

class PaisCrud:
    model = Pais
    form_class = PaisForm
    entidad = 'País'
    entidad_plural = 'Países'
    ruta = 'pais'

class PaisListView(PaisCrud, CrudListView): pass
class PaisDetailView(PaisCrud, CrudDetailView): pass
class PaisCreateView(PaisCrud, CrudCreateView): pass
class PaisUpdateView(PaisCrud, CrudUpdateView): pass
class PaisDeleteView(PaisCrud, CrudDeleteView): pass


# ---------------------------------------------------------------------
# Catálogo audiovisual
# ---------------------------------------------------------------------

class GeneroCrud:
    model = Genero
    form_class = GeneroForm
    entidad = 'Género'
    entidad_plural = 'Géneros'
    ruta = 'genero'

class GeneroListView(GeneroCrud, CrudListView): pass
class GeneroDetailView(GeneroCrud, CrudDetailView): pass
class GeneroCreateView(GeneroCrud, CrudCreateView): pass
class GeneroUpdateView(GeneroCrud, CrudUpdateView): pass
class GeneroDeleteView(GeneroCrud, CrudDeleteView): pass


class IdiomaCrud:
    model = Idioma
    form_class = IdiomaForm
    entidad = 'Idioma'
    entidad_plural = 'Idiomas'
    ruta = 'idioma'

class IdiomaListView(IdiomaCrud, CrudListView): pass
class IdiomaDetailView(IdiomaCrud, CrudDetailView): pass
class IdiomaCreateView(IdiomaCrud, CrudCreateView): pass
class IdiomaUpdateView(IdiomaCrud, CrudUpdateView): pass
class IdiomaDeleteView(IdiomaCrud, CrudDeleteView): pass


class ClasificacionCrud:
    model = Clasificacion
    form_class = ClasificacionForm
    entidad = 'Clasificación'
    entidad_plural = 'Clasificaciones'
    ruta = 'clasificacion'

class ClasificacionListView(ClasificacionCrud, CrudListView): pass
class ClasificacionDetailView(ClasificacionCrud, CrudDetailView): pass
class ClasificacionCreateView(ClasificacionCrud, CrudCreateView): pass
class ClasificacionUpdateView(ClasificacionCrud, CrudUpdateView): pass
class ClasificacionDeleteView(ClasificacionCrud, CrudDeleteView): pass


class EstadoCrud:
    model = Estado
    form_class = EstadoForm
    entidad = 'Estado'
    entidad_plural = 'Estados'
    ruta = 'estado'

class EstadoListView(EstadoCrud, CrudListView): pass
class EstadoDetailView(EstadoCrud, CrudDetailView): pass
class EstadoCreateView(EstadoCrud, CrudCreateView): pass
class EstadoUpdateView(EstadoCrud, CrudUpdateView): pass
class EstadoDeleteView(EstadoCrud, CrudDeleteView): pass


class ProductoraCrud:
    model = Productora
    form_class = ProductoraForm
    entidad = 'Productora'
    entidad_plural = 'Productoras'
    ruta = 'productora'

class ProductoraListView(ProductoraCrud, CrudListView): pass
class ProductoraDetailView(ProductoraCrud, CrudDetailView): pass
class ProductoraCreateView(ProductoraCrud, CrudCreateView): pass
class ProductoraUpdateView(ProductoraCrud, CrudUpdateView): pass
class ProductoraDeleteView(ProductoraCrud, CrudDeleteView): pass


class PlataformaCrud:
    model = Plataforma
    form_class = PlataformaForm
    entidad = 'Plataforma'
    entidad_plural = 'Plataformas'
    ruta = 'plataforma'

class PlataformaListView(PlataformaCrud, CrudListView): pass
class PlataformaDetailView(PlataformaCrud, CrudDetailView): pass
class PlataformaCreateView(PlataformaCrud, CrudCreateView): pass
class PlataformaUpdateView(PlataformaCrud, CrudUpdateView): pass
class PlataformaDeleteView(PlataformaCrud, CrudDeleteView): pass


class TituloCrud:
    model = Titulo
    form_class = TituloForm
    entidad = 'Título'
    entidad_plural = 'Títulos'
    ruta = 'titulo'

class TituloListView(TituloCrud, CrudListView): pass
class TituloDetailView(TituloCrud, CrudDetailView): pass
class TituloCreateView(TituloCrud, CrudCreateView): pass
class TituloUpdateView(TituloCrud, CrudUpdateView): pass
class TituloDeleteView(TituloCrud, CrudDeleteView): pass


class TemporadaCrud:
    model = Temporada
    form_class = TemporadaForm
    entidad = 'Temporada'
    entidad_plural = 'Temporadas'
    ruta = 'temporada'

class TemporadaListView(TemporadaCrud, CrudListView): pass
class TemporadaDetailView(TemporadaCrud, CrudDetailView): pass
class TemporadaCreateView(TemporadaCrud, CrudCreateView): pass
class TemporadaUpdateView(TemporadaCrud, CrudUpdateView): pass
class TemporadaDeleteView(TemporadaCrud, CrudDeleteView): pass


class EpisodioCrud:
    model = Episodio
    form_class = EpisodioForm
    entidad = 'Episodio'
    entidad_plural = 'Episodios'
    ruta = 'episodio'

class EpisodioListView(EpisodioCrud, CrudListView): pass
class EpisodioDetailView(EpisodioCrud, CrudDetailView): pass
class EpisodioCreateView(EpisodioCrud, CrudCreateView): pass
class EpisodioUpdateView(EpisodioCrud, CrudUpdateView): pass
class EpisodioDeleteView(EpisodioCrud, CrudDeleteView): pass


# ---------------------------------------------------------------------
# Personas y reparto
# ---------------------------------------------------------------------

class PersonaCrud:
    model = Persona
    form_class = PersonaForm
    entidad = 'Persona'
    entidad_plural = 'Personas'
    ruta = 'persona'

class PersonaListView(PersonaCrud, CrudListView): pass
class PersonaDetailView(PersonaCrud, CrudDetailView): pass
class PersonaCreateView(PersonaCrud, CrudCreateView): pass
class PersonaUpdateView(PersonaCrud, CrudUpdateView): pass
class PersonaDeleteView(PersonaCrud, CrudDeleteView): pass


class RolProduccionCrud:
    model = RolProduccion
    form_class = RolProduccionForm
    entidad = 'Rol de Producción'
    entidad_plural = 'Roles de Producción'
    ruta = 'rol'

class RolProduccionListView(RolProduccionCrud, CrudListView): pass
class RolProduccionDetailView(RolProduccionCrud, CrudDetailView): pass
class RolProduccionCreateView(RolProduccionCrud, CrudCreateView): pass
class RolProduccionUpdateView(RolProduccionCrud, CrudUpdateView): pass
class RolProduccionDeleteView(RolProduccionCrud, CrudDeleteView): pass


class RepartoCrud:
    model = Reparto
    form_class = RepartoForm
    entidad = 'Reparto'
    entidad_plural = 'Repartos'
    ruta = 'reparto'

class RepartoListView(RepartoCrud, CrudListView): pass
class RepartoDetailView(RepartoCrud, CrudDetailView): pass
class RepartoCreateView(RepartoCrud, CrudCreateView): pass
class RepartoUpdateView(RepartoCrud, CrudUpdateView): pass
class RepartoDeleteView(RepartoCrud, CrudDeleteView): pass


# ---------------------------------------------------------------------
# Usuarios y actividad
# ---------------------------------------------------------------------

class UsuarioCrud:
    model = Usuario
    form_class = UsuarioForm
    entidad = 'Usuario'
    entidad_plural = 'Usuarios'
    ruta = 'usuario'

class UsuarioListView(UsuarioCrud, CrudListView): pass
class UsuarioDetailView(UsuarioCrud, CrudDetailView): pass
class UsuarioCreateView(UsuarioCrud, CrudCreateView): pass
class UsuarioUpdateView(UsuarioCrud, CrudUpdateView): pass
class UsuarioDeleteView(UsuarioCrud, CrudDeleteView): pass


class CriticoCrud:
    model = Critico
    form_class = CriticoForm
    entidad = 'Crítico'
    entidad_plural = 'Críticos'
    ruta = 'critico'

class CriticoListView(CriticoCrud, CrudListView): pass
class CriticoDetailView(CriticoCrud, CrudDetailView): pass
class CriticoCreateView(CriticoCrud, CrudCreateView): pass
class CriticoUpdateView(CriticoCrud, CrudUpdateView): pass
class CriticoDeleteView(CriticoCrud, CrudDeleteView): pass


class ResenaCrud:
    model = Resena
    form_class = ResenaForm
    entidad = 'Reseña'
    entidad_plural = 'Reseñas'
    ruta = 'resena'

class ResenaListView(ResenaCrud, CrudListView): pass
class ResenaDetailView(ResenaCrud, CrudDetailView): pass
class ResenaCreateView(ResenaCrud, CrudCreateView): pass
class ResenaUpdateView(ResenaCrud, CrudUpdateView): pass
class ResenaDeleteView(ResenaCrud, CrudDeleteView): pass


class VisualizacionCrud:
    model = Visualizacion
    form_class = VisualizacionForm
    entidad = 'Visualización'
    entidad_plural = 'Visualizaciones'
    ruta = 'visualizacion'

class VisualizacionListView(VisualizacionCrud, CrudListView): pass
class VisualizacionDetailView(VisualizacionCrud, CrudDetailView): pass
class VisualizacionCreateView(VisualizacionCrud, CrudCreateView): pass
class VisualizacionUpdateView(VisualizacionCrud, CrudUpdateView): pass
class VisualizacionDeleteView(VisualizacionCrud, CrudDeleteView): pass
