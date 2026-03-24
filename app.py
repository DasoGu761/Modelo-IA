import tkinter as tk


def main():
    root = tk.Tk()
    root.withdraw()
    root.update_idletasks()
    root.deiconify()
    from ui.main_window import MainWindow
    MainWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
