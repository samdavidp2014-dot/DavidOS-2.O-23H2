import tkinter as tk
from tkinter import filedialog, messagebox
import time
import os

# === Setup Save Folder ===
save_folder = "david_os_files"
os.makedirs(save_folder, exist_ok=True)

# === Boot Window ===
boot = tk.Tk()
boot.title("Booting David OS 2.0")
boot.attributes("-fullscreen", True)
boot.configure(bg="#000")

boot_label = tk.Label(boot, text="DAVID OPERATING SYSTEM", font=("Segoe UI", 40, "bold"), fg="white", bg="#000")
boot_label.pack(pady=200)

loading_label = tk.Label(boot, text="Loading...", font=("Segoe UI", 20), fg="white", bg="#000")
loading_label.pack()

progress = tk.Label(boot, text="", font=("Segoe UI", 16), fg="lime", bg="#000")
progress.pack(pady=30)

def boot_sequence():
    steps = [
        "Initializing kernel...",
        "Mounting file system...",
        "Launching services...",
        "Loading UI...",
        "Ready."
    ]
    for step in steps:
        progress.config(text=step)
        boot.update()
        time.sleep(1.2)
    boot.destroy()
    launch_desktop()

# === Desktop ===
def launch_desktop():
    root = tk.Tk()
    root.title("David OS 2.0")
    root.attributes("-fullscreen", True)

    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    # Background
    bg = tk.Canvas(root)
    bg.pack(fill="both", expand=True)
    bg.create_rectangle(0, 0, screen_width, screen_height, fill="#1e3c72")
    bg.create_text(screen_width//2, screen_height//2 - 100, text="David OS 2.0", font=("Segoe UI", 40, "bold"), fill="white")

    # Taskbar
    taskbar = tk.Frame(root, bg="#333", height=40)
    taskbar.place(x=0, y=screen_height - 40, width=screen_width)

    # Start Button
    def open_start():
        start_menu.place(x=screen_width//2 - 75, y=screen_height - 200)

    start_btn = tk.Button(taskbar, text="Start", bg="#444", fg="white", command=open_start)
    start_btn.place(x=screen_width//2 - 30, y=5, width=60, height=30)

    # Clock
    def update_clock():
        current_time = time.strftime("%H:%M:%S")
        clock_label.config(text=current_time)
        root.after(1000, update_clock)

    clock_label = tk.Label(taskbar, bg="#333", fg="white", font=("Segoe UI", 10))
    clock_label.place(x=screen_width - 80, y=10)
    update_clock()

    # === Notepad App ===
    def open_notepad():
        pad = tk.Toplevel(root)
        pad.title("Notepad")
        pad.geometry("400x300")
        pad.configure(bg="#222")

        text_area = tk.Text(pad, wrap="word", font=("Segoe UI", 12), bg="#fff", fg="#000")
        text_area.pack(expand=True, fill="both")

        def save_file():
            file_path = filedialog.asksaveasfilename(initialdir=save_folder,
                                                     defaultextension=".txt",
                                                     filetypes=[("Text Files", "*.txt")])
            if file_path:
                with open(file_path, "w") as file:
                    file.write(text_area.get("1.0", tk.END))
                messagebox.showinfo("Saved", f"File saved to:\n{file_path}")

        save_btn = tk.Button(pad, text="Save", command=save_file, bg="#444", fg="white", font=("Segoe UI", 10))
        save_btn.pack(side="bottom", fill="x")

    # === Calculator App ===
    def open_calculator():
        calc = tk.Toplevel(root)
        calc.title("Calculator")
        calc.geometry("250x300")
        calc.configure(bg="#222")

        expr = ""

        def press(num):
            nonlocal expr
            expr += str(num)
            equation.set(expr)

        def equalpress():
            nonlocal expr
            try:
                total = str(eval(expr))
                equation.set(total)
                expr = total
            except:
                equation.set("Error")
                expr = ""

        def clear():
            nonlocal expr
            expr = ""
            equation.set("")

        equation = tk.StringVar()
        entry = tk.Entry(calc, textvariable=equation, font=("Segoe UI", 14), bd=5, relief="ridge")
        entry.grid(row=0, column=0, columnspan=4, ipadx=5, ipady=5)

        buttons = [
            ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
            ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
            ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
            ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3),
        ]

        for (text, row, col) in buttons:
            action = lambda x=text: press(x) if x != '=' else equalpress()
            tk.Button(calc, text=text, command=action, width=5, height=2, font=("Segoe UI", 12)).grid(row=row, column=col)

        tk.Button(calc, text='C', command=clear, width=22, height=2, font=("Segoe UI", 12)).grid(row=5, column=0, columnspan=4)

    # === File Explorer App ===
    def open_file_explorer():
        explorer = tk.Toplevel(root)
        explorer.title("File Explorer")
        explorer.geometry("300x300")
        explorer.configure(bg="#222")

        tk.Label(explorer, text="Saved Files", bg="#222", fg="white", font=("Segoe UI", 12)).pack(pady=5)

        file_list = tk.Listbox(explorer, bg="#fff", fg="#000", font=("Segoe UI", 10))
        file_list.pack(fill="both", expand=True)

        for file in os.listdir(save_folder):
            if file.endswith(".txt"):
                file_list.insert(tk.END, file)

        def open_selected_file():
            selected = file_list.get(tk.ACTIVE)
            if selected:
                with open(os.path.join(save_folder, selected), "r") as f:
                    content = f.read()
                viewer = tk.Toplevel(explorer)
                viewer.title(selected)
                viewer.geometry("300x200")
                text = tk.Text(viewer, wrap="word", font=("Segoe UI", 10), bg="#fff", fg="#000")
                text.insert("1.0", content)
                text.pack(expand=True, fill="both")

        open_btn = tk.Button(explorer, text="Open", command=open_selected_file, bg="#444", fg="white")
        open_btn.pack(fill="x")

    # === Start Menu ===
    start_menu = tk.Frame(root, bg="#222", width=150, height=240)
    tk.Label(start_menu, text="Notepad", bg="#222", fg="white", cursor="hand2").pack(pady=5)
    start_menu.winfo_children()[-1].bind("<Button-1>", lambda e: open_notepad())

    tk.Label(start_menu, text="File Explorer", bg="#222", fg="white", cursor="hand2").pack(pady=5)
    start_menu.winfo_children()[-1].bind("<Button-1>", lambda e: open_file_explorer())

    tk.Label(start_menu, text="Calculator", bg="#222", fg="white", cursor="hand2").pack(pady=5)
    start_menu.winfo_children()[-1].bind("<Button-1>", lambda e: open_calculator())

    root.mainloop()

boot.after(1000, boot_sequence)
boot.mainloop()
