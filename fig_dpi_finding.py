import tkinter as tk

root = tk.Tk()

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()


screen_dpi = root.winfo_fpixels('1i')

screen_width = screen_width / screen_dpi
screen_height = screen_height / screen_dpi

print(f"width x height: {screen_width}x{screen_height} inches")
print(f"my screen dpi: {round(screen_dpi)}")

root.destroy()
