"""Draft voice for Episode 2 (edge-tts). A KikiVoice clip with the same name in voice/ can replace any line."""
import asyncio, edge_tts, pathlib
V = pathlib.Path(__file__).parent / "voice"
G, D = "hi-IN-SwaraNeural", "hi-IN-MadhurNeural"
L = [
 ("01", G, "चादर के नीचे, दादी नहीं थीं।", "-12%", "+38Hz"),
 ("02", G, "रात ग्यारह बजे, मैंने पापा को जगाया। पापा, दादी ने मुझसे बात की।", "+0%", "+38Hz"),
 ("03", G, "पापा का चेहरा, सफेद पड़ गया।", "-6%", "+38Hz"),
 ("04", G, "लाश वैसे ही पड़ी थी। सिर, हाथ, पैर, सब दिख रहा था।", "-4%", "+38Hz"),
 ("05", G, "पापा ने, चादर खींची।", "-8%", "+38Hz"),
 ("06", G, "तकिये। सिर्फ तकिये।", "-14%", "+38Hz"),
 ("07", G, "दरवाज़ा तो, अंदर से बंद है।", "-12%", "+4Hz"),
 ("08", G, "तभी मेरे कंधे पर, एक ठंडा हाथ आया। मैंने सोचा, मां है।", "-8%", "+38Hz"),
 ("09", G, "पर मां तो, सामने खड़ी थी।", "-14%", "+38Hz"),
 ("10", G, "गोलू... मना किया था ना?", "-28%", "-25Hz"),
]
async def one(n, v, t, r, p):
    await edge_tts.Communicate(t, v, rate=r, pitch=p).save(str(V / f"{n}.mp3"))
async def main():
    await asyncio.gather(*(one(*l) for l in L))
asyncio.run(main())
