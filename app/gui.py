import tkinter as tk
from tkinter import messagebox
from search_engine import search

class App(tk.Tk):

    def __init__(self, parts):
        super().__init__()

        self.parts = parts

        self.title("PC構成提案システム")

        tk.Label(self, text="予算").pack()

        self.budget_entry = tk.Entry(self)
        self.budget_entry.pack()

        tk.Button(
            self,
            text="探索開始",
            command=self.start_search
        ).pack()

    def start_search(self):

        budget = int(
            self.budget_entry.get()
        )

        build = search(
            self.parts,
            budget
        )

        if build is None:
            messagebox.showerror(
                "エラー",
                "条件に合う構成がありません"
            )
            return

        self.show_result(build)

    def show_result(self, build):

        window = tk.Toplevel(self)
        window.title("探索結果")

        text = tk.Text(window)
        text.pack()

        total = 0

        for category, part in build.items():
            total += part.price

            text.insert(
                tk.END,
                f"{category}: "
                f"{part.name} "
                f"({part.price:,}円)\n"
            )

        text.insert(
            tk.END,
            f"\n合計: {total:,}円"
        )
