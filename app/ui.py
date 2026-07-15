import tkinter as tk
from tkinter import ttk, messagebox

def start_search():
    try:
        budget = int(budget_var.get())

        conditions = {
            "budget": budget,
            "cpu": cpu_var.get(),
            "gpu": gpu_var.get(),
            "memory": memory_var.get(),
            "storage": storage_var.get(),
            "storage_type": storage_type_var.get()
        }

        print("探索条件")
        for key, value in conditions.items():
            print(f"{key}: {value}")

        messagebox.showinfo(
            "探索開始",
            "探索を開始します。\nコンソールに条件を出力しました。"
        )

    except ValueError:
        messagebox.showerror(
            "入力エラー",
            "予算は数値で入力してください。"
        )


root = tk.Tk()
root.title("PC構成提案システム")
root.geometry("500x400")

# ----------------
# 予算
# ----------------
tk.Label(root, text="予算 (円)").pack(pady=(10, 0))

budget_var = tk.StringVar()
tk.Entry(root, textvariable=budget_var).pack()

# ----------------
# CPU
# ----------------
tk.Label(root, text="CPUランク").pack(pady=(10, 0))

cpu_var = tk.StringVar(value="ミドル")
cpu_box = ttk.Combobox(
    root,
    textvariable=cpu_var,
    state="readonly",
    values=["エントリー", "ミドル", "ハイエンド"]
)
cpu_box.pack()

# ----------------
# GPU
# ----------------
tk.Label(root, text="GPUランク").pack(pady=(10, 0))

gpu_var = tk.StringVar(value="ミドル")
gpu_box = ttk.Combobox(
    root,
    textvariable=gpu_var,
    state="readonly",
    values=["不要", "エントリー", "ミドル", "ハイエンド"]
)
gpu_box.pack()

# ----------------
# メモリ
# ----------------
tk.Label(root, text="メモリ容量").pack(pady=(10, 0))

memory_var = tk.StringVar(value="16GB")
memory_box = ttk.Combobox(
    root,
    textvariable=memory_var,
    state="readonly",
    values=["8GB", "16GB", "32GB", "64GB"]
)
memory_box.pack()

# ----------------
# ストレージ容量
# ----------------
tk.Label(root, text="ストレージ容量").pack(pady=(10, 0))

storage_var = tk.StringVar(value="1TB")
storage_box = ttk.Combobox(
    root,
    textvariable=storage_var,
    state="readonly",
    values=["256GB", "512GB", "1TB", "2TB", "4TB"]
)
storage_box.pack()

# ----------------
# ストレージ種別
# ----------------
tk.Label(root, text="ストレージ種別").pack(pady=(10, 0))

storage_type_var = tk.StringVar(value="SSD")
storage_type_box = ttk.Combobox(
    root,
    textvariable=storage_type_var,
    state="readonly",
    values=["SSD", "NVMe SSD", "HDD"]
)
storage_type_box.pack()

# ----------------
# 探索開始ボタン
# ----------------
tk.Button(
    root,
    text="探索開始",
    command=start_search,
    width=20,
    height=2
).pack(pady=20)

root.mainloop()