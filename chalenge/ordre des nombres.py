#!/usr/bin/env python3
"""
Convertisseur JSON -> Base64 (inspiré de codebeautify.org/json-to-base64-converter)

Fonctions :
  - saisir / coller du JSON
  - charger un fichier JSON ou une URL
  - exemple prédéfini
  - mise à jour automatique (Auto Update)
  - copier, enregistrer le résultat, effacer

Aucune bibliothèque externe : uniquement la bibliothèque standard Python.
Utilisation en ligne de commande aussi :
    python json_to_base64.py fichier.json
    echo '{"a": 1}' | python json_to_base64.py
"""

import base64
import json
import sys
import urllib.request

SAMPLE = """{
"InsuranceCompanies": {
    "source": "investopedia.com"
    }
}"""


def json_to_base64(text: str) -> str:
    """Valide le JSON puis renvoie sa représentation Base64 (le texte est encodé tel quel)."""
    json.loads(text)  # lève ValueError si le JSON est invalide
    return base64.b64encode(text.encode("utf-8")).decode("ascii")


def fetch_url(url: str) -> str:
    with urllib.request.urlopen(url, timeout=15) as resp:
        return resp.read().decode("utf-8")


# --------------------------------------------------------------------------- #
# Interface graphique
# --------------------------------------------------------------------------- #
def run_gui():
    import tkinter as tk
    from tkinter import filedialog, messagebox, simpledialog, ttk

    root = tk.Tk()
    root.title("JSON vers Base64")
    root.geometry("1000x560")

    auto_var = tk.BooleanVar(value=True)
    status_var = tk.StringVar(value="Prêt")

    # --- barre d'outils ---------------------------------------------------- #
    bar = ttk.Frame(root, padding=6)
    bar.pack(fill="x")

    # --- zones de texte ---------------------------------------------------- #
    panes = ttk.Frame(root, padding=(6, 0))
    panes.pack(fill="both", expand=True)
    panes.columnconfigure((0, 1), weight=1, uniform="a")
    panes.rowconfigure(1, weight=1)

    ttk.Label(panes, text="Entrée JSON").grid(row=0, column=0, sticky="w")
    ttk.Label(panes, text="Sortie Base64").grid(row=0, column=1, sticky="w")

    def make_text(col, readonly=False):
        frame = ttk.Frame(panes)
        frame.grid(row=1, column=col, sticky="nsew", padx=3, pady=3)
        txt = tk.Text(frame, wrap="word", font=("Consolas", 11), undo=True)
        sb = ttk.Scrollbar(frame, command=txt.yview)
        txt.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        txt.pack(side="left", fill="both", expand=True)
        return txt

    inp = make_text(0)
    out = make_text(1)

    # --- actions ----------------------------------------------------------- #
    def set_output(value: str):
        out.configure(state="normal")
        out.delete("1.0", "end")
        out.insert("1.0", value)

    def convert(*_):
        text = inp.get("1.0", "end-1c")
        if not text.strip():
            set_output("")
            status_var.set("Prêt")
            return
        try:
            set_output(json_to_base64(text))
            status_var.set(f"OK : {len(text)} caractères -> Base64")
        except ValueError as e:
            set_output("")
            status_var.set(f"JSON invalide : {e}")

    def on_key(_event=None):
        if auto_var.get():
            convert()

    def load_sample():
        inp.delete("1.0", "end")
        inp.insert("1.0", SAMPLE)
        convert()

    def open_file():
        path = filedialog.askopenfilename(
            filetypes=[("JSON", "*.json"), ("Tous les fichiers", "*.*")]
        )
        if path:
            with open(path, encoding="utf-8") as f:
                inp.delete("1.0", "end")
                inp.insert("1.0", f.read())
            convert()

    def open_url():
        url = simpledialog.askstring("URL", "Entrez l'URL du JSON :")
        if not url:
            return
        try:
            data = fetch_url(url)
        except Exception as e:
            messagebox.showerror("Erreur", f"Impossible de charger l'URL :\n{e}")
            return
        inp.delete("1.0", "end")
        inp.insert("1.0", data)
        convert()

    def clear_all():
        inp.delete("1.0", "end")
        set_output("")
        status_var.set("Prêt")

    def copy_output():
        root.clipboard_clear()
        root.clipboard_append(out.get("1.0", "end-1c"))
        status_var.set("Copié dans le presse-papiers")

    def save_output():
        data = out.get("1.0", "end-1c")
        if not data:
            return
        path = filedialog.asksaveasfilename(
            defaultextension=".txt", initialfile="json_base64.txt",
            filetypes=[("Texte", "*.txt"), ("Tous les fichiers", "*.*")],
        )
        if path:
            with open(path, "w", encoding="utf-8") as f:
                f.write(data)
            status_var.set(f"Enregistré : {path}")

    for label, cmd in [
        ("Fichier", open_file), ("URL", open_url), ("Exemple", load_sample),
        ("Effacer", clear_all),
    ]:
        ttk.Button(bar, text=label, command=cmd).pack(side="left", padx=2)

    ttk.Checkbutton(bar, text="Mise à jour auto", variable=auto_var,
                    command=on_key).pack(side="left", padx=10)
    ttk.Button(bar, text="JSON vers Base64", command=convert).pack(side="left", padx=2)
    ttk.Button(bar, text="Copier", command=copy_output).pack(side="left", padx=2)
    ttk.Button(bar, text="Télécharger", command=save_output).pack(side="left", padx=2)

    ttk.Label(root, textvariable=status_var, anchor="w", padding=6).pack(fill="x")

    inp.bind("<KeyRelease>", on_key)
    root.mainloop()


# --------------------------------------------------------------------------- #
# Point d'entrée
# --------------------------------------------------------------------------- #
def main():
    # Mode ligne de commande : fichier en argument ou données via stdin
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json_to_base64(f.read()))
    elif not sys.stdin.isatty():
        print(json_to_base64(sys.stdin.read()))
    else:
        run_gui()


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        sys.exit(f"JSON invalide : {e}")