#!/usr/bin/env python3
"""
Base64 -> lien (login)

Décode une chaîne Base64 et en extrait les liens (http/https).
Les liens qui ressemblent à une page de connexion (login, signin, auth, token...)
sont signalés. Gère aussi :
  - le Base64 URL-safe (- et _) et le padding "=" manquant
  - un lien qui contient lui-même du Base64 dans un paramètre (?token=..., ?redirect=...)
  - un JSON décodé qui contient une URL

Usage :
    python base64_to_link.py                      # interface graphique
    python base64_to_link.py "aHR0cHM6Ly9..."      # ligne de commande
    echo "aHR0cHM6Ly9..." | python base64_to_link.py
"""

import base64
import binascii
import re
import sys
import webbrowser
from urllib.parse import parse_qsl, urlparse

URL_RE = re.compile(r"https?://[^\s\"'<>\\]+", re.IGNORECASE)
B64_RE = re.compile(r"^[A-Za-z0-9+/_-]+={0,2}$")
LOGIN_WORDS = ("login", "log-in", "signin", "sign-in", "auth", "sso",
               "oauth", "token", "session", "connect", "magic")


def decode_base64(data: str) -> str:
    """Décode du Base64 standard ou URL-safe, avec ou sans padding."""
    data = data.strip()
    if data.lower().startswith("data:") and "base64," in data:
        data = data.split("base64,", 1)[1]
    data = "".join(data.split())  # retire espaces et retours à la ligne
    data = data.replace("-", "+").replace("_", "/")
    data += "=" * (-len(data) % 4)
    try:
        raw = base64.b64decode(data, validate=True)
    except (binascii.Error, ValueError) as e:
        raise ValueError(f"Base64 invalide : {e}")
    return raw.decode("utf-8", errors="replace")


def is_login_link(url: str) -> bool:
    return any(w in url.lower() for w in LOGIN_WORDS)


def find_links(text: str) -> list[str]:
    """Trouve les liens dans le texte, y compris ceux cachés en Base64 dans les paramètres."""
    found: list[str] = []

    def add(u: str):
        u = u.rstrip(".,;)")
        if u not in found:
            found.append(u)

    for url in URL_RE.findall(text):
        add(url)
        # Cherche du Base64 dans les paramètres de la requête
        for _, value in parse_qsl(urlparse(url).query):
            if len(value) >= 12 and B64_RE.match(value):
                try:
                    inner = decode_base64(value)
                except ValueError:
                    continue
                for u in URL_RE.findall(inner):
                    add(u)
    return found


def convert(data: str) -> tuple[str, list[str]]:
    """Renvoie (texte décodé, liste de liens)."""
    decoded = decode_base64(data)
    return decoded, find_links(decoded)


# --------------------------------------------------------------------------- #
def run_gui():
    import tkinter as tk
    from tkinter import messagebox, ttk

    root = tk.Tk()
    root.title("Base64 vers lien")
    root.geometry("900x560")
    status = tk.StringVar(value="Colle du Base64 puis clique sur « Décoder »")

    ttk.Label(root, text="Entrée Base64", padding=(8, 6)).pack(anchor="w")
    inp = tk.Text(root, height=6, wrap="word", font=("Consolas", 11))
    inp.pack(fill="x", padx=8)

    bar = ttk.Frame(root, padding=8)
    bar.pack(fill="x")

    ttk.Label(root, text="Liens trouvés (double-clic pour ouvrir)", padding=(8, 0)).pack(anchor="w")
    links = tk.Listbox(root, height=6, font=("Consolas", 11), activestyle="none")
    links.pack(fill="x", padx=8, pady=4)

    ttk.Label(root, text="Texte décodé", padding=(8, 0)).pack(anchor="w")
    out = tk.Text(root, wrap="word", font=("Consolas", 11))
    out.pack(fill="both", expand=True, padx=8, pady=4)

    ttk.Label(root, textvariable=status, padding=8).pack(fill="x")

    current: list[str] = []

    def decode(*_):
        links.delete(0, "end")
        out.delete("1.0", "end")
        current.clear()
        try:
            decoded, found = convert(inp.get("1.0", "end-1c"))
        except ValueError as e:
            status.set(str(e))
            return
        out.insert("1.0", decoded)
        for u in found:
            current.append(u)
            links.insert("end", ("[LOGIN] " if is_login_link(u) else "        ") + u)
        status.set(f"{len(found)} lien(s) trouvé(s)" if found else "Aucun lien dans le texte décodé")

    def selected_link():
        sel = links.curselection()
        if sel:
            return current[sel[0]]
        return current[0] if current else None

    def copy_link():
        u = selected_link()
        if u:
            root.clipboard_clear()
            root.clipboard_append(u)
            status.set("Lien copié")

    def open_link(*_):
        u = selected_link()
        if not u:
            return
        if messagebox.askyesno("Ouvrir le lien", f"Ouvrir ce lien dans le navigateur ?\n\n{u}"):
            webbrowser.open(u)

    def clear():
        inp.delete("1.0", "end")
        links.delete(0, "end")
        out.delete("1.0", "end")
        current.clear()
        status.set("Prêt")

    ttk.Button(bar, text="Décoder", command=decode).pack(side="left", padx=2)
    ttk.Button(bar, text="Copier le lien", command=copy_link).pack(side="left", padx=2)
    ttk.Button(bar, text="Ouvrir", command=open_link).pack(side="left", padx=2)
    ttk.Button(bar, text="Effacer", command=clear).pack(side="left", padx=2)

    links.bind("<Double-Button-1>", open_link)
    root.mainloop()


def main():
    if len(sys.argv) > 1:
        data = " ".join(sys.argv[1:])
    elif not sys.stdin.isatty():
        data = sys.stdin.read()
    else:
        run_gui()
        return
    decoded, found = convert(data)
    if not found:
        print("Aucun lien trouvé. Texte décodé :")
        print(decoded)
        return
    for u in found:
        print(("[LOGIN] " if is_login_link(u) else "        ") + u)


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        sys.exit(str(e))