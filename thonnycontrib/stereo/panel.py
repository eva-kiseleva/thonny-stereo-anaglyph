from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from PIL import ImageTk
from .core import create_anaglyph


def open_panel(parent):
    window = tk.Toplevel(parent)
    window.title("Создать стереоизображение")
    paths = [None, None]
    labels = [tk.StringVar(window, "Файл не выбран") for _ in paths]
    result = None

    def choose(index):
        nonlocal result
        path = filedialog.askopenfilename(parent=window, filetypes=[("PNG", "*.png")])
        if path:
            paths[index] = Path(path)
            labels[index].set(paths[index].name)
            result = None
            preview.configure(image="")
            save_button.configure(state="disabled")

    def build():
        nonlocal result
        if not all(paths):
            messagebox.showinfo("Выбор кадров", "Выберите левый и правый кадры.", parent=window)
            return
        try:
            result = create_anaglyph(*paths)
            small = result.copy()
            small.thumbnail((560, 350))
            preview.photo = ImageTk.PhotoImage(small, master=window)
            preview.configure(image=preview.photo)
            save_button.configure(state="normal")
        except (OSError, ValueError) as error:
            result = None
            preview.configure(image="")
            save_button.configure(state="disabled")
            messagebox.showerror("Ошибка обработки", str(error), parent=window)

    def save():
        path = filedialog.asksaveasfilename(parent=window, defaultextension=".png",
                                            filetypes=[("PNG", "*.png")])
        if path and result is not None:
            try:
                if Path(path).resolve() in [item.resolve() for item in paths]:
                    raise ValueError("Для результата выберите отдельный файл.")
                result.save(path, format="PNG")
            except (OSError, ValueError) as error:
                messagebox.showerror("Ошибка сохранения", str(error), parent=window)

    for index, name in enumerate(("Левый кадр", "Правый кадр")):
        ttk.Button(window, text=name, command=lambda i=index: choose(i)).grid(row=index, column=0, padx=8, pady=5)
        ttk.Label(window, textvariable=labels[index]).grid(row=index, column=1, sticky="w")
    ttk.Button(window, text="Создать", command=build).grid(row=2, column=0)
    save_button = ttk.Button(window, text="Сохранить PNG", command=save, state="disabled")
    save_button.grid(row=2, column=1)
    preview = ttk.Label(window)
    preview.grid(row=3, columnspan=2, padx=8, pady=8)
