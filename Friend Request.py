import tkinter as tk
import random
import math


# ── colour palette ──────────────────────────────────────────────
BG        = "#1a1a2e"   # deep navy
CARD      = "#16213e"   # slightly lighter navy
PINK      = "#ff6b9d"   # bubblegum pink
YELLOW    = "#ffd93d"   # golden yellow
CYAN      = "#6bcfff"   # sky cyan
GREEN     = "#6bcb77"   # mint green
WHITE     = "#f0f0f0"
PURPLE    = "#c77dff"


# ── floating particle class ──────────────────────────────────────
class Particle:
    def __init__(self, canvas, width, height):
        self.canvas = canvas
        self.width  = width
        self.height = height
        self.reset()

    def reset(self):
        self.x    = random.randint(0, self.width)
        self.y    = random.randint(0, self.height)
        self.size = random.uniform(2, 6)
        self.speed= random.uniform(0.3, 1.2)
        self.drift= random.uniform(-0.4, 0.4)
        self.color= random.choice([PINK, YELLOW, CYAN, PURPLE, GREEN])
        emoji_chars = ["✦", "★", "♥", "✿", "◆", "•"]
        self.char = random.choice(emoji_chars)
        self.id   = self.canvas.create_text(
            self.x, self.y,
            text=self.char,
            fill=self.color,
            font=("Arial", int(self.size * 3))
        )

    def move(self):
        self.y    -= self.speed
        self.x    += self.drift
        self.canvas.coords(self.id, self.x, self.y)
        if self.y < -20 or self.x < -20 or self.x > self.width + 20:
            self.canvas.coords(self.id,
                random.randint(0, self.width),
                self.height + 10)
            self.y = self.height + 10
            self.x = random.randint(0, self.width)


# ── popup window ─────────────────────────────────────────────────
def show_popup():
    popup = tk.Toplevel(root)
    popup.title("YAY! 🎉")
    popup.geometry("420x320")
    popup.configure(bg=BG)
    popup.resizable(False, False)

    # confetti canvas behind text
    pc = tk.Canvas(popup, width=420, height=320, bg=BG, highlightthickness=0)
    pc.place(x=0, y=0)

    # draw colourful blobs
    for _ in range(18):
        px = random.randint(10, 400)
        py = random.randint(10, 300)
        r  = random.randint(6, 18)
        c  = random.choice([PINK, YELLOW, CYAN, GREEN, PURPLE])
        pc.create_oval(px-r, py-r, px+r, py+r, fill=c, outline="")

    big = tk.Label(popup, text="🎊", font=("Arial", 52),
                   bg=BG, fg=WHITE)
    big.place(relx=0.5, rely=0.18, anchor="center")

    msg = tk.Label(popup,
                   text="Arre Thank U So Much Yaar!",
                   font=("Courier", 16, "bold"),
                   bg=BG, fg=YELLOW, wraplength=360)
    msg.place(relx=0.5, rely=0.52, anchor="center")

    sub = tk.Label(popup,
                   text="XD  :-)  ;)  (^_^)  ♥",
                   font=("Courier", 13),
                   bg=BG, fg=PINK)
    sub.place(relx=0.5, rely=0.70, anchor="center")

    close_btn = tk.Button(popup, text="💖 Yay!", font=("Courier", 11, "bold"),
                          bg=PINK, fg=BG, relief="flat", bd=0,
                          padx=16, pady=6, cursor="hand2",
                          command=popup.destroy)
    close_btn.place(relx=0.5, rely=0.88, anchor="center")

    # pulse the big emoji
    _pulse_label(big, popup)


def _pulse_label(lbl, win, sizes=(52, 48, 44, 48)):
    idx = [0]
    def step():
        if not win.winfo_exists():
            return
        lbl.configure(font=("Arial", sizes[idx[0] % len(sizes)]))
        idx[0] += 1
        win.after(160, step)
    step()


# ── "No" button evasion ──────────────────────────────────────────
def move_no_button(event=None):
    max_x = root.winfo_width()  - no_button.winfo_width()  - 10
    max_y = root.winfo_height() - no_button.winfo_height() - 10
    x = random.randint(10, max(11, max_x))
    y = random.randint(10, max(11, max_y))
    no_button.place(x=x, y=y)


# ── heart beat animation for title label ─────────────────────────
def heartbeat(lbl, sizes=(22, 24, 22, 20, 22)):
    idx = [0]
    def step():
        lbl.configure(font=("Courier", sizes[idx[0] % len(sizes)], "bold"))
        idx[0] += 1
        root.after(220, step)
    step()


# ── particle animation loop ───────────────────────────────────────
def animate_particles(particles):
    for p in particles:
        p.move()
    root.after(30, animate_particles, particles)


# ── yes button hover glow ─────────────────────────────────────────
def yes_enter(e):
    yes_button.configure(bg=GREEN, fg=BG)

def yes_leave(e):
    yes_button.configure(bg=PINK, fg=WHITE)


# ══════════════════════════════════════════════════════════════════
#  MAIN WINDOW
# ══════════════════════════════════════════════════════════════════
root = tk.Tk()
root.title("For You 💌")
root.geometry("480x480")
root.configure(bg=BG)
root.resizable(False, False)

# ── background canvas for particles ──────────────────────────────
bg_canvas = tk.Canvas(root, width=480, height=480,
                      bg=BG, highlightthickness=0)
bg_canvas.place(x=0, y=0)

# gradient-ish rectangles to add depth
for i in range(12):
    shade = int(26 + i * 2)
    color = f"#{shade:02x}{shade:02x}{min(shade+30, 80):02x}"
    bg_canvas.create_rectangle(0, i*40, 480, (i+1)*40,
                                fill=color, outline="")

# ── decorative border ring ────────────────────────────────────────
bg_canvas.create_rectangle(8, 8, 472, 472,
                            outline=PINK, width=2, dash=(6, 4))
bg_canvas.create_rectangle(14, 14, 466, 466,
                            outline=PURPLE, width=1, dash=(3, 7))

# ── floating particles ────────────────────────────────────────────
particles = [Particle(bg_canvas, 480, 480) for _ in range(22)]
animate_particles(particles)

# ── big emoji header ──────────────────────────────────────────────
emoji_lbl = tk.Label(root, text="(>_<) 💌", font=("Arial", 36),
                     bg=BG, fg=YELLOW)
emoji_lbl.place(relx=0.5, rely=0.13, anchor="center")

# ── title card ────────────────────────────────────────────────────
card = tk.Frame(root, bg=CARD, bd=0, relief="flat",
                width=380, height=90)
card.place(relx=0.5, rely=0.38, anchor="center")
card.pack_propagate(False)

question_label = tk.Label(card,
    text="Will You Be My Friend?",
    font=("Courier", 22, "bold"),
    bg=CARD, fg=WHITE, wraplength=360)
question_label.pack(expand=True)

heartbeat(question_label)

# ── sub label ─────────────────────────────────────────────────────
sub_lbl = tk.Label(root,
    text="Go on… tap Yes! You know you want to ★",
    font=("Courier", 11),
    bg=BG, fg=CYAN)
sub_lbl.place(relx=0.5, rely=0.56, anchor="center")

# ── YES button ────────────────────────────────────────────────────
yes_button = tk.Button(root,
    text="  ✔  Yes, of course!  ",
    font=("Courier", 13, "bold"),
    bg=PINK, fg=WHITE,
    relief="flat", bd=0,
    padx=18, pady=10,
    cursor="hand2",
    activebackground=GREEN,
    activeforeground=BG,
    command=show_popup)
yes_button.place(relx=0.5, rely=0.70, anchor="center")
yes_button.bind("<Enter>", yes_enter)
yes_button.bind("<Leave>", yes_leave)

# ── NO button (evasive) ───────────────────────────────────────────
no_button = tk.Button(root,
    text="  ✘  No  ",
    font=("Courier", 11),
    bg=PINK, fg=WHITE,
    relief="flat", bd=0,
    padx=12, pady=6,
    cursor="hand2",
    activebackground=GREEN,
    activeforeground=BG)
no_button.place(x=360, y=410)
no_button.bind("<Enter>", move_no_button)
no_button.bind("<Button-1>", move_no_button)

# ── bottom flavour text ───────────────────────────────────────────
foot = tk.Label(root,
    text="♥  Made with love  ♥",
    font=("Courier", 9),
    bg=BG, fg="#44445a")
foot.place(relx=0.5, rely=0.97, anchor="center")

root.mainloop()
