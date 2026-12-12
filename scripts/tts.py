#!/usr/bin/env python3
"""Voz gratuita (Microsoft Edge TTS) + tiempos de cada palabra.
Uso: python3 scripts/tts.py voz/NOMBRE.txt [voz] [velocidad]
Crea voz/NOMBRE.mp3 y voz/NOMBRE.words.json"""
import asyncio, json, sys
import edge_tts

async def main(src, voice, rate):
    text = open(src, encoding="utf-8").read().strip()
    base = src[:-4]
    com = edge_tts.Communicate(text, voice, rate=rate, boundary="WordBoundary")
    words = []
    with open(base + ".mp3", "wb") as f:
        async for ch in com.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                words.append({"t0": ch["offset"] / 1e7, "t1": (ch["offset"] + ch["duration"]) / 1e7, "w": ch["text"]})
    json.dump({"voice": voice, "rate": rate, "words": words}, open(base + ".words.json", "w"), ensure_ascii=False, indent=1)
    print(voice, len(words), "palabras")

if __name__ == "__main__":
    a = sys.argv[1:]
    asyncio.run(main(a[0], a[1] if len(a) > 1 else "es-MX-JorgeNeural", a[2] if len(a) > 2 else "+15%"))
