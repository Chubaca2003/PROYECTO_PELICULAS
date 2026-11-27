"""Pruebas de humo del CRUD web: recorren las cinco vistas basadas en
clase de cada una de las 17 entidades y verifican un ciclo completo de
creación, modificación y eliminación mediante los formularios.

Se ejecutan contra la base de datos de pruebas que Django crea y destruye
sola (test_proyecto_peliculas, con permisos otorgados en sql/03):

    python manage.py test
"""

from datetime import date

from django.test import TestCase
from django.urls import reverse

from .models import Pais, Genero, Idioma, Clasificacion, Estado, Productora
from .models import Plataforma, Titulo, Temporada, Episodio, Persona
from .models import RolProduccion, Reparto, Usuario, Critico, Resena
from .models import Visualizacion


class CrudWebTest(TestCase):
    """Un registro por entidad, para recorrer todas las pantallas."""

    @classmethod
    def setUpTestData(cls):
        cls.pais = Pais.objects.create(nombre="Chile", nacionalidad="Chilena",
                                       iso_2="CL", iso_3="CHL")
        cls.genero = Genero.objects.create(genero="Drama")
        cls.idioma = Idioma.objects.create(idioma="Español", codigo="es")
        cls.clasificacion = Clasificacion.objects.create(codigo="PG-13",
                                                         clasificacion="Mayores de 13",
                                                         edad_minima=13)
        cls.estado = Estado.objects.create(estado="Finalizado")
        cls.productora = Productora.objects.create(nombre="Productora Prueba", pais=cls.pais)
        cls.plataforma = Plataforma.objects.create(nombre="Plataforma Prueba")
        cls.titulo = Titulo.objects.create(
            titulo="Serie de Prueba", tipo=Titulo.TIPO_SERIE, anio_estreno=2020,
            genero=cls.genero, idioma=cls.idioma, clasificacion=cls.clasificacion,
            estado=cls.estado, productora=cls.productora, plataforma=cls.plataforma,
            pais_origen=cls.pais)
        cls.temporada = Temporada.objects.create(serie=cls.titulo, numero=1)
        cls.episodio = Episodio.objects.create(temporada=cls.temporada, numero=1,
                                               titulo="Episodio piloto",
                                               fecha_emision=date(2020, 5, 1))
        cls.persona = Persona.objects.create(nombre="Persona Prueba", nacionalidad=cls.pais)
        cls.rol = RolProduccion.objects.create(rol="Director")
        cls.reparto = Reparto.objects.create(titulo=cls.titulo, persona=cls.persona,
                                             rol=cls.rol, personaje="Protagonista")
        cls.usuario = Usuario.objects.create(nombre="Usuario Prueba", rut="11.111.111-1",
                                             fecha_nacimiento=date(1990, 1, 1),
                                             nacionalidad=cls.pais)
        cls.critico = Critico.objects.create(usuario=cls.usuario, medio="Medio Prueba")
        cls.resena = Resena.objects.create(titulo=cls.titulo, usuario=cls.usuario,
                                           puntuacion=8, comentario="Buena")
        cls.visualizacion = Visualizacion.objects.create(usuario=cls.usuario,
                                                         titulo=cls.titulo,
                                                         episodio=cls.episodio,
                                                         minutos_vistos=45)

    def registros(self):
        """Pares (ruta registrada en urls.py, registro de esa entidad)."""
        return [
            ('pais', self.pais), ('genero', self.genero), ('idioma', self.idioma),
            ('clasificacion', self.clasificacion), ('estado', self.estado),
            ('productora', self.productora), ('plataforma', self.plataforma),
            ('titulo', self.titulo), ('temporada', self.temporada),
            ('episodio', self.episodio), ('persona', self.persona), ('rol', self.rol),
            ('reparto', self.reparto), ('usuario', self.usuario),
            ('critico', self.critico), ('resena', self.resena),
            ('visualizacion', self.visualizacion),
        ]

    def test_las_cinco_vistas_responden_en_todas_las_entidades(self):
        for ruta, registro in self.registros():
            for nombre, argumentos in (
                (f'{ruta}_lista', []),
                (f'{ruta}_crear', []),
                (f'{ruta}_detalle', [registro.pk]),
                (f'{ruta}_editar', [registro.pk]),
                (f'{ruta}_eliminar', [registro.pk]),
            ):
                with self.subTest(url=nombre):
                    respuesta = self.client.get(reverse(nombre, args=argumentos))
                    self.assertEqual(respuesta.status_code, 200)

    def test_crear_editar_y_eliminar_un_genero(self):
        creacion = self.client.post(reverse('genero_crear'),
                                    {'genero': 'Documental', 'descripcion': 'No ficción',
                                     'habilitado': 'on'})
        self.assertRedirects(creacion, reverse('genero_lista'))
        creado = Genero.objects.get(genero='Documental')

        edicion = self.client.post(reverse('genero_editar', args=[creado.pk]),
                                   {'genero': 'Documental histórico',
                                    'descripcion': 'No ficción', 'habilitado': 'on'})
        self.assertRedirects(edicion, reverse('genero_lista'))
        creado.refresh_from_db()
        self.assertEqual(creado.genero, 'Documental histórico')

        baja = self.client.post(reverse('genero_eliminar', args=[creado.pk]))
        self.assertRedirects(baja, reverse('genero_lista'))
        self.assertFalse(Genero.objects.filter(pk=creado.pk).exists())

    def test_crear_un_titulo_con_llaves_foraneas(self):
        respuesta = self.client.post(reverse('titulo_crear'), {
            'titulo': 'Película de Prueba', 'titulo_original': 'Test Movie',
            'tipo': Titulo.TIPO_PELICULA, 'sinopsis': 'Sinopsis de prueba',
            'anio_estreno': 2024, 'duracion': 120, 'genero': self.genero.pk,
            'idioma': self.idioma.pk, 'clasificacion': self.clasificacion.pk,
            'estado': self.estado.pk, 'productora': self.productora.pk,
            'plataforma': self.plataforma.pk, 'pais_origen': self.pais.pk,
            'habilitado': 'on',
        })
        self.assertRedirects(respuesta, reverse('titulo_lista'))
        self.assertTrue(Titulo.objects.filter(titulo='Película de Prueba').exists())

    def test_el_formulario_invalido_no_crea_el_registro(self):
        respuesta = self.client.post(reverse('pais_crear'), {'nombre': ''})
        self.assertEqual(respuesta.status_code, 200)
        formulario = respuesta.context['form']
        self.assertFalse(formulario.is_valid())
        self.assertIn('nombre', formulario.errors)
        self.assertFalse(Pais.objects.filter(nombre='').exists())

    def test_la_portada_publica_responde(self):
        respuesta = self.client.get(reverse('inicio'))
        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, 'Películas y Series')

    def test_la_api_rest_sigue_operativa(self):
        respuesta = self.client.get('/api/titulos/')
        self.assertEqual(respuesta.status_code, 200)
