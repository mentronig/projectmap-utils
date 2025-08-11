# ProjectMap Utils

Wiederverwendbares Python-Modul zur **Pflege von Projektmappen in Markdown**.  
Mit dem `ProjectMapUpdater` aktualisierst du programmatisch eine Datei wie `docs/project_<Projektname>.md`, legst Abschnitte an, ersetzt Inhalte oder hängst sie an – **atomar**, **testbar** und **projektunabhängig**.

---

## ✨ Features

- **Generisch & portabel** – funktioniert in jedem Python-Projekt  
- **Markdown-Abschnitte aktualisieren** – `replace` oder `append`  
- **Abschnitte automatisch anlegen** (falls noch nicht vorhanden)  
- **Atomisches Schreiben** – verhindert Teilschreibungen  
- **UTF-8 & LF-normalisiert** – konsistente Zeilenenden  
- **Präzise Abschnittserkennung** per Regex (konfigurierbar)  
- **Saubere Fehlerklassen & Rückgabestruktur**  
- **Unit-Tests** inklusive Beispielen

---

## 🧱 Repository-Struktur

projectmap-utils/
│
├─ projectmap_utils/
│ ├─ init.py
│ ├─ updater.py # ProjectMapUpdater (Kern)
│ └─ exceptions.py # Eigene Fehlerklassen
│
├─ tests/
│ ├─ init.py
│ └─ test_updater.py # Beispiel-Tests
│
├─ pyproject.toml # Build-Definition (setuptools)
├─ README.md # Diese Datei
└─ LICENSE # z. B. MIT

---

## 📦 Anforderungen

- **Python**: 3.8+  
- **Build**: `setuptools`, optional `build` und `twine` für Distribution  
- **OS**: Windows / macOS / Linux

---

## 🏗️ Installation & Build

### Lokale Installation (Entwicklung)
```bash
# im Projektverzeichnis
pip install -e .

# ggf. einmalig:
pip install build

# dann:
python -m build

# Ausgabe unter: dist/
Lokales Wheel installieren
pip install dist/projectmap_utils-0.1.0-py3-none-any.whl
(Optional) Upload zu einem Index (z. B. PyPI oder privater Index)
pip install twine
twine upload dist/*
#Für Unternehmens-Setups eignen sich Private Indizes (z. B. GitHub Packages, Nexus, Azure Artifacts).

---

## 🚀 Quickstart

from projectmap_utils.updater import ProjectMapUpdater

# Projektwurzel + Name festlegen
updater = ProjectMapUpdater(project_root=".", project_name="ChatHub")

# Datei docs/project_ChatHub.md bei Bedarf anlegen
updater.ensure_project_map_exists()

# Abschnitt "Architekturplan" ersetzen (oder anlegen)
updater.update_section("Architekturplan", """
### UI-Schicht
- Streamlit-Frontend, Tabs für Lesen/Roh/Download

### Logik
- Git-Scanner, Prompt-Builder, OpenAI-Connector
""")

---

## 🧰 Verwendung (Details & Patterns)

# 1) Projektmappe anlegen (falls nicht vorhanden)
created = updater.ensure_project_map_exists()

# True => Datei wurde neu angelegt | False => existierte bereits
# 2) Abschnitt ersetzen (Default)
updater.update_section("Architekturplan", """
- Saubere Schichten (UI/Logic/Infra)
- ProjectMapUpdater integriert
""")

# 3) Abschnitt anhängen
updater.append_to_section("Architekturplan", """
### Persistenz
- TinyDB, optional MongoDB bei Bedarf
""")
# 4) Weitere Projekte
# Nur Root & Name ändern:

other = ProjectMapUpdater(project_root="/repos/MeinTool", project_name="MeinTool")
other.ensure_project_map_exists()
other.update_section("Releaseplan", "- v1.0: MVP\n- v1.1: CLI")

🧪 Tests

#Unit-Tests ausführen

pip install pytest
pytest -q

#Beispiel-Testinhalt
#Anlegen der Projektmappe

update_section: ersetzt vorhandene Section oder legt sie an

append_to_section: hängt Text korrekt an


🔎 API-Referenz (Kurz)
Klasse: ProjectMapUpdater(project_root: str, project_name: str)
ensure_project_map_exists() -> bool
Legt docs/project_<Name>.md mit Grundstruktur an.
Rückgabe: True, wenn neu angelegt; sonst False.

update_section(section_title: str, new_content: str) -> None
Ersetzt (oder legt an) den Abschnitt ## <section_title> mit new_content.

append_to_section(section_title: str, new_content: str) -> None
Hängt new_content an das Ende des Abschnitts an (legt ihn an, falls nicht vorhanden).

Fehlerklassen
ProjectMapError(Exception) – allgemeine Fehler bei Mappen-Operationen.

🧭 Best Practices
Atomic writes beim Speichern verwenden (in der „vollfetten“ Variante enthalten)

UTF-8 & LF erzwingen (platt­form­über­greifend konsistent)

Abschnittstitel konsistent halten (“Architekturplan” ≠ “architekturPlan”)

Idempotenz prüfen, wenn oft angehängt wird (Duplikat vermeiden)

CI einbinden (z. B. Testlauf für Updater-Funktionen)

🧩 Roadmap

 Optionale CLI (projectmap update --section ... --file ...)

 Auto-Projektname (z. B. aus pyproject.toml/Git)

 Konflikt-Strategien (z. B. Merge vs. Replace)

 Mehrere Heading-Level dynamisch analysieren

🤝 Contributing

Fork & Branch-Workflow

Bitte vor PR:

pytest grün

Format: black

Lint: flake8

Gerne Issues mit Use Case & Beispiel-Mappe eröffnen.

🗂️ Versionierung & Release
SemVer: MAJOR.MINOR.PATCH

pyproject.toml anpassen → python -m build → optional twine upload

🛡️ Lizenz
Standardmäßig MIT (anpassbar).
Bitte firmeninterne Vorgaben beachten.

❓ FAQ
Was passiert, wenn die Datei nicht existiert?
→ ensure_project_map_exists() legt Grundstruktur an.

Kann ich auch vor einer bestimmten Section einfügen?
→ In der erweiterten Variante ja (Parameter before_section_title).

Warum Markdown?
→ Einfach, diff-freundlich, überall lesbar, ideal für Repos.

🧯 Troubleshooting
Deutsches Windows & Encodings: Stelle sicher, dass dein Editor/Repo UTF-8 nutzt.

Merkwürdige Abstände: Achte auf eine Leerzeile zwischen Headings und Body.

Regex kollidiert (erweiterte Variante): Prüfe exakte Heading-Level/Titel.