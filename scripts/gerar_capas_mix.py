#!/usr/bin/env python3
"""Gera capas quadradas (PNG) para as pastas Mix: disco de vinil com uma cor de destaque por pasta.
Python puro. Uso: python3 scripts/gerar_capas_mix.py PASTA_DESTINO
Cada pasta ganha NOME.png; depois converta para AlbumArt.jpg (o Player prefere esse nome)."""
import os, struct, sys, zlib, math

BG = (0x14, 0x14, 0x17)
CAPAS = {"Mix": (0xE8, 0xA5, 0x4B), "Mix Flac": (0x4B, 0xA3, 0xE8),
         "Mix br": (0x5B, 0xC2, 0x7A), "Brasileiras": (0xE8, 0x60, 0x4B)}
N = 600  # tamanho em pixels

def cor(x, y, ac):
    """cor no ponto (x,y) do quadrado 600x600"""
    d = math.hypot(x - N / 2, y - N / 2)
    if d > 240: return BG
    if d <= 26: return ac                     # furo central: ponto de destaque
    if d <= 80: return BG                     # etiqueta escura ao redor do ponto
    if d <= 92: return ac                     # aro da etiqueta
    for r in (140, 185, 225):                 # sulcos do disco (anéis escuros)
        if abs(d - r) <= 4: return BG
    return ac

def png(caminho, ac, ss=3):
    linhas = []
    for j in range(N):
        lin = bytearray([0])
        for i in range(N):
            r = g = b = 0
            for sj in range(ss):
                for si in range(ss):
                    c = cor(i + (si + .5) / ss, j + (sj + .5) / ss, ac)
                    r += c[0]; g += c[1]; b += c[2]
            n = ss * ss
            lin += bytes((r // n, g // n, b // n))
        linhas.append(bytes(lin))
    ch = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    open(caminho, "wb").write(b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", N, N, 8, 2, 0, 0, 0))
        + ch(b"IDAT", zlib.compress(b"".join(linhas), 9)) + ch(b"IEND", b""))

destino = sys.argv[1]
for nome, ac in CAPAS.items():
    os.makedirs(os.path.join(destino, nome), exist_ok=True)
    png(os.path.join(destino, nome, "AlbumArt.png"), ac)
print("capas geradas em", destino)
