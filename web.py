"""
Edge Rewards Auto Searcher v3 - GUI Control Box
------------------------------------------------
- Opens a small Start/Stop window
- YOU open Edge manually and log into whichever account you want
- Click Start → script types searches into Bing automatically
- Opens a new tab before every search (Ctrl+T)
- Closes tabs every 5 searches (Ctrl+W)
- 25 searches total
"""

import time
import random
import threading
import tkinter as tk
from tkinter import font as tkfont
import pyautogui
import pyperclip

# ─────────────────────────────────────────────
# CONFIGURATION
# ─────────────────────────────────────────────
SEARCH_COUNT   = 25
WAIT_BEFORE    = 3      # seconds to wait after opening new tab before typing
WAIT_AFTER     = 6      # seconds to stay on results page
CLOSE_EVERY    = 5      # close tabs every N searches

# ─────────────────────────────────────────────
# 25 SEARCH QUERIES
# ─────────────────────────────────────────────
SEARCH_QUERIES = [
    "best movies to watch this weekend",
    "how to make pasta from scratch",
    "weather forecast this week",
    "top 10 travel destinations 2025",
    "how to learn guitar for beginners",
    "benefits of drinking green tea",
    "best budget smartphones 2025",
    "how to improve sleep quality",
    "easy healthy breakfast recipes",
    "how to start a small business",
    "best sci-fi books of all time",
    "how to fix slow internet connection",
    "world news today",
    "how to meditate for beginners",
    "best hiking trails near me",
    "tips for saving money fast",
    "how to learn a new language quickly",
    "what is machine learning",
    "best coffee shops in the world",
    "how to take better photos with phone",
    "history of the Roman Empire",
    "how to make sourdough bread",
    "best productivity apps 2025",
    "how does the stock market work",
    "tips for working from home",
]

# ─────────────────────────────────────────────
# GLOBALS
# ─────────────────────────────────────────────
running = False
search_thread = None

# ─────────────────────────────────────────────
# SEARCH LOGIC
# ─────────────────────────────────────────────
def do_searches(status_var, progress_var, start_btn, stop_btn):
    global running

    queries = SEARCH_QUERIES.copy()
    random.shuffle(queries)

    # Give user 3 seconds to click Edge after hitting Start
    for i in range(3, 0, -1):
        if not running:
            return
        status_var.set(f"Starting in {i}s... click Edge now!")
        time.sleep(1)

    tabs_open = 0

    for i, query in enumerate(queries, start=1):
        if not running:
            break

        status_var.set(f"[{i}/{SEARCH_COUNT}] Searching: {query[:35]}...")
        progress_var.set(int((i / SEARCH_COUNT) * 100))

        # Open new tab with Ctrl+T
        pyautogui.hotkey('ctrl', 't')
        time.sleep(WAIT_BEFORE + random.uniform(0.5, 1.0))

        if not running:
            break

        # Go to Bing by typing in address bar
        pyautogui.hotkey('ctrl', 'l')
        time.sleep(0.5)
        pyautogui.typewrite('https://www.bing.com', interval=0.05)
        pyautogui.press('enter')
        time.sleep(2.5 + random.uniform(0.5, 1.0))

        if not running:
            break

        #Go to Bing by typing in address bar
        pyautogui.hotkey('ctrl', 'l')
        time.sleep(0.5)
        pyperclip.copy('https://www.bing.com')
        pyautogui.hotkey('ctrl', 'v')
        pyautogui.press('enter')
        time.sleep(3 + random.uniform(0.5, 1.0))

        if not running:
            break

        #Click Bing search box and type the search words
        pyautogui.hotkey('alt', 'd')  # focus address bar
        time.sleep(0.3)
        pyautogui.hotkey('ctrl', 'a')
        pyautogui.press('tab')        # jump into page / search box
        time.sleep(0.5)
        pyautogui.hotkey('ctrl', 'f') # open find — then escape to land focus on page
        pyautogui.press('escape')
        time.sleep(0.3)
        pyperclip.copy(query)         # copy just the words e.g. "best movies to watch
        pyautogui.hotkey('ctrl', 'v') # paste into Bing search box
        time.sleep(random.uniform(0.4, 0.8))
        pyautogui.press('enter')

        tabs_open += 1

        # Wait on results page
        time.sleep(WAIT_AFTER + random.uniform(0.5, 1.5))

        if not running:
            break

        # Close tabs every CLOSE_EVERY searches
        if tabs_open >= CLOSE_EVERY:
            status_var.set(f"Closing {CLOSE_EVERY} tabs...")
            for _ in range(CLOSE_EVERY):
                pyautogui.hotkey('ctrl', 'w')
                time.sleep(0.4)
            tabs_open = 0
            time.sleep(0.5)

    # Close any remaining tabs
    if tabs_open > 0 and running:
        status_var.set(f"Closing remaining tabs...")
        for _ in range(tabs_open):
            pyautogui.hotkey('ctrl', 'w')
            time.sleep(0.4)

    running = False
    if i == SEARCH_COUNT:
        status_var.set("✅ Done! Check your Rewards dashboard.")
        progress_var.set(100)
    else:
        status_var.set("⛔ Stopped.")

    start_btn.config(state=tk.NORMAL)
    stop_btn.config(state=tk.DISABLED)


# ─────────────────────────────────────────────
# GUI
# ─────────────────────────────────────────────
def start_search(status_var, progress_var, start_btn, stop_btn):
    global running, search_thread
    running = True
    start_btn.config(state=tk.DISABLED)
    stop_btn.config(state=tk.NORMAL)
    search_thread = threading.Thread(
        target=do_searches,
        args=(status_var, progress_var, start_btn, stop_btn),
        daemon=True
    )
    search_thread.start()


def stop_search(status_var, start_btn, stop_btn):
    global running
    running = False
    status_var.set("⛔ Stopping after current search...")
    stop_btn.config(state=tk.DISABLED)
    start_btn.config(state=tk.NORMAL)


def build_gui():
    root = tk.Tk()
    root.title("Edge Rewards Searcher")
    root.geometry("380x260")
    root.resizable(False, False)
    root.configure(bg="#1e1e2e")
    root.attributes("-topmost", True)   # Always on top

    title_font = tkfont.Font(family="Segoe UI", size=13, weight="bold")
    label_font = tkfont.Font(family="Segoe UI", size=9)
    btn_font   = tkfont.Font(family="Segoe UI", size=10, weight="bold")

    # Title
    tk.Label(root, text="Edge Rewards Searcher",
             font=title_font, bg="#1e1e2e", fg="#cdd6f4").pack(pady=(16, 2))

    tk.Label(root, text="Open Edge, log into your account, then click Start.",
             font=label_font, bg="#1e1e2e", fg="#a6adc8").pack(pady=(0, 12))

    # Status
    status_var = tk.StringVar(value="Ready — open Edge and click Start.")
    tk.Label(root, textvariable=status_var, font=label_font,
             bg="#1e1e2e", fg="#89dceb", wraplength=340).pack(pady=(0, 8))

    # Progress bar (manual canvas)
    progress_var = tk.IntVar(value=0)
    bar_bg = tk.Canvas(root, width=320, height=14, bg="#313244",
                       highlightthickness=0, bd=0)
    bar_bg.pack(pady=(0, 14))
    bar_fill = bar_bg.create_rectangle(0, 0, 0, 14, fill="#89b4fa", width=0)

    def update_bar(*args):
        w = int(progress_var.get() * 320 / 100)
        bar_bg.coords(bar_fill, 0, 0, w, 14)

    progress_var.trace_add("write", update_bar)

    # Buttons
    btn_frame = tk.Frame(root, bg="#1e1e2e")
    btn_frame.pack()

    stop_btn = tk.Button(btn_frame, text="⛔  Stop", font=btn_font,
                         bg="#f38ba8", fg="#1e1e2e", width=10,
                         relief="flat", cursor="hand2",
                         state=tk.DISABLED,
                         command=lambda: stop_search(status_var, start_btn, stop_btn))
    stop_btn.grid(row=0, column=1, padx=8)

    start_btn = tk.Button(btn_frame, text="▶  Start", font=btn_font,
                          bg="#a6e3a1", fg="#1e1e2e", width=10,
                          relief="flat", cursor="hand2",
                          command=lambda: start_search(status_var, progress_var, start_btn, stop_btn))
    start_btn.grid(row=0, column=0, padx=8)

    # Search count label
    tk.Label(root, text=f"25 searches  •  6s per search  •  closes every 5 tabs",
             font=label_font, bg="#1e1e2e", fg="#585b70").pack(pady=(14, 0))

    root.mainloop()


# ─────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────
if __name__ == "__main__":
    build_gui()