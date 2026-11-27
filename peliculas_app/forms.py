from django import forms

from .models import Pais, Genero, Idioma, Clasificacion, Estado, Productora
from .models import Plataforma, Titulo, Temporada, Episodio, Persona
from .models import RolProduccion, Reparto, Usuario, Critico, Resena
from .models import Visualizacion

# Todos los formularios del CRUD web se centralizan en este archivo: las
# vistas de views.py solo los referencian mediante form_class, de modo que
# modelo, formulario y vista quedan en capas separadas.
#
# Cada formulario usa ModelForm, declara explícitamente los campos que se
# exponen al usuario (nunca '__all__') y personaliza cada control con el
# widget que corresponde al tipo de dato, agregando los atributos HTML
# class, placeholder, rows, min, max y type.

# Clases CSS compartidas por los controles (definidas en templates/base.html).
CAMPO = {'class': 'campo'}
CHECK = {'class': 'campo-check'}


class BaseModelForm(forms.ModelForm):
    """Base de todos los formularios del CRUD.

    Reemplaza el texto de la opción vacía que Django pone por omisión en
    los desplegables de llave foránea, que llega sin traducir al español.
    """

    OPCION_VACIA = '--- Seleccione una opción ---'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for campo in self.fields.values():
            if isinstance(campo, forms.ModelChoiceField):
                campo.empty_label = self.OPCION_VACIA


class PaisForm(BaseModelForm):
    class Meta:
        model = Pais
        fields = ['nombre', 'nacionalidad', 'iso_2', 'iso_3', 'habilitado']
        widgets = {
            'nombre': forms.TextInput(attrs={**CAMPO, 'placeholder': 'Chile'}),
            'nacionalidad': forms.TextInput(attrs={**CAMPO, 'placeholder': 'Chilena'}),
            'iso_2': forms.TextInput(attrs={**CAMPO, 'placeholder': 'CL', 'maxlength': 2}),
            'iso_3': forms.TextInput(attrs={**CAMPO, 'placeholder': 'CHL', 'maxlength': 3}),
            'habilitado': forms.CheckboxInput(attrs=CHECK),
        }


class GeneroForm(BaseModelForm):
    class Meta:
        model = Genero
        fields = ['genero', 'descripcion', 'habilitado']
        widgets = {
            'genero': forms.TextInput(attrs={**CAMPO, 'placeholder': 'Drama'}),
            'descripcion': forms.Textarea(attrs={**CAMPO, 'rows': 3,
                                                 'placeholder': 'Breve descripción del género'}),
            'habilitado': forms.CheckboxInput(attrs=CHECK),
        }


class IdiomaForm(BaseModelForm):
    class Meta:
        model = Idioma
        fields = ['idioma', 'codigo', 'habilitado']
        widgets = {
            'idioma': forms.TextInput(attrs={**CAMPO, 'placeholder': 'Español'}),
            'codigo': forms.TextInput(attrs={**CAMPO, 'placeholder': 'es', 'maxlength': 5}),
            'habilitado': forms.CheckboxInput(attrs=CHECK),
        }


class ClasificacionForm(BaseModelForm):
    class Meta:
        model = Clasificacion
        fields = ['codigo', 'clasificacion', 'edad_minima', 'descripcion', 'habilitado']
        widgets = {
            'codigo': forms.TextInput(attrs={**CAMPO, 'placeholder': 'TV-MA'}),
            'clasificacion': forms.TextInput(attrs={**CAMPO, 'placeholder': 'Solo para adultos'}),
            'edad_minima': forms.NumberInput(attrs={**CAMPO, 'min': 0, 'max': 21}),
            'descripcion': forms.Textarea(attrs={**CAMPO, 'rows': 3,
                                                 'placeholder': 'Alcance de la clasificación'}),
            'habilitado': forms.CheckboxInput(attrs=CHECK),
        }


class EstadoForm(BaseModelForm):
    class Meta:
        model = Estado
        fields = ['estado', 'descripcion', 'habilitado']
        widgets = {
            'estado': forms.TextInput(attrs={**CAMPO, 'placeholder': 'En emisión'}),
            'descripcion': forms.Textarea(attrs={**CAMPO, 'rows': 3,
                                                 'placeholder': 'Qué significa este estado'}),
            'habilitado': forms.CheckboxInput(attrs=CHECK),
        }


class ProductoraForm(BaseModelForm):
    class Meta:
        model = Productora
        fields = ['nombre', 'pais', 'anio_fundacion', 'web', 'correo', 'telefono', 'habilitado']
        widgets = {
            'nombre': forms.TextInput(attrs={**CAMPO, 'placeholder': 'Studio Ghibli'}),
            'pais': forms.Select(attrs=CAMPO),
            'anio_fundacion': forms.NumberInput(attrs={**CAMPO, 'min': 1850, 'max': 2100,
                                                       'placeholder': '1985'}),
            'web': forms.URLInput(attrs={**CAMPO, 'placeholder': 'https://www.ejemplo.com'}),
            'correo': forms.EmailInput(attrs={**CAMPO, 'placeholder': 'contacto@ejemplo.com'}),
            'telefono': forms.TextInput(attrs={**CAMPO, 'placeholder': '+56 2 2345 6789'}),
            'habilitado': forms.CheckboxInput(attrs=CHECK),
        }


class PlataformaForm(BaseModelForm):
    class Meta:
        model = Plataforma
        fields = ['nombre', 'web', 'habilitado']
        widgets = {
            'nombre': forms.TextInput(attrs={**CAMPO, 'placeholder': 'Netflix'}),
            'web': forms.URLInput(attrs={**CAMPO, 'placeholder': 'https://www.netflix.com'}),
            'habilitado': forms.CheckboxInput(attrs=CHECK),
        }


class TituloForm(BaseModelForm):
    class Meta:
        model = Titulo
        fields = ['titulo', 'titulo_original', 'tipo', 'sinopsis', 'anio_estreno', 'duracion',
                  'genero', 'idioma', 'clasificacion', 'estado', 'productora', 'plataforma',
                  'pais_origen', 'habilitado']
        widgets = {
            'titulo': forms.TextInput(attrs={**CAMPO, 'placeholder': 'El viaje de Chihiro'}),
            'titulo_original': forms.TextInput(attrs={**CAMPO,
                                                      'placeholder': 'Título en idioma original'}),
            'tipo': forms.Select(attrs=CAMPO),
            'sinopsis': forms.Textarea(attrs={**CAMPO, 'rows': 5,
                                              'placeholder': 'Resumen del argumento'}),
            'anio_estreno': forms.NumberInput(attrs={**CAMPO, 'min': 1888, 'max': 2100,
                                                     'placeholder': '2001'}),
            'duracion': forms.NumberInput(attrs={**CAMPO, 'min': 1, 'placeholder': 'Minutos'}),
            'genero': forms.Select(attrs=CAMPO),
            'idioma': forms.Select(attrs=CAMPO),
            'clasificacion': forms.Select(attrs=CAMPO),
            'estado': forms.Select(attrs=CAMPO),
            'productora': forms.Select(attrs=CAMPO),
            'plataforma': forms.Select(attrs=CAMPO),
            'pais_origen': forms.Select(attrs=CAMPO),
            'habilitado': forms.CheckboxInput(attrs=CHECK),
        }


class TemporadaForm(BaseModelForm):
    class Meta:
        model = Temporada
        fields = ['serie', 'numero', 'nombre', 'anio_estreno', 'habilitado']
        widgets = {
            'serie': forms.Select(attrs=CAMPO),
            'numero': forms.NumberInput(attrs={**CAMPO, 'min': 1, 'placeholder': '1'}),
            'nombre': forms.TextInput(attrs={**CAMPO, 'placeholder': 'Nombre de la temporada'}),
            'anio_estreno': forms.NumberInput(attrs={**CAMPO, 'min': 1888, 'max': 2100,
                                                     'placeholder': '2016'}),
            'habilitado': forms.CheckboxInput(attrs=CHECK),
        }


class EpisodioForm(BaseModelForm):
    class Meta:
        model = Episodio
        fields = ['temporada', 'numero', 'titulo', 'sinopsis', 'duracion', 'fecha_emision',
                  'habilitado']
        widgets = {
            'temporada': forms.Select(attrs=CAMPO),
            'numero': forms.NumberInput(attrs={**CAMPO, 'min': 1, 'placeholder': '1'}),
            'titulo': forms.TextInput(attrs={**CAMPO, 'placeholder': 'Título del episodio'}),
            'sinopsis': forms.Textarea(attrs={**CAMPO, 'rows': 4,
                                              'placeholder': 'Resumen del episodio'}),
            'duracion': forms.NumberInput(attrs={**CAMPO, 'min': 1, 'placeholder': 'Minutos'}),
            'fecha_emision': forms.DateInput(attrs={**CAMPO, 'type': 'date'},
                                             format='%Y-%m-%d'),
            'habilitado': forms.CheckboxInput(attrs=CHECK),
        }


class PersonaForm(BaseModelForm):
    class Meta:
        model = Persona
        fields = ['nombre', 'pseudonimo', 'nacionalidad', 'fecha_nacimiento', 'fecha_defuncion',
                  'biografia', 'habilitado']
        widgets = {
            'nombre': forms.TextInput(attrs={**CAMPO, 'placeholder': 'Nombre y apellido'}),
            'pseudonimo': forms.TextInput(attrs={**CAMPO, 'placeholder': 'Nombre artístico'}),
            'nacionalidad': forms.Select(attrs=CAMPO),
            'fecha_nacimiento': forms.DateInput(attrs={**CAMPO, 'type': 'date'},
                                                format='%Y-%m-%d'),
            'fecha_defuncion': forms.DateInput(attrs={**CAMPO, 'type': 'date'},
                                               format='%Y-%m-%d'),
            'biografia': forms.Textarea(attrs={**CAMPO, 'rows': 5,
                                               'placeholder': 'Trayectoria de la persona'}),
            'habilitado': forms.CheckboxInput(attrs=CHECK),
        }


class RolProduccionForm(BaseModelForm):
    class Meta:
        model = RolProduccion
        fields = ['rol', 'descripcion', 'habilitado']
        widgets = {
            'rol': forms.TextInput(attrs={**CAMPO, 'placeholder': 'Director'}),
            'descripcion': forms.Textarea(attrs={**CAMPO, 'rows': 3,
                                                 'placeholder': 'En qué consiste el rol'}),
            'habilitado': forms.CheckboxInput(attrs=CHECK),
        }


class RepartoForm(BaseModelForm):
    class Meta:
        model = Reparto
        fields = ['titulo', 'persona', 'rol', 'personaje', 'habilitado']
        widgets = {
            'titulo': forms.Select(attrs=CAMPO),
            'persona': forms.Select(attrs=CAMPO),
            'rol': forms.Select(attrs=CAMPO),
            'personaje': forms.TextInput(attrs={**CAMPO,
                                                'placeholder': 'Personaje interpretado'}),
            'habilitado': forms.CheckboxInput(attrs=CHECK),
        }


class UsuarioForm(BaseModelForm):
    class Meta:
        model = Usuario
        fields = ['nombre', 'rut', 'correo', 'telefono', 'nacionalidad', 'fecha_nacimiento',
                  'contrasenia', 'habilitado']
        widgets = {
            'nombre': forms.TextInput(attrs={**CAMPO, 'placeholder': 'Nombre completo'}),
            'rut': forms.TextInput(attrs={**CAMPO, 'placeholder': '12.345.678-9'}),
            'correo': forms.EmailInput(attrs={**CAMPO, 'placeholder': 'usuario@correo.com'}),
            'telefono': forms.TextInput(attrs={**CAMPO, 'placeholder': '+56 9 1234 5678'}),
            'nacionalidad': forms.Select(attrs=CAMPO),
            'fecha_nacimiento': forms.DateInput(attrs={**CAMPO, 'type': 'date'},
                                                format='%Y-%m-%d'),
            'contrasenia': forms.PasswordInput(attrs={**CAMPO, 'placeholder': '••••••••'},
                                               render_value=False),
            'habilitado': forms.CheckboxInput(attrs=CHECK),
        }


class CriticoForm(BaseModelForm):
    class Meta:
        model = Critico
        fields = ['usuario', 'medio', 'acreditacion', 'fecha_acreditacion', 'habilitado']
        widgets = {
            'usuario': forms.Select(attrs=CAMPO),
            'medio': forms.TextInput(attrs={**CAMPO, 'placeholder': 'Medio de comunicación'}),
            'acreditacion': forms.TextInput(attrs={**CAMPO, 'placeholder': 'N.º de acreditación'}),
            'fecha_acreditacion': forms.DateInput(attrs={**CAMPO, 'type': 'date'},
                                                  format='%Y-%m-%d'),
            'habilitado': forms.CheckboxInput(attrs=CHECK),
        }


class ResenaForm(BaseModelForm):
    class Meta:
        model = Resena
        fields = ['titulo', 'usuario', 'puntuacion', 'comentario', 'es_critica', 'publica',
                  'habilitado']
        widgets = {
            'titulo': forms.Select(attrs=CAMPO),
            'usuario': forms.Select(attrs=CAMPO),
            'puntuacion': forms.NumberInput(attrs={**CAMPO, 'min': 1, 'max': 10,
                                                   'placeholder': 'De 1 a 10'}),
            'comentario': forms.Textarea(attrs={**CAMPO, 'rows': 5,
                                                'placeholder': 'Opinión sobre el título'}),
            'es_critica': forms.CheckboxInput(attrs=CHECK),
            'publica': forms.CheckboxInput(attrs=CHECK),
            'habilitado': forms.CheckboxInput(attrs=CHECK),
        }


class VisualizacionForm(BaseModelForm):
    class Meta:
        model = Visualizacion
        # fecha_inicio no se incluye: el modelo la completa con auto_now_add.
        fields = ['usuario', 'titulo', 'episodio', 'plataforma', 'fecha_termino',
                  'minutos_vistos', 'completada']
        widgets = {
            'usuario': forms.Select(attrs=CAMPO),
            'titulo': forms.Select(attrs=CAMPO),
            'episodio': forms.Select(attrs=CAMPO),
            'plataforma': forms.Select(attrs=CAMPO),
            'fecha_termino': forms.DateTimeInput(attrs={**CAMPO, 'type': 'datetime-local'},
                                                 format='%Y-%m-%dT%H:%M'),
            'minutos_vistos': forms.NumberInput(attrs={**CAMPO, 'min': 0, 'placeholder': '0'}),
            'completada': forms.CheckboxInput(attrs=CHECK),
        }
