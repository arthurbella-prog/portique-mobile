"""Prépare le dossier www/ de Portique Mobile à partir des sources du logiciel de bureau.

    python preparer.py [dossier_pyodide]

- empaquette le moteur Python (portique/, lib/reportlab, tkinter factice, portique_api.py) dans
  www/py/portique.zip, chargé par Pyodide au démarrage de l'application ;
- copie Pyodide (Python compilé en WebAssembly) dans www/pyodide/ s'il n'y est pas déjà
  (dossier « package » du paquet npm pyodide : npm pack pyodide puis tar xzf) ;
- copie le logo de l'ENSPY et la photo du Département de Génie Civil dans www/img/.
"""
import os
import shutil
import sys
import zipfile

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
WWW = os.path.join(ICI, "www")
POLICES = ("DejaVuSans", "DejaVuSansMono", "DejaVuSansCondensed", "DejaVuSerif", "termes", "FreeSerif", "LICENCE")
RESSOURCES = ("logo_enspy.png", "filigrane_clair.png", "icone.png")
PYODIDE = ("pyodide.js", "pyodide.mjs", "pyodide.asm.mjs", "pyodide.asm.js", "pyodide.asm.wasm", "python_stdlib.zip",
           "pyodide-lock.json")


def _ajouter(z, src, arc):
    for d, sous, fichiers in os.walk(src):
        sous[:] = [s for s in sous if s != "__pycache__"]
        for f in fichiers:
            if f.endswith((".pyc", ".pyo")):
                continue
            ch = os.path.join(d, f)
            rel = os.path.relpath(ch, src)
            if rel.startswith("ressources" + os.sep):
                nom = os.path.basename(rel)
                if os.sep + "polices" + os.sep in os.sep + rel:
                    if not nom.startswith(POLICES):
                        continue
                elif nom not in RESSOURCES:
                    continue
            z.write(ch, os.path.join(arc, rel).replace(os.sep, "/"))


def main():
    os.makedirs(os.path.join(WWW, "py"), exist_ok=True)
    cible = os.path.join(WWW, "py", "portique.zip")
    with zipfile.ZipFile(cible, "w", zipfile.ZIP_DEFLATED) as z:
        _ajouter(z, os.path.join(RACINE, "portique"), "portique")
        _ajouter(z, os.path.join(RACINE, "lib", "reportlab"), "reportlab")
        _ajouter(z, os.path.join(ICI, "py_src", "tkinter"), "tkinter")
        z.write(os.path.join(ICI, "py_src", "portique_api.py"), "portique_api.py")
    print("moteur :", cible, "%.1f Mo" % (os.path.getsize(cible) / 1e6))
    pyo = sys.argv[1] if len(sys.argv) > 1 else None
    dest = os.path.join(WWW, "pyodide")
    if pyo:
        os.makedirs(dest, exist_ok=True)
        for f in PYODIDE:
            if os.path.exists(os.path.join(pyo, f)):
                shutil.copy2(os.path.join(pyo, f), dest)
    print("pyodide :", "présent" if os.path.exists(os.path.join(dest, "pyodide.js")) else
          "ABSENT (npm pack pyodide, puis python preparer.py chemin/vers/package)")
    img = os.path.join(WWW, "img")
    os.makedirs(img, exist_ok=True)
    res = os.path.join(RACINE, "portique", "ressources")
    for f in ("logo_enspy.png", "batiment_bandeau.png", "icone.png"):
        shutil.copy2(os.path.join(res, f), img)


if __name__ == "__main__":
    main()
