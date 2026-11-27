# PROYECTO_PELICULAS — API de Películas y Series

Evaluaciones N.º 2 y N.º 3 — Programación Backend — INACAP 2026
Proyecto asignado N.º 29: **API de Películas y Series**

Portal audiovisual construido con Django y Django REST Framework. Ofrece dos
interfaces sobre las mismas 17 clases del modelo de datos:

- **CRUD web** (Evaluación N.º 3) con vistas basadas en clase nativas de
  Django —`ListView`, `DetailView`, `CreateView`, `UpdateView` y
  `DeleteView`— y formularios `ModelForm` centralizados en `forms.py`.
- **API REST** (Evaluación N.º 2) con CRUD completo (GET, POST, PUT, PATCH y
  DELETE) mediante `ModelViewSet` y un `DefaultRouter`.

## Requisitos previos

- Python 3.11 o superior
- MySQL 8 o superior en ejecución

## Puesta en marcha

1. **Ambiente virtual e instalación de dependencias**

    ```bash
    python3 -m venv venv
    source venv/bin/activate          # en Windows: venv\Scripts\activate
    pip install -r requirements.txt
    ```

2. **Base de datos** — ejecutar los scripts de `sql/` en orden, como
   administrador de MySQL:

    ```bash
    mysql -u root -p < sql/01_crear_base_datos.sql    # crea proyecto_peliculas
    mysql -u root -p < sql/02_crear_usuario.sql       # crea peliculas_user
    mysql -u root -p < sql/03_asignar_permisos.sql    # otorga permisos
    ```

3. **Variables de entorno**

    ```bash
    cp .env.example .env
    ```

    El archivo `.env` contiene la `SECRET_KEY` y las credenciales de conexión.
    `settings.py` las lee con `python-decouple`, de modo que no hay credenciales
    escritas en el código: cambiar de equipo o de base de datos solo requiere
    editar el `.env`, sin tocar el proyecto.

    **Sobre el versionado.** En un proyecto real este archivo no se sube al
    repositorio, justamente porque lleva secretos. Aquí se incluye porque la
    entrega de la evaluación lo pide de forma explícita; por eso la regla
    `.env` de `.gitignore` está comentada. Las credenciales que trae
    corresponden a un usuario de MySQL que solo existe en `localhost`.

    Para generar una `SECRET_KEY` nueva:

    ```bash
    python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
    ```

4. **Migraciones y datos iniciales**

    ```bash
    python manage.py migrate
    python manage.py loaddata data_paises data_generos data_idiomas data_clasificaciones \
        data_estados data_roles data_plataformas data_productoras data_personas \
        data_titulos data_temporadas data_episodios data_repartos
    ```

5. **Ejecución**

    ```bash
    python manage.py runserver
    ```

    - Portada: <http://127.0.0.1:8000/>
    - CRUD web: se llega a los 17 listados desde el menú de la portada, por
      ejemplo <http://127.0.0.1:8000/titulos/>
    - API navegable: <http://127.0.0.1:8000/api/>
    - Administrador: <http://127.0.0.1:8000/admin/> (requiere `createsuperuser`)

6. **Pruebas** (opcional) — recorren las cinco vistas de las 17 entidades y un
   ciclo completo de alta, modificación y baja:

    ```bash
    python manage.py test
    ```

## Modelo de datos

17 clases agrupadas en tres áreas, más la tabla de países:

**Países** — `Pais`, usado como origen de títulos, productoras y personas.

**Catálogo audiovisual** — `Genero`, `Idioma`, `Clasificacion`, `Estado`,
`Productora`, `Plataforma`, `Titulo`, `Temporada`, `Episodio`

`Titulo` es la obra audiovisual y su campo `tipo` distingue entre `PELICULA` y
`SERIE`. Una serie se desglosa en `Temporada` y cada temporada en `Episodio`.

**Personas y reparto** — `Persona`, `RolProduccion`, `Reparto`

`Reparto` relaciona una `Persona` con un `Titulo` indicando el `RolProduccion`
que cumplió (actor, director, guionista) y el personaje interpretado.

**Usuarios y actividad** — `Usuario`, `Critico`, `Resena`, `Visualizacion`

`Critico` corresponde a un `Usuario` acreditado, lo que permite distinguir
perfiles de acceso. `Resena` registra puntuaciones y comentarios, y
`Visualizacion` mantiene el historial de reproducción para auditoría y reportes.

## CRUD web (vistas basadas en clase)

Las 17 entidades cuentan con las cinco vistas exigidas, **sin omisiones**, por
lo que no hay justificaciones técnicas que documentar. Cada una se registra en
`peliculas_app/urls.py` con el mismo patrón:

| Método | URL | Vista | Nombre de la url |
|---|---|---|---|
| `GET` | `/<recurso>/` | `ListView` | `<entidad>_lista` |
| `GET` | `/<recurso>/nuevo/` | `CreateView` | `<entidad>_crear` |
| `POST` | `/<recurso>/nuevo/` | `CreateView` | `<entidad>_crear` |
| `GET` | `/<recurso>/<id>/` | `DetailView` | `<entidad>_detalle` |
| `GET` / `POST` | `/<recurso>/<id>/editar/` | `UpdateView` | `<entidad>_editar` |
| `GET` / `POST` | `/<recurso>/<id>/eliminar/` | `DeleteView` | `<entidad>_eliminar` |

Los recursos del CRUD web usan los mismos nombres en plural que la API, pero
sin el prefijo `/api/`: `paises`, `generos`, `idiomas`, `clasificaciones`,
`estados`, `productoras`, `plataformas`, `titulos`, `temporadas`, `episodios`,
`personas`, `roles`, `repartos`, `usuarios`, `criticos`, `resenas` y
`visualizaciones`.

**Eliminación con confirmación.** El `GET` de `/eliminar/` solo muestra la
pantalla de confirmación con los datos del registro; la baja se ejecuta
únicamente con el `POST` del botón «Sí, eliminar». Tras crear, modificar o
eliminar, la vista redirige al listado de la entidad.

**Navegación.** `templates/base.html` contiene el menú del sistema, agrupado en
Catálogo, Personas, Usuarios y Sistema, presente en todas las pantallas. La
portada además reúne los accesos en tarjetas por área. Desde cada listado se
llega al detalle, a la edición y a la baja; desde el detalle se vuelve al
listado o se continúa editando.

**Vista pública.** La portada (`/`) es la única pantalla pública obligatoria y
la entrega la vista basada en función `inicio`.

## Formularios

Todos los formularios viven en `peliculas_app/forms.py` —ninguno se define en
`views.py`— y cada uno:

- hereda de `ModelForm`;
- declara explícitamente los campos expuestos en `fields` (nunca `'__all__'`);
- personaliza cada control con el widget que corresponde al tipo de dato:
  `TextInput`, `NumberInput`, `EmailInput`, `URLInput`, `PasswordInput`,
  `DateInput`, `DateTimeInput`, `Select`, `Textarea` y `CheckboxInput`;
- agrega atributos HTML a esos widgets: `class`, `placeholder`, `rows`, `min`,
  `max`, `maxlength` y `type` (`date` y `datetime-local` para los selectores de
  fecha nativos del navegador).

La separación de responsabilidades queda así: `models.py` define los datos,
`forms.py` cómo se capturan y validan, y `views.py` solo referencia el
formulario mediante `form_class`.

## Endpoints de la API REST

Todos cuelgan de `/api/` y entregan el CRUD completo:

| Recurso | URL | Recurso | URL |
|---|---|---|---|
| País | `/api/paises/` | Temporada | `/api/temporadas/` |
| Género | `/api/generos/` | Episodio | `/api/episodios/` |
| Idioma | `/api/idiomas/` | Persona | `/api/personas/` |
| Clasificación | `/api/clasificaciones/` | Rol de producción | `/api/roles/` |
| Estado | `/api/estados/` | Reparto | `/api/repartos/` |
| Productora | `/api/productoras/` | Usuario | `/api/usuarios/` |
| Plataforma | `/api/plataformas/` | Crítico | `/api/criticos/` |
| Título | `/api/titulos/` | Reseña | `/api/resenas/` |
| | | Visualización | `/api/visualizaciones/` |

Métodos disponibles en cada recurso:

| Método | URL | Acción |
|---|---|---|
| `GET` | `/api/<recurso>/` | Listar |
| `POST` | `/api/<recurso>/` | Crear |
| `GET` | `/api/<recurso>/<id>/` | Consultar uno |
| `PUT` | `/api/<recurso>/<id>/` | Actualizar completo |
| `PATCH` | `/api/<recurso>/<id>/` | Actualizar parcial |
| `DELETE` | `/api/<recurso>/<id>/` | Eliminar |

## Estructura del proyecto

```
backend_1/
├── drf/                    # Configuración del proyecto Django
│   ├── settings.py         # INSTALLED_APPS, DB y credenciales vía .env
│   └── urls.py             # Incluye las urls de peliculas_app
├── peliculas_app/          # Aplicación particular
│   ├── models.py           # 17 clases del modelo de datos
│   ├── forms.py            # Un ModelForm con widgets por clase
│   ├── serializer.py       # Un ModelSerializer por clase
│   ├── views.py            # Portada + ViewSets de la API + CBV del CRUD web
│   ├── urls.py             # Router de DRF y rutas de las vistas CBV
│   ├── admin.py            # Registro de las 17 clases en el admin
│   ├── tests.py            # Pruebas de humo del CRUD web
│   ├── migrations/         # Migraciones del modelo
│   ├── fixtures/           # Datos iniciales
│   └── templates/
│       ├── base.html       # Plantilla madre con el menú de navegación
│       ├── index.html      # Portada pública de bienvenida
│       ├── no_dispo.html   # Pantalla de sistema no disponible
│       └── crud/           # lista, detalle, formulario y confirmar_eliminar
├── sql/                    # Scripts de base de datos, usuario y permisos
├── .env                    # Datos sensibles (NO versionado)
├── .env.example            # Plantilla del archivo de ambiente
└── requirements.txt        # Dependencias
```

## Scripts SQL de la entrega

Los tres scripts están por separado en `sql/`, en el orden en que se ejecutan,
y reunidos en un solo archivo:
[`Scripts_SQL_Evaluacion_3.pdf`](Scripts_SQL_Evaluacion_3.pdf).

Ese archivo es un script SQL: su extensión se cambió a `.pdf` únicamente para
poder subirlo a la plataforma de entrega, según lo indicado en las
instrucciones. Para ejecutarlo hay que renombrarlo a `.sql`.

## Evidencias

El archivo [`Evidencias_Evaluacion_3.pdf`](Evidencias_Evaluacion_3.pdf) reúne las
doce capturas del CRUD web en funcionamiento. Cada una muestra la URL visible en
el navegador y, en la misma imagen, el terminal con la solicitud HTTP, la ruta
procesada y el código de respuesta entregado por Django.

| # | Evidencia | Pantalla | Registro en el servidor |
|---|---|---|---|
| 1 | Vista pública de bienvenida | `/` | `GET / 200` |
| 2 | Navegación entre pantallas | `/personas/` desde el menú | `GET /personas/ 200` |
| 3 | ListView | `/titulos/` | `GET /titulos/ 200` |
| 4 | DetailView | `/titulos/1/` | `GET /titulos/1/ 200` |
| 5 | CreateView — formulario vacío | `/titulos/nuevo/` | `GET /titulos/nuevo/ 200` |
| 6 | CreateView — formulario con datos | `/titulos/nuevo/` | `GET /titulos/nuevo/ 200` |
| 7 | CreateView — registro creado | vuelve a `/titulos/` | `POST /titulos/nuevo/ 302` |
| 8 | UpdateView — formulario cargado | `/titulos/10/editar/` | `GET /titulos/10/editar/ 200` |
| 9 | UpdateView — registro modificado | vuelve a `/titulos/` | `POST /titulos/10/editar/ 302` |
| 10 | DeleteView — confirmación previa | `/titulos/10/eliminar/` | `GET /titulos/10/eliminar/ 200` |
| 11 | DeleteView — registro eliminado | vuelve a `/titulos/` | `POST /titulos/10/eliminar/ 302` |
| 12 | Registros del servidor | terminal | historial completo de solicitudes |

Las evidencias 5 a 11 siguen a un mismo registro —creado, modificado y
eliminado dentro del catálogo de títulos—, de modo que la base de datos queda
en el estado en que estaba.

## Notas

**Nombres de las variables de entorno.** Las variables de base de datos llevan
el prefijo `DB_` porque `python-decouple` da prioridad a las variables del
sistema operativo por sobre el archivo `.env`. En macOS y Linux `USER` y `HOST`
ya existen —apuntan al usuario y al equipo—, de modo que sin el prefijo la
conexión tomaría esos valores en lugar de los de la base de datos.

**Interruptor de disponibilidad.** `SISTEMA_ABIERTO` en `settings.py` permite
cerrar el sitio: cuando está en `False`, tanto la portada como las vistas del
CRUD responden `no_dispo.html` con HTTP 503 en lugar de la pantalla pedida. En
las vistas basadas en clase esto lo aplica `SistemaAbiertoMixin`.

**Plantillas genéricas.** Las cuatro plantillas de `templates/crud/` sirven a
las 17 entidades: las vistas base de `views.py` arman las columnas y los valores
a mostrar leyendo los metadatos del modelo (`_meta`), y resuelven los nombres de
las urls a partir del atributo `ruta` de cada entidad. Así no hay que escribir
cinco plantillas por clase, y agregar una entidad nueva solo requiere su
modelo, su `ModelForm`, sus cinco vistas y sus cinco rutas.
