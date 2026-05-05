import tkinter as tk
from tkinter import ttk
from time import strftime
import ctypes

class FinalLockedClock:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Floating Timestamp")
        
        self.is_dark_mode = True
        self.is_config_open = False
        self.target_ratio = 3.0
        
        # Simpan ukuran terakhir agar tidak melompat saat ganti mode
        self.last_w = 210
        self.last_h = 70
        
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.attributes("-alpha", 0.7)
        
        # Mengizinkan ukuran yang lebih kecil (Sesuai permintaan Anda)
        self.root.minsize(150, 50) 

        # Trik Taskbar
        GWL_EXSTYLE = -20
        WS_EX_APPWINDOW = 0x00040000
        hwnd = ctypes.windll.user32.GetParent(self.root.winfo_id())
        style = ctypes.windll.user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
        style = style | WS_EX_APPWINDOW
        ctypes.windll.user32.SetWindowLongW(hwnd, GWL_EXSTYLE, style)

        self.main_frame = tk.Frame(self.root, bg='black')
        self.main_frame.pack(expand=True, fill='both')

        self.label = tk.Label(
            self.main_frame, 
            background='black', foreground='white',
            font=('Consolas', 12, 'bold'), cursor="fleur"
        )
        self.label.pack(expand=True, fill='both')

        # Panel Pengaturan
        self.config_frame = tk.Frame(self.root, bg='#1e1e1e')
        slider_container = tk.Frame(self.config_frame, bg='#1e1e1e')
        slider_container.pack(side='left', fill='x', expand=True, padx=5)
        
        self.opacity_slider = ttk.Scale(
            slider_container, from_=0.1, to=1.0, 
            orient='horizontal', command=self.update_opacity
        )
        self.opacity_slider.set(0.7)
        self.opacity_slider.pack(side='left', fill='x', expand=True, padx=5)

        self.theme_btn = tk.Button(
            self.config_frame, text="🌓", command=self.toggle_theme,
            bg='#333', fg='white', relief='flat', font=('Arial', 7, 'bold'), width=2
        )
        self.theme_btn.pack(side='right', padx=5, pady=2)

        # Bindings
        self.label.bind("<Button-1>", self.start_move)
        self.label.bind("<B1-Motion>", self.do_move)
        self.label.bind("<Button-3>", self.toggle_config_panel)
        
        self.root.bind("<Configure>", self.on_window_update)

        self.update_time()
        # Ukuran awal yang lebih kecil
        self.root.geometry(f"{self.last_w}x{self.last_h}")
        self.root.mainloop()

    def update_time(self):
        string = strftime('%a, %d %b %Y\n%H:%M:%S')
        self.label.config(text=string)
        self.label.after(1000, self.update_time)

    def update_opacity(self, _):
        self.root.attributes("-alpha", self.opacity_slider.get())

    def toggle_theme(self):
        self.is_dark_mode = not self.is_dark_mode
        bg_color = 'black' if self.is_dark_mode else 'white'
        fg_color = 'white' if self.is_dark_mode else 'black'
        self.main_frame.config(bg=bg_color)
        self.label.config(bg=bg_color, fg=fg_color)

    def toggle_config_panel(self, event):
        # Catat ukuran terakhir sebelum ganti mode
        self.last_w = self.root.winfo_width()
        self.last_h = self.root.winfo_height()
        
        self.is_config_open = not self.is_config_open
        
        if self.is_config_open:
            self.config_frame.pack(side='bottom', fill='x')
            self.root.overrideredirect(False)
        else:
            self.config_frame.pack_forget()
            self.root.overrideredirect(True)
        
        # Paksa kembali ke ukuran terakhir agar tidak berubah drastis
        self.root.geometry(f"{self.last_w}x{self.last_h}")
        self.root.update()

    def on_window_update(self, event):
        # Hanya jalankan jika ukuran benar-benar berubah oleh user
        curr_w = self.root.winfo_width()
        curr_h = self.root.winfo_height()
        
        # Logika Kunci Rasio
        ideal_w = int(curr_h * self.target_ratio)
        if abs(curr_w - ideal_w) > 5:
            self.root.geometry(f"{ideal_w}x{curr_h}")

        # Update Font: Menggunakan rasio yang lebih pas untuk ukuran kecil
        h_label = self.main_frame.winfo_height()
        new_size = int(h_label * 0.22)
        if new_size < 8: new_size = 8
        self.label.config(font=('Consolas', new_size, 'bold'))

    def start_move(self, event):
        self.x = event.x
        self.y = event.y

    def do_move(self, event):
        deltax = event.x - self.x
        deltay = event.y - self.y
        x = self.root.winfo_x() + deltax
        y = self.root.winfo_y() + deltay
        self.root.geometry(f"+{x}+{y}")

if __name__ == "__main__":
    FinalLockedClock()