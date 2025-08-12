"""
ProjectMapUpdater - Wiederverwendbares Modul für die Pflege von Projektmappen (Markdown).

Funktionen:
- Öffnet eine bestehende Projektmappe (Markdown-Datei)
- Fügt neuen Inhalt in definierte Abschnitte ein (z. B. "Architekturplan")
- Legt den Abschnitt an, falls er noch nicht existiert
- Speichert Änderungen persistent

Geplanter Ablauf:
1. Projektpfad & Projektname ermitteln
2. Prüfen, ob Datei `docs/project_<projektname>.md` existiert
3. Falls nicht vorhanden: Datei und Basisstruktur anlegen
4. Bestehenden Inhalt laden
5. Gezielten Abschnitt suchen oder neu anlegen
6. Neuen Inhalt einfügen (anhängen oder ersetzen)
7. Änderungen speichern
8. Optional: Git-Commit vorbereiten (nicht enthalten, kann projektspezifisch ergänzt werden)

Dieses Modul ist projekttyp-unabhängig und kann in beliebigen Python-Projekten eingesetzt werden.
"""

import os
from pathlib import Path
from .exceptions import ProjectMapError


class ProjectMapUpdater:
    """Klasse zum Aktualisieren von Projektdokumentationsdateien (Markdown)."""

    def __init__(self, project_root: str, project_name: str):
        self.project_root = Path(project_root).resolve()
        self.project_name = project_name
        self.docs_dir = self.project_root / "docs"
        self.project_map_path = self.docs_dir / f"project_{self.project_name}.md"

    def ensure_project_map_exists(self):
        """Erstellt die Projektmappe, falls sie nicht existiert."""
        if not self.docs_dir.exists():
            self.docs_dir.mkdir(parents=True)

        if not self.project_map_path.exists():
            with open(self.project_map_path, "w", encoding="utf-8") as f:
                f.write(f"# Projekt: {self.project_name}\n\n")
                f.write("## Architekturplan\n\n")
            return True
        return False

    def update_section(self, section_title: str, new_content: str):
        """
        Fügt neuen Inhalt in den angegebenen Abschnitt ein.
        Erstellt den Abschnitt, falls er noch nicht existiert.
        """
        if not self.project_map_path.exists():
            raise ProjectMapError(f"Projektmappe {self.project_map_path} existiert nicht.")

        with open(self.project_map_path, "r", encoding="utf-8") as f:
            content = f.read()

        marker = f"## {section_title}"
        if marker not in content:
            content += f"\n{marker}\n\n{new_content.strip()}\n"
        else:
            parts = content.split(marker)
            before = parts[0]
            after = parts[1]
            after = "\n" + new_content.strip() + "\n" + "\n".join(after.splitlines()[1:])
            content = before + marker + after

        with open(self.project_map_path, "w", encoding="utf-8") as f:
            f.write(content)

    def append_to_section(self, section_title: str, new_content: str):
        """Hängt Inhalt an einen bestehenden Abschnitt an."""
        if not self.project_map_path.exists():
            raise ProjectMapError(f"Projektmappe {self.project_map_path} existiert nicht.")

        with open(self.project_map_path, "r", encoding="utf-8") as f:
            content = f.read()

        marker = f"## {section_title}"
        if marker not in content:
            content += f"\n{marker}\n\n{new_content.strip()}\n"
        else:
            before, after = content.split(marker, 1)
            content = before + marker + after.strip() + "\n" + new_content.strip() + "\n"

        with open(self.project_map_path, "w", encoding="utf-8") as f:
            f.write(content)
