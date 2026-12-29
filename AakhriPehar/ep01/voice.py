"""Draft voice for Episode 1 (edge-tts). A KikiVoice clip with the same name in voice/ can replace any line."""
import asyncio, edge_tts, pathlib
V = pathlib.Path(__file__).parent / "voice"
G, D = "hi-IN-SwaraNeural", "hi-IN-MadhurNeural"
L = [
 ("01", G, "मेरी दादी, आज शाम मर गई।", "-12%", "+38Hz"),
 ("02", G, "लाश आंगन में रखी है। दादा ने उनके पैर के अंगूठे, धागे से बांधे, और बोले।", "+0%", "+38Hz"),
 ("03", D, "सुबह तक, ये धागा टूटना नहीं चाहिए।", "-12%", "-22Hz"),
 ("04", G, "रात दस बजे, सबकी आंख लग गई। सिर्फ मैं जाग रहा था।", "-4%", "+38Hz"),
 ("05", G, "धागा, टूट गया।", "-14%", "+38Hz"),
 ("06", G, "हवा बंद थी। पर चादर हिल रही थी। जैसे कोई, सांस ले रहा हो।", "-10%", "+38Hz"),
 ("07", G, "फिर, चादर सरक गई।", "-12%", "+38Hz"),
 ("08", G, "गोलू... किसी को, बताना मत।", "-28%", "-25Hz"),
]
async def one(n, v, t, r, p):
    await edge_tts.Communicate(t, v, rate=r, pitch=p).save(str(V / f"{n}.mp3"))
async def main():
    await asyncio.gather(*(one(*l) for l in L))
asyncio.run(main())
