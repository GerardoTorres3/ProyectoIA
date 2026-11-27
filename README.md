Laberinto con búsqueda en anchura
Proyecto de Inteligencia Artificial en Python. Encuentra el camino con menos movimientos entre la entrada y la salida de un laberinto de 5 × 5. Muestra el mapa en la terminal, marca la ruta encontrada y cuenta los movimientos. Si la salida está aislada, indica que no hay camino.
Cómo ejecutarlo
Necesitas Python 3. El proyecto usa la biblioteca estándar, así que puedes ejecutarlo directamente. Abre una terminal en la carpeta que contiene laberinto.py y corre:
python laberinto.py
Para probar el laberinto con la salida bloqueada:
python laberinto.py --bloqueado
Si tu equipo usa python3 o, en Windows, py, sustituye python por ese comando.
Qué verás en pantalla
Símbolo	Significado
S	Inicio
E	Salida
#	Pared
.	Casilla libre
*	Casilla intermedia de la ruta elegida


- Caso normal. El mapa tiene una ruta de 4 movimientos por arriba y otra de 8 por abajo. El programa marca la de 4 y muestra Movimientos: 4.
- Caso bloqueado. Dos paredes aíslan la salida. El programa muestra No hay camino hasta la salida..
Relación con la Inteligencia Artificial
El programa usa búsqueda en un espacio de estados. Cada casilla transitable es un estado. Las acciones posibles son moverse arriba, abajo, a la izquierda o a la derecha sin salir del mapa ni atravesar paredes. Cada movimiento cuesta una unidad.

Aplica la búsqueda en anchura (BFS). Usa una cola para explorar primero las casillas que están a un movimiento, después las que están a dos y así sucesivamente. Registra de qué casilla llegó a cada posición para evitar repetir visitas y reconstruir la ruta al encontrar la salida. Como todos los movimientos tienen el mismo costo, la primera vez que llega a la salida encuentra una ruta con el mínimo número de movimientos.

El enfoque de Russell y Norvig que mejor describe el proyecto es actuar racionalmente. Con el mapa disponible, el agente elige una secuencia de acciones que alcanza su objetivo con el menor costo posible. En este caso, el criterio de éxito es llegar a la salida en la menor cantidad de movimientos.
