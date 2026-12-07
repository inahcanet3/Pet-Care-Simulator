import tkinter as tk
from frontend.gui import PetCareGUI


def main():
    root = tk.Tk()
    PetCareGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
