from pathlib import Path

from utils.generate_map import generate_map, write_map


def test_generate_map_includes_files(tmp_path: Path):
    (tmp_path / "hello.py").write_text("print(1)\n", encoding="utf-8")
    nested = tmp_path / "pkg"
    nested.mkdir()
    (nested / "mod.py").write_text("x = 1\n", encoding="utf-8")
    text = generate_map(str(tmp_path))
    assert "hello.py" in text
    assert "mod.py" in text
    assert "📁" in text


def test_generate_map_excludes_cache_dirs_and_write_map(tmp_path: Path):
    cache = tmp_path / "__pycache__"
    cache.mkdir()
    (cache / "skip.pyc").write_text("x", encoding="utf-8")
    (tmp_path / "keep.txt").write_text("ok\n", encoding="utf-8")
    out = tmp_path / "out" / "map.md"
    path = write_map(str(tmp_path), str(out))
    content = Path(path).read_text(encoding="utf-8")
    assert "keep.txt" in content
    assert "skip.pyc" not in content
