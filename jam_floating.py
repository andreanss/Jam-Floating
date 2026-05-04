import tkinter as tk
from time import strftime
import ctypes

class UltraTransparentClock:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Floating Timestamp")
        
        # 1. Menghilangkan seluruh frame jendela (termasuk Title Bar)
        self.root.overrideredirect(True)
        
        # 2. Trik agar tetap muncul di Taskbar meskipun tanpa frame
        # Kita memanggil fungsi Windows API
        GWL_EXSTYLE = -20
        WS_EX_APPWINDOW = 0x00040000
        
        hwnd = ctypes.windll.user32.GetParent(self.root.winfo_id())
        style = ctypes.windll.user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
        style = style | WS_EX_APPWINDOW
        ctypes.windll.user32.SetWindowLongW(hwnd, GWL_EXSTYLE, style)
        
        # Selalu di atas dan transparan
        self.root.attributes("-topmost", True)
        self.root.attributes("-alpha", 0.6) # Level transparansi (0.0 - 1.0)
        self.root.config(bg='black')

        # Label untuk jam
        self.label = tk.Label(
            self.root, 
            background='black', 
            foreground='white',
            cursor="fleur"
        )
        self.label.pack(expand=True, fill='both')

        # Interaksi
        self.label.bind("<Button-1>", self.start_move)
        self.label.bind("<B1-Motion>", self.do_move)
        self.label.bind("<Button-3>", self.toggle_resize_mode)
        
        # Responsive font
        self.root.bind("<Configure>", self.resize_font)

        self.update_time()
        self.root.geometry("300x100")
        self.is_resize_mode = False
        self.root.mainloop()

    def update_time(self):
        string = strftime('%a, %d %b %Y\n%H:%M:%S')
        self.label.config(text=string)
        self.label.after(1000, self.update_time)

    def start_move(self, event):
        self.x = event.x
        self.y = event.y

    def do_move(self, event):
        deltax = event.x - self.x
        deltay = event.y - self.y
        x = self.root.winfo_x() + deltax
        y = self.root.winfo_y() + deltay
        self.root.geometry(f"+{x}+{y}")

    def toggle_resize_mode(self, event):
        # Klik kanan untuk mengaktifkan/nonaktifkan border untuk resize
        self.is_resize_mode = not self.is_resize_mode
        self.root.overrideredirect(not self.is_resize_mode)
        # Refresh jendela agar efeknya terlihat
        self.root.update()

    def resize_font(self, event):
        new_height = self.root.winfo_height()
        new_font_size = int(new_height * 0.25)
        if new_font_size < 8: new_font_size = 8
        self.label.config(font=('Consolas', new_font_size, 'bold'))

if __name__ == "__main__":
    UltraTransparentClock()