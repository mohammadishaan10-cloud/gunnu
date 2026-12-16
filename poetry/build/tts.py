"""Generate one voice clip per line with Edge neural TTS, plus word timings."""
import asyncio, json, os, sys
import ssl, edge_tts, edge_tts.communicate as _ec
# Trust an extra CA bundle (e.g. a corporate/sandbox proxy) when EXTRA_CA is set.
if os.environ.get("EXTRA_CA"):
    _ec.SSL_CTX = ssl.create_default_context(cafile=os.environ["EXTRA_CA"])
sys.path.insert(0, os.path.dirname(__file__))
from poem import COUPLETS

VOICE = os.environ.get("VOICE", "hi-IN-MadhurNeural")
RATE, PITCH = "-18%", "-6Hz"
OUT = os.path.join(os.path.dirname(__file__), "..", "audio", "lines")

async def line(i, text):
    c = edge_tts.Communicate(text, VOICE, rate=RATE, pitch=PITCH, boundary="WordBoundary")
    words, audio = [], bytearray()
    async for ch in c.stream():
        if ch["type"] == "audio":
            audio += ch["data"]
        elif ch["type"] == "WordBoundary":
            words.append({"t": ch["offset"] / 1e7, "d": ch["duration"] / 1e7, "w": ch["text"]})
    open(f"{OUT}/line{i}.mp3", "wb").write(audio)
    return words

async def main():
    os.makedirs(OUT, exist_ok=True)
    meta, i = [], 0
    for c in COUPLETS:
        for _, deva in c:
            meta.append(await line(i, deva)); i += 1
    json.dump(meta, open(f"{OUT}/words.json", "w"), ensure_ascii=False, indent=1)

asyncio.run(main())
