"""The poem: Roman text (shown on screen) and Devanagari (fed to the Hindi voice).
Both lines in a pair have the same number of words, so spoken word timings map 1:1."""
TITLE = "Har Dua Mein"
COUPLETS = [
    [("Kuch log dil mein is tarah utar jaate hain,",
      "कुछ लोग दिल में इस तरह उतर जाते हैं,"),
     ("Jaise phool khushboo mein bikhar jaate hain.",
      "जैसे फूल ख़ुशबू में बिखर जाते हैं।")],
    [("Na unse roz baat hoti hai, na mulaqat,",
      "न उनसे रोज़ बात होती है, न मुलाक़ात,"),
     ("Magar woh har dua mein yaad aa jaate hain.",
      "मगर वो हर दुआ में याद आ जाते हैं।")],
    [("Humne khamoshi ko bhi apna hunar bana liya,",
      "हमने ख़ामोशी को भी अपना हुनर बना लिया,"),
     ("Jo dard lafzon mein na keh sake, use dua bana liya.",
      "जो दर्द लफ़्ज़ों में न कह सके, उसे दुआ बना लिया।")],
    [("Duniya samajhti rahi ke hum badal gaye hain,",
      "दुनिया समझती रही के हम बदल गए हैं,"),
     ("Hum toh bas waqt ke saath sambhal gaye hain.",
      "हम तो बस वक़्त के साथ संभल गए हैं।")],
]
for c in COUPLETS:
    for r, d in c:
        assert len(r.split()) == len(d.split()), (r, d)
