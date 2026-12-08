# -*- coding: utf-8 -*-
"""Genera íconos PNG válidos (180, 192, 512) con stdlib pura para iOS & PWA."""
import math
import os
import struct
import zlib

ASSETS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "assets"))


def png_chunk(chunk_type, data):
    chunk = chunk_type + data
    return struct.pack(">I", len(data)) + chunk + struct.pack(">I", zlib.crc32(chunk) & 0xFFFFFFFF)


def encode_png_rgb(width, height, raw_rows):
    header = b"\x89PNG\r\n\x1a\n"
    ihdr = png_chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
    idat = png_chunk(b"IDAT", zlib.compress(bytes(raw_rows), level=6))
    iend = png_chunk(b"IEND", b"")
    return header + ihdr + idat + iend


def clamp_byte(v):
    if v < 0:
        return 0
    if v > 255:
        return 255
    return int(v + 0.5)


def blend(bg, fg, alpha):
    inv = 1.0 - alpha
    return (
        bg[0] * inv + fg[0] * alpha,
        bg[1] * inv + fg[1] * alpha,
        bg[2] * inv + fg[2] * alpha,
    )


def render_icon(size):
    raw = bytearray()
    cx = (size - 1) * 0.5
    cy = (size - 1) * 0.5
    inv_size = 1.0 / max(1, size - 1)
    ring_r = size * 0.34
    ring_thick = max(2.0, size * 0.022)
    star_r = size * 0.25
    dot_r = size * 0.036
    node_dist = size * 0.34

    # 3 neural nodes around the outer ring
    nodes = [
        (cx + node_dist * math.cos(-math.pi / 2), cy + node_dist * math.sin(-math.pi / 2)),
        (cx + node_dist * math.cos(math.pi / 6), cy + node_dist * math.sin(math.pi / 6)),
        (cx + node_dist * math.cos(5 * math.pi / 6), cy + node_dist * math.sin(5 * math.pi / 6)),
    ]

    for y in range(size):
        raw.append(0)  # filter type 0
        ny = y * inv_size
        dy = y - cy
        for x in range(size):
            nx = x * inv_size
            dx = x - cx

            # Diagonal vibrant gradient: Deep Royal Blue (#1449B8) -> Google Blue (#1A73E8) -> Emerald (#0F9D58)
            t = 0.58 * nx + 0.42 * ny
            if t < 0.55:
                u = t / 0.55
                r = 20 * (1 - u) + 26 * u
                g = 73 * (1 - u) + 115 * u
                b = 184 * (1 - u) + 232 * u
            else:
                u = (t - 0.55) / 0.45
                r = 26 * (1 - u) + 15 * u
                g = 115 * (1 - u) + 157 * u
                b = 232 * (1 - u) + 88 * u

            # Soft radial highlight at center
            dist = math.hypot(dx, dy)
            glow = max(0.0, 1.0 - dist / (size * 0.62))
            rgb = (r + glow * 26, g + glow * 34, b + glow * 22)

            # Subtle inner squircle border highlight
            margin = size * 0.075
            inner_half = size * 0.5 - margin
            corner_r = size * 0.17
            qx = max(abs(dx) - (inner_half - corner_r), 0.0)
            qy = max(abs(dy) - (inner_half - corner_r), 0.0)
            sdist = math.hypot(qx, qy) - corner_r
            border_alpha = max(0.0, 1.0 - abs(sdist) / max(1.5, size * 0.012)) * 0.22
            if border_alpha > 0:
                rgb = blend(rgb, (255.0, 255.0, 255.0), border_alpha)

            # Neural halo ring
            ring_diff = abs(dist - ring_r)
            if ring_diff < ring_thick:
                a = (1.0 - ring_diff / ring_thick) * 0.34
                rgb = blend(rgb, (220.0, 248.0, 255.0), a)

            # 4-point Gemini/Sparkle star (superellipse |dx/star_r|^0.62 + |dy/star_r|^0.62 <= 1)
            adx = abs(dx) / star_r
            ady = abs(dy) / star_r
            if adx < 1.15 and ady < 1.15:
                s_val = (adx ** 0.62) + (ady ** 0.62)
                if s_val <= 1.04:
                    aa = 1.0 if s_val <= 0.94 else max(0.0, (1.04 - s_val) / 0.10)
                    rgb = blend(rgb, (255.0, 255.0, 255.0), aa * 0.98)

            # 3 glowing neural nodes on the ring
            for px, py in nodes:
                nd = math.hypot(x - px, y - py)
                if nd <= dot_r + 1.5:
                    aa = 1.0 if nd <= dot_r - 0.8 else max(0.0, (dot_r + 1.5 - nd) / 2.3)
                    rgb = blend(rgb, (167.0, 243.0, 208.0), aa * 0.95)

            raw.append(clamp_byte(rgb[0]))
            raw.append(clamp_byte(rgb[1]))
            raw.append(clamp_byte(rgb[2]))

    return encode_png_rgb(size, size, raw)


def main():
    os.makedirs(ASSETS_DIR, exist_ok=True)
    for size in (180, 192, 512):
        out_path = os.path.join(ASSETS_DIR, f"icon-{size}.png")
        png_bytes = render_icon(size)
        with open(out_path, "wb") as f:
            f.write(png_bytes)
        print(f"Generated {out_path} ({len(png_bytes)} bytes)")


if __name__ == "__main__":
    main()
