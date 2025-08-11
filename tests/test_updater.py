import tempfile
from pathlib import Path
from projectmap_utils.updater import ProjectMapUpdater
from projectmap_utils.exceptions import ProjectMapError


def test_create_and_update_map():
    with tempfile.TemporaryDirectory() as tmpdir:
        updater = ProjectMapUpdater(tmpdir, "TestProjekt")
        
        created = updater.ensure_project_map_exists()
        assert created is True
        assert (Path(tmpdir) / "docs" / "project_TestProjekt.md").exists()

        updater.update_section("Architekturplan", "Erster Eintrag")
        with open(Path(tmpdir) / "docs" / "project_TestProjekt.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "Erster Eintrag" in content

        updater.append_to_section("Architekturplan", "Zweiter Eintrag")
        with open(Path(tmpdir) / "docs" / "project_TestProjekt.md", "r", encoding="utf-8") as f:
            content = f.read()
        assert "Zweiter Eintrag" in content