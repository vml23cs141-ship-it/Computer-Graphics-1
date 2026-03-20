Import matplotlib.pyplot as plt
Def draw_line_dda(x_start, y_start, x_end, y_end):
    Xs, ys = [], []

    Dx = x_end – x_start
    Dy = y_end – y_star
    Step_count = max(abs(dx), abs(dy))
    X_step = dx / step_count
    Y_step = dy / step_count
    X_curr, y_curr = x_start, y_start
    For _ in range(step_count + 1):
        Xs.append(round(x_curr))
        Ys.append(round(y_curr))
        X_curr += x_step
        Y_curr += y_step
    Return xs, ys
Def draw_circle_bresenham(cx, cy, radius):
    Xs, ys = [], []
    X = 0
    Y = radius
    Decision = 3 – 2 * radius
    Def plot_symmetric_points(px, py):
        Pts = [
            (cx + px, cy + py), (cx – px, cy + py),
            (cx + px, cy – py), (cx – px, cy – py),
            (cx + py, cy + px), (cx – py, cy + px),
            (cx + py, cy – px), (cx – py, cy – px)
        ]
        For xp, yp in pts:
            Xs.append(xp)
            Ys.append(yp)

    While x <= y:
        Plot_symmetric_points(x, y)

        If decision < 0:
            Decision += 4 * x + 6
        Else:
            Decision += 4 * (x – y) + 10
            Y -= 1
        X += 1
    Return xs, ys
Car_outline = [
    (35, 35, 150, 35),
    (150, 35, 150, 80),
    (150, 80, 35, 80),
    (35, 80, 35, 35)
]
Roof_outline = [
    (60, 80, 80, 110),
    (80, 110, 120, 110),
    (120, 110, 140, 80)
]
Window_divider = (100, 110, 100, 80)
Plot_x, plot_y = [], []
For segment in car_outline + roof_outline + [window_divider]:
    Lx, ly = draw_line_dda(*segment)
    Plot_x.extend(lx)
    Plot_y.extend(ly)
W1x, w1y = draw_circle_bresenham(70, 25, 15)
W2x, w2y = draw_circle_bresenham(130, 25, 15)

Plot_x.extend(w1x + w2x)
Plot_y.extend(w1y + w2y)

Plt.figure()
Plt.scatter(plot_x, plot_y, s=10)
Plt.gca().set_aspect(‘equal’)
Plt.title(“Car using DDA and Bresenham Algorithms”)
Plt.grid(True)
Plt.show()

