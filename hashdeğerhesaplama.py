import hashlib
import os
import pandas as pd
from datetime import datetime
import tkinter as tk
from tkinter import filedialog, messagebox

def save_to_excel(data_type, value, algo, hash_result):
    file_name = "hash_raporu.xlsx"
    new_data = {
        "Tarih": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
        "Tür": [data_type],
        "Giriş/Yol": [value],
        "Algoritma": [algo.upper()],
        "Hash Değeri": [hash_result]
    }
    df_new = pd.DataFrame(new_data)
    try:
        if os.path.exists(file_name):
            df_old = pd.read_excel(file_name)
            df_final = pd.concat([df_old, df_new], ignore_index=True)
            df_final.to_excel(file_name, index=False)
        else:
            df_new.to_excel(file_name, index=False)
        return True
    except PermissionError:
        return False

def select_file():
    path = filedialog.askopenfilename()
    if path:
        entry_input.delete(0, tk.END)
        entry_input.insert(0, path)

def process_hash():
    user_input = entry_input.get()
    selected_algo = algo_var.get()
    
    if not user_input:
        messagebox.showwarning("Uyarı", "Lütfen metin girin veya dosya seçin!")
        return

    is_file = os.path.exists(user_input)
    hash_obj = hashlib.new(selected_algo.lower())
    
    if is_file:
        with open(user_input, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hash_obj.update(chunk)
    else:
        hash_obj.update(user_input.encode())
        
    result = hash_obj.hexdigest()
    
    entry_result.config(state="normal")
    entry_result.delete(0, tk.END)
    entry_result.insert(0, result)
    entry_result.config(state="readonly")
    
    mode = "Dosya" if is_file else "Metin"
    if not save_to_excel(mode, user_input, selected_algo, result):
        messagebox.showwarning("Hata", "Excel açık olduğu için kaydedilemedi!")

root = tk.Tk()
root.title("Hash Üretici")
root.geometry("450x280")

tk.Label(root, text="Metin girin veya Dosya Seçin:").pack(pady=5)
entry_input = tk.Entry(root, width=50)
entry_input.pack(pady=2)

tk.Button(root, text="Dosya Seç", command=select_file).pack(pady=2)

algo_var = tk.StringVar(value="SHA256")
tk.Radiobutton(root, text="MD5", variable=algo_var, value="MD5").pack()
tk.Radiobutton(root, text="SHA256", variable=algo_var, value="SHA256").pack()

tk.Button(root, text="HASH ÜRET VE KAYDET", command=process_hash, bg="green", fg="white").pack(pady=10)

tk.Label(root, text="Sonuç:").pack()
entry_result = tk.Entry(root, width=50, state="readonly")
entry_result.pack(pady=2)

root.mainloop()