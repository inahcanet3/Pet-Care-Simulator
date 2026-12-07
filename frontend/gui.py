import tkinter as tk
from tkinter import messagebox, ttk

from backend.pet import Pet
from backend.game_logic import GameLogic
from database.database import create_database


class PetCareGUI:

    def __init__(self, root):
        self.root = root
        self.root.title("Pet Care Simulator")
        self.root.geometry("650x760")
        self.root.configure(bg="#F5F0E8")

        self.pet = None
        self.game = None
        self.stat_labels = {}
        self.stat_bars = {}

        # Progress bar colors (green = good, yellow = ok, red = bad)
        style = ttk.Style()
        style.theme_use("clam")
        for name, color in [
            ("Green", "#4CAF50"),
            ("Yellow", "#FFB300"),
            ("Red", "#E53935"),
        ]:
            style.configure(
                f"{name}.Horizontal.TProgressbar",
                troughcolor="#E0E0E0",
                background=color,
                thickness=18
            )

        create_database()
        self.show_adoption_screen()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_adoption_screen(self):
        self.clear_window()

        tk.Label(
            self.root,
            text="PET CARE SIMULATOR",
            font=("Arial", 25, "bold"),
            bg="#F5F0E8",
            fg="#594A3C"
        ).pack(pady=30)

        tk.Label(
            self.root,
            text="Choose your new pet!",
            font=("Arial", 16),
            bg="#F5F0E8"
        ).pack(pady=10)

        self.animal_choice = tk.StringVar(value="Dog")

        for animal in Pet.ANIMALS:
            tk.Radiobutton(
                self.root,
                text=animal,
                variable=self.animal_choice,
                value=animal,
                font=("Arial", 13),
                bg="#F5F0E8",
                activebackground="#F5F0E8"
            ).pack(anchor="center")

        tk.Label(
            self.root,
            text="What would you like to name your pet?",
            font=("Arial", 13),
            bg="#F5F0E8"
        ).pack(pady=15)

        self.name_entry = tk.Entry(
            self.root,
            font=("Arial", 14),
            justify="center"
        )
        self.name_entry.pack(pady=5)

        tk.Button(
            self.root,
            text="ADOPT PET",
            font=("Arial", 14, "bold"),
            bg="#91B89B",
            command=self.adopt_pet
        ).pack(pady=25)

    def adopt_pet(self):
        name = self.name_entry.get().strip()
        animal = self.animal_choice.get()

        if not name:
            messagebox.showerror(
                "Error",
                "Please enter a pet name."
            )
            return

        try:
            self.pet = Pet.adopt_pet(name, animal)
            self.game = GameLogic(self.pet)
            self.show_game_screen()

        except Exception as error:
            messagebox.showerror("Error", str(error))

    def show_game_screen(self):
        self.clear_window()

        tk.Label(
            self.root,
            text=f"{self.pet.pet_name}'s Pet Care Center",
            font=("Arial", 22, "bold"),
            bg="#F5F0E8",
            fg="#594A3C"
        ).pack(pady=20)

        tk.Label(
            self.root,
            text=f"Animal: {self.pet.animal_type}",
            font=("Arial", 14),
            bg="#F5F0E8"
        ).pack(pady=5)

        self.stats_frame = tk.Frame(
            self.root,
            bg="#FFFFFF",
            padx=25,
            pady=15
        )
        self.stats_frame.pack(pady=20)

        tk.Label(
            self.stats_frame,
            text="PET STATISTICS",
            font=("Arial", 16, "bold"),
            bg="#FFFFFF",
            fg="#594A3C"
        ).pack(pady=10)

        self.stat_labels = {}
        self.stat_bars = {}

        for stat in ["happiness", "wellness", "energy", "hunger"]:
            row = tk.Frame(self.stats_frame, bg="#FFFFFF")
            row.pack(fill="x", pady=6)

            label = tk.Label(
                row,
                text="Loading...",
                font=("Arial", 13),
                bg="#FFFFFF",
                fg="#333333",
                width=18,
                anchor="w"
            )
            label.pack(side="left")

            bar = ttk.Progressbar(
                row,
                length=200,
                maximum=100,
                style="Green.Horizontal.TProgressbar"
            )
            bar.pack(side="left", padx=10)

            self.stat_labels[stat] = label
            self.stat_bars[stat] = bar

        self.update_statistics()

        tk.Label(
            self.root,
            text="What would you like to do?",
            font=("Arial", 16, "bold"),
            bg="#F5F0E8"
        ).pack(pady=10)

        actions = ["Feed", "Play", "Clean", "Sleep", "Pet"]

        for action_name in actions:
            tk.Button(
                self.root,
                text=action_name,
                font=("Arial", 12, "bold"),
                width=18,
                bg="#D6B99D",
                activebackground="#C5A789",
                command=lambda action=action_name: self.perform_action(action)
            ).pack(pady=4)

        tk.Button(
            self.root,
            text="View Action History",
            font=("Arial", 11, "bold"),
            bg="#91B89B",
            command=self.show_action_history
        ).pack(pady=5)

        tk.Button(
            self.root,
            text="Quit Game",
            font=("Arial", 11),
            bg="#C98D85",
            command=self.root.destroy
        ).pack(pady=15)

    def perform_action(self, action_name):
        try:
            self.game.do_action(action_name)
            self.update_statistics()

            messagebox.showinfo(
                "Pet Care",
                f"You chose to {action_name} {self.pet.pet_name}!"
            )

        except Exception as error:
            messagebox.showerror("Error", str(error))

    def show_action_history(self):
        history = self.game.get_action_history()
        window = tk.Toplevel(self.root)
        window.title(f"{self.pet.pet_name}'s Action History")
        window.geometry("620x360")
        window.configure(bg="#F5F0E8")

        tk.Label(
            window, text="RECENT CARE ACTIONS", font=("Arial", 16, "bold"),
            bg="#F5F0E8", fg="#594A3C"
        ).pack(pady=12)
        columns = ("action", "timestamp", "changes")
        table = ttk.Treeview(window, columns=columns, show="headings", height=12)
        table.heading("action", text="Action")
        table.heading("timestamp", text="Date / Time")
        table.heading("changes", text="Stat Changes")
        table.column("action", width=90, anchor="center")
        table.column("timestamp", width=150, anchor="center")
        table.column("changes", width=340, anchor="w")
        table.pack(fill="both", expand=True, padx=12, pady=8)

        if not history:
            table.insert("", "end", values=("No actions yet", "", ""))
        else:
            for action, timestamp, happiness, wellness, energy, hunger in history:
                changes = f"Happiness {happiness:+}; Wellness {wellness:+}; Energy {energy:+}; Hunger {hunger:+}"
                table.insert("", "end", values=(action, timestamp, changes))

    def update_statistics(self):
        try:
            stats = self.game.get_pet_stats()

            if stats is None:
                messagebox.showerror(
                    "Error",
                    "Could not load pet statistics."
                )
                return

            for stat in ["happiness", "wellness", "energy", "hunger"]:
                value = max(0, min(100, stats.get(stat) or 0))

                self.stat_labels[stat].config(
                    text=f"{stat.capitalize()}: {value}/100"
                )

                # Hunger is backwards: low is good, high is bad
                good = 100 - value if stat == "hunger" else value
                if good > 60:
                    color = "Green"
                elif good > 30:
                    color = "Yellow"
                else:
                    color = "Red"

                self.stat_bars[stat]["value"] = value
                self.stat_bars[stat].configure(
                    style=f"{color}.Horizontal.TProgressbar"
                )

        except Exception as error:
            messagebox.showerror(
                "Statistics Error",
                str(error)
            )


def run_app():
    root = tk.Tk()
    PetCareGUI(root)
    root.mainloop()


if __name__ == "__main__":
    run_app()