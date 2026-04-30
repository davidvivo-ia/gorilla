# 🦍 Gorillas en Python

Remake del clásico **GORILLAS.BAS** incluido con MS-DOS QBasic (Microsoft, 1990), reescrito en Python con Pygame.

Dos gorilas se lanzan bananas explosivas desde lo alto de los edificios de una ciudad aleatoria. El primero en acertar **5 impactos** gana la partida.

***

## 📋 Requisitos

- Python 3.10 o superior
- Pygame 2.x

***

## ⚙️ Instalación

```bash
# 1. Instalar Pygame (solo la primera vez)
pip install pygame

# 2. Ejecutar el juego
python gorillas.py
```

***

## 🎮 Controles

| Tecla | Acción |
|---|---|
| `←` / `→` | Cambiar ángulo ±1° |
| `Shift + ←` / `→` | Cambiar ángulo ±5° (más rápido) |
| `Espacio` (mantener) | Cargar potencia — la barra verde sube |
| `Espacio` (soltar) | **Lanzar** la banana |
| `R` | Reiniciar partida completa |
| `Esc` | Salir |

***

## 🕹️ Cómo se juega

1. **Jugador 1** (izquierda) y **Jugador 2** (derecha) se turnan.
2. Ajusta el **ángulo** con las flechas. La flecha amarilla sobre el gorila muestra la dirección de tiro.
3. Mantén `Espacio` para **cargar potencia**. La barra verde indica cuánta fuerza tendrá el lanzamiento.
   - Cuando la barra se pone **roja** estás al máximo de potencia.
4. Suelta `Espacio` para lanzar.
5. La banana sigue una **trayectoria parabólica** afectada por la gravedad y el **viento** (flecha naranja en la parte inferior).
6. El primero en acertar **5 impactos** gana. Aparece la pantalla de victoria y puedes pulsar `R` para una nueva partida.

### Consejos
- El **viento positivo (+)** empuja la banana hacia la derecha; el **negativo (−)**, hacia la izquierda. Compénsalo ajustando el ángulo.
- A mayor ángulo (cerca de 90°), la banana sube más alto y cae más cerca. A menor ángulo, vuela más lejos pero más tendido.
- El ángulo óptimo para máximo alcance sin viento es **45°**.
- Si golpeas el **sol** la banana lo atraviesa y su cara cambia de expresión 😮

***

## 📐 Referencia de ángulos

```
90°  ↑  (cae encima)
     │
     │
45° ─┘──────────────→  (máximo alcance)
     └──────────────→
10°                    (muy tendido, largo alcance)
```

- **Jugador 1** (tira hacia la derecha): usa ángulos entre 0° y 90°.
- **Jugador 2** (tira hacia la izquierda): usa ángulos entre 90° y 180°.

***

## ⚙️ Configuración

Al inicio del archivo `gorillas.py` puedes ajustar estos valores:

```python
PUNTOS_PARA_GANAR = 5    # Puntos necesarios para ganar (por defecto: 5)
MIN_VEL           = 10   # Potencia mínima
MAX_VEL           = 150  # Potencia máxima
CHARGE_RATE       = 80   # Velocidad de carga de potencia (unidades/segundo)
```

***

## 🏗️ Estructura del código

```
gorillas.py
│
├── Constantes y colores
├── make_city()          → genera el skyline aleatorio
├── place_gorillas()     → coloca los gorilas sobre edificios
├── gorilla_hitbox()     → hitbox con margen para colisiones
├── new_state()          → crea el estado inicial del juego
├── reset_round()        → nueva ronda (conserva puntuación)
├── full_reset()         → reinicia la partida completa
├── launch()             → calcula la física del lanzamiento
├── update()             → física con 8 sub-pasos por frame
├── draw_gorilla()       → dibuja el sprite del gorila
├── draw_sun()           → dibuja el sol (reacciona al impacto)
├── draw_angle_arrow()   → flecha de dirección de tiro
├── draw_power_bar()     → barra de potencia
├── draw_win_screen()    → pantalla de victoria
├── draw_frame()         → dibuja el frame completo
└── main()               → bucle principal de eventos
```

***

## 🔧 Solución de problemas

| Error | Causa | Solución |
|---|---|---|
| `ModuleNotFoundError: pygame` | Pygame no instalado | `pip install pygame` |
| `python: command not found` | Python no está en el PATH | Usa `python3` en vez de `python` |
| La ventana se cierra sola | Error en ejecución | Lanza desde la terminal para ver el mensaje |
| Pantalla negra al arrancar | Normal en Pygame | Espera 1-2 segundos |

***

## 📜 Créditos

- **Original**: GORILLAS.BAS — Microsoft QBasic 1.1 (1990), incluido con MS-DOS 5.0
- **Remake Python**: basado en la mecánica original documentada en [maizure.org](https://www.maizure.org/projects/decoded-qbasic-gorillas/)
- **Motor gráfico**: [Pygame](https://www.pygame.org/)

***

## 📄 Licencia

Proyecto educativo / uso personal. El juego original pertenece a Microsoft Corporation.
