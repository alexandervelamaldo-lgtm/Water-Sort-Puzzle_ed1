# Como funciona el proyecto Water Sort Puzzle

## 1. Resumen rapido

Este proyecto esta hecho con `Flask` siguiendo una estructura tipo `MVC`:

- `Model`: guarda la logica del juego y las estructuras de datos.
- `View`: muestra la interfaz HTML/CSS/JS.
- `Controller`: recibe las peticiones del navegador y responde con HTML o JSON.

## 2. Estructura principal

- Entrada Flask: [app.py:L20-L43](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/app.py#L20-L43), entre las lineas `20` y `43`
- Controlador: [juego_controller.py:L27-L142](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/controllers/juego_controller.py#L27-L142), entre las lineas `27` y `142`
- Logica del juego: [juego.py:L44-L397](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/juego.py#L44-L397), entre las lineas `44` y `397`
- Estructura `Pila`: [pila.py:L19-L115](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/pila.py#L19-L115), entre las lineas `19` y `115`
- Estructura `Cola`: [cola.py:L22-L77](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/cola.py#L22-L77), entre las lineas `22` y `77`
- Vista HTML: [index.html:L1-L77](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/templates/index.html#L1-L77), entre las lineas `1` y `77`
- Frontend JS: [juego.js:L1-L282](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/static/js/juego.js#L1-L282), entre las lineas `1` y `282`

## 3. Como se conecta el front con el backend

El flujo general es este:

1. El navegador entra a `GET /`.
2. Flask ejecuta [index:L56-L59](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/controllers/juego_controller.py#L56-L59), entre las lineas `56` y `59`, y devuelve `index.html`.
3. `index.html` carga el script en [index.html:L74-L75](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/templates/index.html#L74-L75), entre las lineas `74` y `75`.
4. Cuando el DOM termina de cargar, el frontend ejecuta [inicializar:L265-L282](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/static/js/juego.js#L265-L282), entre las lineas `265` y `282`.
5. `inicializar()` hace `GET /api/estado` en [juego.js:L278-L279](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/static/js/juego.js#L278-L279), entre las lineas `278` y `279`.
6. El backend responde con [estado_publico:L383-L397](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/juego.py#L383-L397), entre las lineas `383` y `397`.
7. El frontend dibuja los tubos usando [render:L46-L87](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/static/js/juego.js#L46-L87), entre las lineas `46` y `87`.

## 4. Como se mueve el frontend

### HTML

La vista principal esta en [index.html](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/templates/index.html#L13-L75).

La parte principal de la vista se encuentra entre las lineas `13` y `75` de [index.html:L13-L75](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/templates/index.html#L13-L75).

- El tablero donde se dibujan los tubos esta entre las lineas `47` y `49` en [index.html:L47-L49](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/templates/index.html#L47-L49)
- Los botones estan entre las lineas `38` y `45` en [index.html:L38-L45](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/templates/index.html#L38-L45)
- El selector de dificultad esta entre las lineas `28` y `35` en [index.html:L28-L35](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/templates/index.html#L28-L35)

### JavaScript

La logica del cliente esta en [juego.js](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/static/js/juego.js#L1-L282).

La logica del cliente se encuentra entre las lineas `1` y `282` de [juego.js:L1-L282](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/static/js/juego.js#L1-L282).

- `postJSON()` envia peticiones `POST` entre las lineas `24` y `31`: [juego.js:L24-L31](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/static/js/juego.js#L24-L31)
- `getJSON()` envia peticiones `GET` entre las lineas `33` y `36`: [juego.js:L33-L36](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/static/js/juego.js#L33-L36)
- `render()` dibuja el tablero y actualiza contador entre las lineas `46` y `87`: [juego.js:L46-L87](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/static/js/juego.js#L46-L87)
- `alClicTubo()` recibe el click del usuario entre las lineas `92` y `112`: [juego.js:L92-L112](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/static/js/juego.js#L92-L112)
- `mover(origen, destino)` envia la jugada al backend entre las lineas `128` y `154`: [juego.js:L128-L154](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/static/js/juego.js#L128-L154)
- `nuevoJuego()`, `reiniciar()`, `deshacer()`, `pedirSugerencia()` y `mostrarHistorial()` controlan los botones entre las lineas `159` y `240`: [juego.js:L159-L240](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/static/js/juego.js#L159-L240)
- `inicializar()` conecta botones y carga el estado inicial entre las lineas `265` y `282`: [juego.js:L265-L282](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/static/js/juego.js#L265-L282)

## 5. Como se mueve el backend

### Entrada de la app

En [crear_app:L20-L35](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/app.py#L20-L35), entre las lineas `20` y `35`:

- Flask configura `template_folder="views/templates"` entre las lineas `22` y `26` en [app.py:L22-L26](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/app.py#L22-L26)
- Flask configura `static_folder="views/static"` entre las lineas `22` y `26` en [app.py:L22-L26](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/app.py#L22-L26)
- Registra el blueprint del juego entre las lineas `32` y `33` en [app.py:L32-L33](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/app.py#L32-L33)

### Controlador

El controlador esta en [juego_controller.py](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/controllers/juego_controller.py#L27-L142).

El controlador principal se encuentra entre las lineas `27` y `142` de [juego_controller.py:L27-L142](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/controllers/juego_controller.py#L27-L142).

- `juego_bp` define todas las rutas entre las lineas `27` y `31`: [juego_controller.py:L27-L31](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/controllers/juego_controller.py#L27-L31)
- `_sid()` crea o recupera el identificador de sesion entre las lineas `34` y `40`: [juego_controller.py:L34-L40](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/controllers/juego_controller.py#L34-L40)
- `_obtener_partida()` busca la partida en memoria o crea una nueva entre las lineas `43` y `50`: [juego_controller.py:L43-L50](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/controllers/juego_controller.py#L43-L50)

## 6. Que metodo recibe cada ruta

### Vista principal

- `GET /` -> funcion [index:L56-L59](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/controllers/juego_controller.py#L56-L59), entre las lineas `56` y `59`
- Recibe: no recibe JSON
- Devuelve: `index.html`

### API del juego

- `GET /api/estado` -> funcion [estado:L65-L69](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/controllers/juego_controller.py#L65-L69), entre las lineas `65` y `69`
- Recibe: nada
- Devuelve: estado actual del juego en JSON

- `POST /api/nuevo` -> funcion [nuevo:L72-L82](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/controllers/juego_controller.py#L72-L82), entre las lineas `72` y `82`
- Recibe: JSON con `dificultad`
- Lee el cuerpo entre las lineas `75` y `76` con [juego_controller.py:L75-L76](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/controllers/juego_controller.py#L75-L76)
- Devuelve: nuevo estado del juego

- `POST /api/mover` -> funcion [mover:L85-L105](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/controllers/juego_controller.py#L85-L105), entre las lineas `85` y `105`
- Recibe: JSON con `origen` y `destino`
- Lee el cuerpo entre las lineas `88` y `92` con [juego_controller.py:L88-L92](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/controllers/juego_controller.py#L88-L92)
- Valida la jugada entre las lineas `125` y `149` con [movimiento_valido:L125-L149](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/juego.py#L125-L149)
- Ejecuta la jugada entre las lineas `151` y `194` con [mover:L151-L194](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/juego.py#L151-L194)
- Devuelve: `{ ok, estado }`

- `POST /api/deshacer` -> funcion [deshacer:L108-L113](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/controllers/juego_controller.py#L108-L113), entre las lineas `108` y `113`
- Recibe: nada
- Llama al metodo [deshacer:L196-L216](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/juego.py#L196-L216), entre las lineas `196` y `216`
- Devuelve: `{ ok, estado }`

- `POST /api/reiniciar` -> funcion [reiniciar:L116-L121](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/controllers/juego_controller.py#L116-L121), entre las lineas `116` y `121`
- Recibe: nada
- Llama al metodo [reiniciar:L218-L229](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/juego.py#L218-L229), entre las lineas `218` y `229`
- Devuelve: `{ ok, estado }`

- `POST /api/sugerencia` -> funcion [sugerencia:L124-L135](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/controllers/juego_controller.py#L124-L135), entre las lineas `124` y `135`
- Recibe: nada
- Llama al metodo [sugerencia:L251-L264](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/juego.py#L251-L264), entre las lineas `251` y `264`
- Devuelve: `{ ok, sugerencia, estado }`

- `GET /api/historial` -> funcion [historial:L138-L142](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/controllers/juego_controller.py#L138-L142), entre las lineas `138` y `142`
- Recibe: nada
- Devuelve: historial en JSON

## 7. Flujo completo de una jugada

Cuando el usuario mueve un tubo, el recorrido es este:

1. El usuario hace click en un tubo y luego en otro.
2. El frontend captura eso en [alClicTubo:L92-L112](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/static/js/juego.js#L92-L112), entre las lineas `92` y `112`.
3. El frontend llama a [mover:L128-L154](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/static/js/juego.js#L128-L154), entre las lineas `128` y `154`.
4. Esa funcion hace `POST /api/mover` entre las lineas `134` y `145` en [juego.js:L134-L145](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/static/js/juego.js#L134-L145).
5. Flask recibe la peticion en [juego_controller.py:L85-L105](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/controllers/juego_controller.py#L85-L105), entre las lineas `85` y `105`.
6. El controlador toma `origen` y `destino` del JSON entre las lineas `88` y `92` en [juego_controller.py:L88-L92](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/controllers/juego_controller.py#L88-L92).
7. El controlador llama a [movimiento_valido:L125-L149](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/juego.py#L125-L149), entre las lineas `125` y `149`.
8. Si la jugada es valida, ejecuta [mover:L151-L194](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/juego.py#L151-L194), entre las lineas `151` y `194`.
9. El modelo actualiza tubos, historial, sugerencias y contador de movimientos.
10. El controlador responde con JSON.
11. El frontend vuelve a dibujar todo con [render:L46-L87](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/static/js/juego.js#L46-L87), entre las lineas `46` y `87`.
12. Si el estado indica victoria, el frontend abre el modal en [mostrarVictoria:L245-L248](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/static/js/juego.js#L245-L248), entre las lineas `245` y `248`.

## 8. Como funcionan la pila y la cola en el proyecto

En este proyecto las estructuras de datos no estan puestas solo como teoria, sino que forman parte de la logica real del juego.

- La `pila` representa cada tubo o recipiente.
- La `cola` se usa para guardar el historial de movimientos y tambien para manejar las sugerencias.

## 9. Como funciona la pila en el proyecto

### Pila

Cada tubo es una `Pila`.

- Clase de pila: [pila.py:L19-L115](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/pila.py#L19-L115), entre las lineas `19` y `115`
- `apilar()`: [pila.py:L31-L36](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/pila.py#L31-L36), entre las lineas `31` y `36`
- `desapilar()`: [pila.py:L38-L42](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/pila.py#L38-L42), entre las lineas `38` y `42`
- `cima()`: [pila.py:L44-L48](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/pila.py#L44-L48), entre las lineas `44` y `48`

Como funciona dentro del juego:

- Un tubo solo permite trabajar con el elemento de arriba.
- Eso significa que el ultimo color que entra es el primero que puede salir.
- Ese comportamiento corresponde exactamente a una estructura `LIFO` (`Last In, First Out`).

Ejemplo simple:

- Si un tubo tiene de abajo hacia arriba: `azul`, `naranja`, `rojo`, `rojo`
- La cima del tubo es `rojo`
- Si el jugador mueve liquido, lo primero que sale es ese `rojo`
- Nunca se puede sacar primero el `azul` ni el `naranja`, porque estan debajo

Donde se ve claramente en la logica:

- Los tubos se guardan como lista de pilas entre las lineas `52` y `57` en [juego.py:L52-L57](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/juego.py#L52-L57)
- El movimiento usa `desapilar()` y `apilar()` entre las lineas `168` y `170` en [juego.py:L168-L170](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/juego.py#L168-L170)

Paso a paso en un movimiento:

1. El juego revisa la cima del tubo origen con `cima()`.
2. Verifica si el destino esta vacio o si arriba tiene el mismo color.
3. Cuenta cuantas porciones iguales hay arriba con `contar_cima()`.
4. Saca esas porciones del origen con `desapilar()`.
5. Las coloca en el destino con `apilar()`.

Eso ocurre en [mover:L151-L194](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/juego.py#L151-L194), entre las lineas `151` y `194`.

La pila tambien aparece en:

- La generacion del tablero, cuando se crean los tubos con `Pila(self.capacidad)`, ocurre entre las lineas `85` y `120` en [_generar_tubos:L85-L120](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/juego.py#L85-L120)
- La validacion de movimientos, cuando se consulta la cima y si el tubo esta vacio o lleno, ocurre entre las lineas `125` y `149` en [movimiento_valido:L125-L149](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/juego.py#L125-L149)
- El sistema de deshacer, que usa una pila auxiliar `deshacer_pila` para revertir el ultimo movimiento, ocurre entre las lineas `196` y `216` en [deshacer:L196-L216](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/juego.py#L196-L216)

## 10. Como funciona la cola en el proyecto

### Cola

La `Cola` se usa para historial y sugerencias.

- Clase cola: [cola.py:L22-L77](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/cola.py#L22-L77), entre las lineas `22` y `77`
- `encolar()`: [cola.py:L33-L35](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/cola.py#L33-L35), entre las lineas `33` y `35`
- `desencolar()`: [cola.py:L37-L41](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/cola.py#L37-L41), entre las lineas `37` y `41`
- `frente()`: [cola.py:L43-L47](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/cola.py#L43-L47), entre las lineas `43` y `47`

Como funciona dentro del juego:

- La cola sigue el orden `FIFO` (`First In, First Out`).
- El primer elemento que entra es el primero que sale.
- Esto sirve cuando interesa mantener el orden exacto en que ocurrieron los eventos.

En este proyecto se usa en dos partes:

1. Historial de movimientos.
2. Cola de sugerencias o pistas.

### Cola en el historial

- Cada vez que el jugador hace una jugada valida, el movimiento se guarda con `encolar()`.
- Asi el historial conserva exactamente el orden en que se hicieron las jugadas.
- Luego el frontend lo consulta y lo muestra en pantalla.


- Historial y sugerencias se crean entre las lineas `55` y `57` en [juego.py:L55-L57](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/juego.py#L55-L57)
- El historial encola movimientos entre las lineas `174` y `181` en [juego.py:L174-L181](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/juego.py#L174-L181)
- Las sugerencias se encolan entre las lineas `257` y `264` en [juego.py:L257-L264](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/juego.py#L257-L264)


Flujo del historial:

1. El jugador mueve un tubo.
2. El modelo registra los datos del movimiento.
3. Ese movimiento entra al final de la cola con `encolar()`.
4. Cuando se pide el historial, se devuelve en el mismo orden en que se jugo.

La ruta que entrega el historial es [historial:L138-L142](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/controllers/juego_controller.py#L138-L142), entre las lineas `138` y `142`, y el frontend lo muestra en [mostrarHistorial:L220-L240](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/views/static/js/juego.js#L220-L240), entre las lineas `220` y `240`.

### Cola en las sugerencias

- Cuando el jugador pulsa el boton de pista, el juego calcula una secuencia de movimientos para llegar a la solucion.
- Esa secuencia se guarda en `self.sugerencias`, que es una cola.
- El frente de la cola es siempre la proxima pista que se debe mostrar.
- Si el jugador sigue esa pista, se elimina con `desencolar()` y se pasa a la siguiente.
- Si el jugador hace otro movimiento distinto, la cola de sugerencias se limpia porque el plan ya no coincide con el nuevo estado del tablero.

Eso se ve en [sugerencia:L251-L264](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/juego.py#L251-L264), entre las lineas `251` y `264`, y en el ajuste de pistas dentro de [mover:L186-L193](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/juego.py#L186-L193), entre las lineas `186` y `193`.

## 11. Diferencia entre ambas en este proyecto

- La `pila` modela la mecanica del tubo: solo importa el color de arriba.
- La `cola` modela el orden de eventos: movimientos realizados o pasos sugeridos.
- La `pila` resuelve el comportamiento fisico del juego.
- La `cola` resuelve el seguimiento de acciones en orden.

## 12. Que devuelve el backend al frontend

El formato que consume el frontend sale de [estado_publico:L383-L397](file:///c:/Users/ALEXANDER/Documents/trae_projects/2doproyect_ed1_/models/juego.py#L383-L397), entre las lineas `383` y `397`.

Campos principales:

- `tubos`
- `capacidad`
- `num_tubos`
- `movimientos`
- `dificultad`
- `ganado`
- `puede_deshacer`
- `historial`

Eso explica por que el frontend puede:

- dibujar tubos,
- actualizar contador,
- habilitar o deshabilitar deshacer,
- mostrar victoria,
- y reconstruir el historial.

## 13. En una frase

El `frontend` manda acciones con `fetch`, el `controller` de Flask recibe la peticion HTTP, el `model` ejecuta la logica del juego y luego devuelve un JSON que el `frontend` usa para volver a pintar la interfaz.
