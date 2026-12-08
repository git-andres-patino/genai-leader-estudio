# -*- coding: utf-8 -*-
import json
import os
import re
import struct
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def run_cmd(cmd, label):
    proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    if proc.returncode != 0:
        raise AssertionError(
            f"{label} failed (exit {proc.returncode}):\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
        )
    return proc.stdout.strip()


def check_png(rel_path, expected_w, expected_h):
    full = os.path.join(ROOT, rel_path)
    assert os.path.exists(full), f"Missing icon: {rel_path}"
    with open(full, "rb") as f:
        data = f.read(32)
    assert len(data) >= 24, f"Icon too small: {rel_path}"
    assert data[:8] == b"\x89PNG\r\n\x1a\n", f"Invalid PNG signature in {rel_path}"
    assert data[12:16] == b"IHDR", f"Missing IHDR chunk in {rel_path}"
    w, h = struct.unpack(">II", data[16:24])
    assert (w, h) == (expected_w, expected_h), (
        f"Expected {rel_path} dimensions {expected_w}x{expected_h}, got {w}x{h}"
    )


def check_manifest():
    path = os.path.join(ROOT, "manifest.webmanifest")
    assert os.path.exists(path), "Missing manifest.webmanifest"
    with open(path, encoding="utf-8") as f:
        manifest = json.load(f)
    assert manifest.get("short_name") == "GenAI Leader", "Invalid short_name in manifest"
    assert manifest.get("lang") == "es-419", "Invalid lang in manifest"
    assert manifest.get("start_url") == "./", f"start_url must be './', got {manifest.get('start_url')}"
    assert manifest.get("scope") == "./", f"scope must be './', got {manifest.get('scope')}"
    assert manifest.get("display") == "standalone", "display must be standalone"
    icons = manifest.get("icons", [])
    sizes = {ic.get("sizes"): ic.get("src") for ic in icons}
    assert "192x192" in sizes and "512x512" in sizes, "Manifest missing 192x192 or 512x512 icon"
    for sz, src in sizes.items():
        assert src.startswith("./"), f"Manifest icon src must be relative './...', got {src}"
        assert os.path.exists(os.path.join(ROOT, src)), f"Manifest icon missing on disk: {src}"


def check_index_html():
    path = os.path.join(ROOT, "index.html")
    assert os.path.exists(path), "Missing index.html"
    with open(path, encoding="utf-8") as f:
        html = f.read()
    required_snippets = [
        "viewport-fit=cover",
        'name="apple-mobile-web-app-capable"',
        'name="apple-mobile-web-app-status-bar-style"',
        'name="apple-mobile-web-app-title"',
        'rel="apple-touch-icon"',
        "./assets/icon-180.png",
        "./manifest.webmanifest",
        "./css/app.css",
        "./js/neuro-engine.js",
        "./js/sync-engine.js",
        "./js/ui-app.js",
    ]
    for snip in required_snippets:
        assert snip in html, f"index.html missing required snippet: {snip}"
    forbidden = ['href="/css/', 'href="/assets/', 'href="/manifest', 'src="/js/']
    for bad in forbidden:
        assert bad not in html, f"index.html contains root-absolute URL {bad}"


def check_css():
    path = os.path.join(ROOT, "css", "app.css")
    assert os.path.exists(path), "Missing css/app.css"
    with open(path, encoding="utf-8") as f:
        css = f.read()
    assert "env(safe-area-inset-bottom)" in css, "css/app.css missing env(safe-area-inset-bottom)"
    assert "env(safe-area-inset-top)" in css, "css/app.css missing env(safe-area-inset-top)"
    assert '[data-theme="dark"]' in css, "css/app.css missing dark theme selector"
    assert re.search(r"input\s*,\s*select\s*,\s*textarea[^}]*font-size\s*:\s*16px", css, re.S), (
        "css/app.css missing font-size: 16px rule on input, select, textarea"
    )
    assert ".svg-diagram-box svg" in css, "css/app.css missing responsive .svg-diagram-box svg rule"


def check_service_worker():
    path = os.path.join(ROOT, "sw.js")
    assert os.path.exists(path), "Missing sw.js"
    with open(path, encoding="utf-8") as f:
        sw = f.read()
    assert "api.github.com" in sw, "sw.js must bypass api.github.com for Gist sync"
    m = re.search(r"CORE_ASSETS\s*=\s*\[(.*?)\]", sw, re.S)
    assert m, "sw.js must define CORE_ASSETS array"
    entries = re.findall(r"['\"]([^'\"]+)['\"]", m.group(1))
    assert len(entries) >= 12, f"Expected at least 12 cached entries in sw.js, got {len(entries)}"
    for asset in entries:
        assert asset.startswith("./"), f"sw.js asset must be relative './', got {asset}"
        if asset == "./":
            assert os.path.exists(os.path.join(ROOT, "index.html")), "Missing index.html for './'"
        else:
            disk_path = os.path.join(ROOT, asset[2:])
            assert os.path.exists(disk_path), f"sw.js cached asset missing on disk: {asset}"


def main():
    print("1/6 Running test_questions.py...")
    print("   ", run_cmd([sys.executable, "tests/test_questions.py"], "test_questions.py"))

    print("2/6 Running test_library.py...")
    print("   ", run_cmd([sys.executable, "tests/test_library.py"], "test_library.py"))

    print("3/6 Running test_engines.mjs...")
    print("   ", run_cmd(["node", "tests/test_engines.mjs"], "test_engines.mjs"))

    print("4/6 Verifying PWA PNG icons...")
    check_png("assets/icon-180.png", 180, 180)
    check_png("assets/icon-192.png", 192, 192)
    check_png("assets/icon-512.png", 512, 512)
    print("    PASS: PNG headers & dimensions verified (180, 192, 512).")

    print("5/6 Verifying manifest, index.html, css/app.css & sw.js...")
    check_manifest()
    check_index_html()
    check_css()
    check_service_worker()
    print("    PASS: iOS PWA shell, relative paths, safe-area CSS & SW asset map verified.")

    print("6/6 Running node --check syntax verification on JS/SW...")
    for js_file in ["js/neuro-engine.js", "js/sync-engine.js", "js/ui-app.js", "sw.js"]:
        full_js = os.path.join(ROOT, js_file)
        assert os.path.exists(full_js), f"Missing JS file: {js_file}"
        run_cmd(["node", "--check", js_file], f"node --check {js_file}")
    print("    PASS: All JS & SW files pass syntax check.")

    print("ALL CHECKS PASSED (172 questions, 16 SVG sheets, Neuro/Sync engines, iOS PWA shell & Service Worker).")


if __name__ == "__main__":
    main()
