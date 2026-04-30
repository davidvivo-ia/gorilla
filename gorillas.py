"""
GORILLAS.PY  —  Remake en Python del clásico GORILLAS.BAS (QBasic, 1990)
Requiere:  pip install pygame
Controles: Tab=cambiar campo | Números=escribir valor | Enter=lanzar | R=reiniciar | Esc=salir
"""

import math
import random
import sys
import pygame

# ── Dimensiones y constantes físicas ──────────────────────────────────────────
W, H   = 1280, 720
FPS    = 60
GRAV   = 9.8      # gravedad (píxeles/s²  × escala interna)
SCALE  = 2.6      # factor de escala del movimiento

# ── Colores ────────────────────────────────────────────────────────────────────
SKY    = ( 18,  22,  52)
WHITE  = (255, 255, 255)
BLACK  = (  0,   0,   0)
YELLOW = (255, 210,  55)
ORANGE = (255, 140,  30)
RED    = (220,  50,  50)
LGREEN = ( 80, 170,  80)
BODY   = (108,  70,  24)   # color gorila
TTEXT  = (230, 230, 210)   # texto HUD

WIN_COLS = [(255, 242, 140), (255, 165, 60), (80, 160, 255), (35, 35, 55)]


# ── Generación de ciudad ───────────────────────────────────────────────────────
def make_city():
    """Devuelve lista de dicts con los datos de cada edificio."""
    city = []
    x = 0
    while x < W:
        bw = random.randint(65, 118)
        if x + bw > W:
            bw = W - x
        bh    = random.randint(160, 420)
        by    = H - bh
        base  = random.randint(55, 125)
        color = (base, base + random.randint(0, 22), base + random.randint(18, 55))

        windows = []
        for wx in range(x + 8, x + bw - 14, 17):
            for wy in range(by + 12, H - 18, 22):
                windows.append({
                    "rect":  pygame.Rect(wx, wy, 9, 13),
                    "color": random.choice(WIN_COLS),
                })

        city.append({
            "rect":    pygame.Rect(x, by, bw, bh),
            "color":   color,
            "windows": windows,
        })
        x += bw
    return city


def place_gorillas(city):
    """Devuelve (g1, g2) como dicts con x, y, arm."""
    lb = random.choice(city[1:4])
    rb = random.choice(city[-4:-1])

    def make_g(b):
        gx = b["rect"].x + b["rect"].w // 2 - 22
        gy = b["rect"].y - 60
        return {"x": gx, "y": gy, "arm": "down"}

    return make_g(lb), make_g(rb)


# ── Dibujo de gorila ───────────────────────────────────────────────────────────
def draw_gorilla(surf, g):
    x, y = g["x"], g["y"]
    arm  = g["arm"]

    # cuerpo
    pygame.draw.rect(surf, BODY, (x+10, y+18, 24, 26), border_radius=7)
    # cabeza
    pygame.draw.circle(surf, BODY, (x+22, y+10), 11)
    # ojos
    pygame.draw.circle(surf, BLACK, (x+18, y+8), 2)
    pygame.draw.circle(surf, BLACK, (x+26, y+8), 2)
    # piernas
    pygame.draw.line(surf, BODY, (x+16, y+44), (x+12, y+60), 5)
    pygame.draw.line(surf, BODY, (x+28, y+44), (x+32, y+60), 5)
    # brazos según estado
    if arm == "up_right":
        pygame.draw.line(surf, BODY, (x+10, y+22), (x+ 6, y+40), 5)
        pygame.draw.line(surf, BODY, (x+34, y+22), (x+44, y+ 2), 5)
    elif arm == "up_left":
        pygame.draw.line(surf, BODY, (x+10, y+22), (x+ 0, y+ 2), 5)
        pygame.draw.line(surf, BODY, (x+34, y+22), (x+38, y+40), 5)
    else:
        pygame.draw.line(surf, BODY, (x+10, y+22), (x+ 6, y+40), 5)
        pygame.draw.line(surf, BODY, (x+34, y+22), (x+38, y+40), 5)


# ── Dibujo del sol ─────────────────────────────────────────────────────────────
SUN_X, SUN_Y = W // 2, 80

def draw_sun(surf, hit):
    x, y = SUN_X, SUN_Y
    pygame.draw.circle(surf, YELLOW, (x, y), 24)
    for deg in range(0, 360, 45):
        r = math.radians(deg)
        ex = int(x + math.cos(r) * 40)
        ey = int(y + math.sin(r) * 40)
        pygame.draw.line(surf, YELLOW, (x, y), (ex, ey), 3)
    pygame.draw.circle(surf, BLACK, (x-8, y-6), 3)
    pygame.draw.circle(surf, BLACK, (x+8, y-6), 3)
    if hit:
        pygame.draw.circle(surf, BLACK, (x, y+8), 5, 2)
    else:
        pygame.draw.arc(surf, BLACK, (x-10, y+1, 20, 14),
                        math.radians(200), math.radians(340), 2)


# ── Estado del juego ───────────────────────────────────────────────────────────
def new_state():
    city = make_city()
    g1, g2 = place_gorillas(city)
    return {
        "city":      city,
        "gorillas":  [g1, g2],
        "banana":    None,       # dict o None
        "expl":      [],         # [(x,y,frame), ...]
        "wind":      random.randint(-20, 20),
        "sun_hit":   False,
        "turn":      random.randint(0, 1),
        "score":     [0, 0],
        "names":     ["Jugador 1", "Jugador 2"],
        "ang":       "45",
        "vel":       "60",
        "field":     "ang",      # campo activo en el HUD
        "msg":       "",
    }


def reset_round(st):
    """Renueva ciudad y viento manteniendo puntuación."""
    city = make_city()
    g1, g2 = place_gorillas(city)
    st["city"]     = city
    st["gorillas"] = [g1, g2]
    st["banana"]   = None
    st["expl"]     = []
    st["wind"]     = random.randint(-20, 20)
    st["sun_hit"]  = False
    st["msg"]      = f"Turno de {st['names'][st['turn']]}"


# ── Lanzamiento ────────────────────────────────────────────────────────────────
def launch(st):
    try:
        ang = max(0.0, min(180.0, float(st["ang"])))
        vel = max(1.0, min(200.0, float(st["vel"])))
    except ValueError:
        st["msg"] = "⚠  Escribe un número válido"
        return

    t    = st["turn"]
    g    = st["gorillas"][t]
    g["arm"] = "up_right" if t == 0 else "up_left"

    rad = math.radians(ang)
    dx  = 1 if t == 0 else -1
    # punto de lanzamiento: mano levantada
    sx = g["x"] + (38 if t == 0 else 6)
    sy = g["y"] + 2

    st["banana"] = {
        "x":   float(sx),
        "y":   float(sy),
        "vx":  math.cos(rad) * vel * dx,
        "vy": -math.sin(rad) * vel,
        "own": t,
        "rot": 0.0,
    }
    st["msg"] = "En vuelo…"


# ── Física y colisiones ────────────────────────────────────────────────────────
def update(st, dt):
    b = st["banana"]
    if b is None:
        return

    b["x"]   += b["vx"] * dt * SCALE
    b["y"]   += b["vy"] * dt * SCALE
    b["vx"]  += st["wind"] * dt * 0.5
    b["vy"]  += GRAV * dt * 9.5
    b["rot"]  = (b["rot"] + 460 * dt) % 360

    # Toca el sol
    if math.hypot(b["x"] - SUN_X, b["y"] - SUN_Y) < 28:
        st["sun_hit"] = True

    br = pygame.Rect(int(b["x"]) - 8, int(b["y"]) - 8, 16, 16)

    # Colisión con gorila enemigo
    for i, g in enumerate(st["gorillas"]):
        if i != b["own"]:
            gr = pygame.Rect(g["x"], g["y"], 44, 60)
            if br.colliderect(gr):
                st["score"][b["own"]] += 1
                st["expl"].append((int(b["x"]), int(b["y"]), 12))
                winner = st["names"][b["own"]]
                sc     = st["score"]
                st["msg"]    = f"¡IMPACTO!  Punto para {winner}  [{sc[0]} - {sc[1]}]"
                st["banana"] = None
                st["turn"]   = 1 - st["turn"]
                return

    # Colisión con edificio
    for bld in st["city"]:
        if br.colliderect(bld["rect"]):
            st["expl"].append((int(b["x"]), int(b["y"]), 10))
            st["banana"] = None
            st["turn"]   = 1 - st["turn"]
            st["msg"]    = f"Falló. Turno de {st['names'][st['turn']]}"
            return

    # Sale de pantalla
    if b["x"] < -80 or b["x"] > W + 80 or b["y"] > H + 80:
        st["banana"] = None
        st["turn"]   = 1 - st["turn"]
        st["msg"]    = f"Se perdió. Turno de {st['names'][st['turn']]}"


# ── Entrada de teclado ─────────────────────────────────────────────────────────
def on_key(st, ev):
    k = ev.key
    if k == pygame.K_TAB:
        st["field"] = "vel" if st["field"] == "ang" else "ang"
        return
    if k == pygame.K_RETURN:
        if st["banana"] is None:
            launch(st)
        return
    if k == pygame.K_BACKSPACE:
        f = st["field"]
        st[f] = st[f][:-1]
        return
    c = ev.unicode
    if c and c in "0123456789.":
        f = st["field"]
        if len(st[f]) < 6:
            st[f] += c


# ── Dibujo del frame ───────────────────────────────────────────────────────────
def draw_frame(surf, st, fonts):
    fn, fb, fs = fonts
    surf.fill(SKY)

    # Sol
    draw_sun(surf, st["sun_hit"])

    # Ciudad
    for bld in st["city"]:
        pygame.draw.rect(surf, bld["color"], bld["rect"])
        for w in bld["windows"]:
            pygame.draw.rect(surf, w["color"], w["rect"])

    # Gorilas
    for g in st["gorillas"]:
        draw_gorilla(surf, g)

    # Banana
    b = st["banana"]
    if b is not None:
        s = pygame.Surface((26, 26), pygame.SRCALPHA)
        pygame.draw.arc(s, (255, 225, 40),
                        (3, 5, 20, 16),
                        math.radians(200), math.radians(340), 5)
        rs = pygame.transform.rotate(s, b["rot"])
        rr = rs.get_rect(center=(int(b["x"]), int(b["y"])))
        surf.blit(rs, rr)

    # Explosiones
    new_expl = []
    for x, y, f in st["expl"]:
        r = (13 - f) * 7
        if r > 0:
            pygame.draw.circle(surf, ORANGE, (x, y), r)
            pygame.draw.circle(surf, RED,    (x, y), max(2, r // 2))
        if f > 0:
            new_expl.append((x, y, f - 1))
    st["expl"] = new_expl

    # Viento (flecha centrada abajo)
    bx, by2 = W // 2, H - 22
    ln = st["wind"] * 9
    if ln != 0:
        pygame.draw.line(surf, ORANGE, (bx, by2), (bx + ln, by2), 4)
        d = 1 if ln > 0 else -1
        tip = bx + ln
        pygame.draw.line(surf, ORANGE, (tip, by2), (tip - 11*d, by2 - 7), 4)
        pygame.draw.line(surf, ORANGE, (tip, by2), (tip - 11*d, by2 + 7), 4)
    wlbl = fs.render(f"Viento: {st['wind']:+d}", True, TTEXT)
    surf.blit(wlbl, (W//2 - wlbl.get_width()//2, H - 48))

    # HUD: nombres y marcador
    surf.blit(fn.render(st["names"][0], True, TTEXT), (16, 12))
    p2 = fn.render(st["names"][1], True, TTEXT)
    surf.blit(p2, (W - p2.get_width() - 16, 12))
    sc = fb.render(f"{st['score'][0]}  ·  {st['score'][1]}", True, WHITE)
    surf.blit(sc, (W//2 - sc.get_width()//2, 8))

    # Panel de entrada (izquierda)
    aa = "▶" if st["field"] == "ang" else "  "
    av = "▶" if st["field"] == "vel" else "  "
    lines = [
        f"Turno : {st['names'][st['turn']]}",
        f"{aa} Ángulo   : {st['ang']}°",
        f"{av} Velocidad: {st['vel']}",
        "Tab=cambiar  Enter=lanzar  R=reiniciar  Esc=salir",
    ]
    for i, line in enumerate(lines):
        surf.blit(fs.render(line, True, TTEXT), (16, 52 + i * 22))

    # Mensaje centrado
    msg = fn.render(st["msg"], True, YELLOW)
    surf.blit(msg, (W//2 - msg.get_width()//2, H - 82))

    pygame.display.flip()


# ── Bucle principal ────────────────────────────────────────────────────────────
def main():
    pygame.init()
    screen = pygame.display.set_mode((W, H))
    pygame.display.set_caption("Gorillas en Python")
    clock  = pygame.time.Clock()

    fonts = (
        pygame.font.SysFont("consolas", 22),
        pygame.font.SysFont("consolas", 40, bold=True),
        pygame.font.SysFont("consolas", 17),
    )

    st = new_state()
    st["msg"] = f"Turno de {st['names'][st['turn']]}"

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0

        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                running = False

            elif ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_ESCAPE:
                    running = False

                elif ev.key == pygame.K_r:
                    reset_round(st)

                # Si hay impacto (banana=None tras hit) reinicia ronda
                elif ev.key == pygame.K_SPACE and st["banana"] is None and "IMPACTO" in st["msg"]:
                    reset_round(st)

                else:
                    on_key(st, ev)

        # Reiniciar ronda automáticamente 1.2 s después de un impacto
        if st["banana"] is None and "IMPACTO" in st["msg"]:
            if not hasattr(st, "_hit_timer"):
                st["_hit_timer"] = pygame.time.get_ticks()
            elif pygame.time.get_ticks() - st["_hit_timer"] > 1200:
                del st["_hit_timer"]
                reset_round(st)
        else:
            if hasattr(st, "_hit_timer"):
                del st["_hit_timer"]

        # Resetear brazos si no hay banana en vuelo
        if st["banana"] is None:
            for g in st["gorillas"]:
                g["arm"] = "down"

        update(st, dt)
        draw_frame(screen, st, fonts)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
