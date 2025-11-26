import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import pandas as pd
import random
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import IsolationForest
import pygame
import threading

pygame.mixer.init()
try:
    CLICK_SOUND = pygame.mixer.Sound("click.wav")
except:
    CLICK_SOUND = None

def train_model():
    data = pd.DataFrame({
        "claim_amount": np.random.randint(300, 20000, 500),
        "patient_age": np.random.randint(18, 90, 500),
        "visit_count": np.random.randint(1, 12, 500),
        "treatment_cost": np.random.randint(200, 15000, 500),
        "hospital_days": np.random.randint(1, 15, 500)
    })

    fraud_indices = np.random.choice(data.index, size=int(0.1 * len(data)), replace=False)
    data["fraud_flag"] = 1
    data.loc[fraud_indices, "fraud_flag"] = -1

    X = data.drop("fraud_flag", axis=1)
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = IsolationForest(n_estimators=200, contamination=0.1, random_state=42)
    model.fit(X_scaled)

    return model, scaler


MODEL, SCALER = train_model()

def detect_fraud():
    if CLICK_SOUND:
        CLICK_SOUND.play()

    try:
        sample = {
            "claim_amount": int(entry_amount.get()),
            "patient_age": int(entry_age.get()),
            "visit_count": int(entry_visit.get()),
            "treatment_cost": int(entry_cost.get()),
            "hospital_days": int(entry_days.get())
        }
    except:
        messagebox.showerror("Error", "Enter valid numeric values!")
        return

    df = pd.DataFrame([sample])
    X_scaled = SCALER.transform(df)
    result = MODEL.predict(X_scaled)[0]

    output = "⚠️ FRAUD DETECTED" if result == -1 else "✔️ Normal Claim"
    label_result.config(text=output, fg="red" if result == -1 else "lime")

def matrix_rain():
    while True:
        x = random.randint(0, 600)
        y = random.randint(0, 750)
        char = random.choice("01")
        color = random.choice(["#00ff00", "#009900", "#33ff33"])
        label = tk.Label(root, text=char, fg=color, bg="black", font=("Consolas", 8))
        label.place(x=x, y=y)
        root.update()
        root.after(80)
        label.destroy()

root = tk.Tk()
root.title("ATOMIC Cyber Healthcare Fraud Detection")
root.geometry("600x750")
root.configure(bg="black")

threading.Thread(target=matrix_rain, daemon=True).start()

style = ttk.Style()

style.configure("Cyber.TLabel",
                background="black",
                foreground="#00ff00",
                font=("Consolas", 14))

style.configure("CyberEntry.TEntry",fieldbackground="black",foreground="black",insertcolor="lime",font=("Consolas", 13))

style.map("CyberEntry.TEntry",
          fieldbackground=[("active", "black"), ("!disabled", "black")])
panel = tk.Frame(root, bg="black", bd=2, relief="raised",
                 highlightbackground="lime", highlightthickness=2)
panel.place(relx=0.5, rely=0.52, anchor="center", width=450, height=430)

title = tk.Label(root, text="REAL-TIME FRAUD DETECTION",
                 font=("Consolas", 20, "bold"),
                 fg="lime", bg="black")
title.pack(pady=20)
fields = ["Claim Amount", "Patient Age", "Visit Count", "Treatment Cost", "Hospital Days"]
entries_list = []

for field in fields:
    ttk.Label(panel, text=field, style="Cyber.TLabel").pack(pady=5)
    ent = ttk.Entry(panel, style="CyberEntry.TEntry")
    ent.pack(pady=5)
    entries_list.append(ent)

entry_amount, entry_age, entry_visit, entry_cost, entry_days = entries_list
def glow():
    colors = ["#ff0000", "#550000", "#ff3333", "#990000"]
    button_predict.config(bg=random.choice(colors))
    root.after(200, glow)

def on_enter(e):
    button_predict.config(bg="#ff4040")

def on_leave(e):
    button_predict.config(bg="#7f0000")

button_predict = tk.Button(root,
                           text="PREDICT FRAUD",
                           font=("Consolas", 16, "bold"),
                           fg="white",
                           bg="#7f0000",
                           command=detect_fraud,
                           activebackground="red",
                           relief="raised",
                           bd=5)

button_predict.pack(pady=20)
button_predict.bind("<Enter>", on_enter)
button_predict.bind("<Leave>", on_leave)
glow()
label_result = tk.Label(root,
                        text="",
                        font=("Consolas", 22, "bold"),
                        bg="black",
                        fg="lime")
label_result.pack(pady=20)
root.mainloop()