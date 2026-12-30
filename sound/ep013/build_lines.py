"""Script (episodes/013-off-duty.md) -> sound/ep013/ep013_lines.json. Character lines get their own ZONOS base voice."""
import json, re, sys
SRC = "episodes/013-off-duty.md"
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
def two(n):
    if n < 20: return ONES[n]
    return TENS[n // 10] + ("-" + ONES[n % 10] if n % 10 else "")
def year(m):
    y = int(m.group(0))
    if 2000 <= y <= 2009: return "two thousand and " + ONES[y - 2000]
    return two(y // 100) + " " + (two(y % 100) if y % 100 >= 10 else "oh " + ONES[y % 100])
V = {
    "NIKO": ("Imogen_en-British_F_1", {"room.clean": 4, "identity.age": -3.0, "pitch.pitch": 1.2, "delivery.conversational": 1.5}),
    "DOCTOR": ("Thaddeus_en-announcervoice_M_1", {"room.clean": 4, "identity.age": 1.2, "delivery.conversational": 2.0, "delivery.tempo": -0.2}),
    "TEACHER": ("Imogen_en-British_F_1", {"room.clean": 4, "identity.age": 0.8, "delivery.conversational": 1.5}),
    "NURSE": ("Savannah_en-American_F_1", {"room.clean": 4, "identity.age": 0.3, "delivery.conversational": 1.5}),
    "MUM": ("Morgana_en-witch_F_1", {"room.clean": 4, "identity.age": -0.3, "delivery.conversational": 2.0, "emotions.serene": 1.0}),
    "MUM_OLD": ("Morgana_en-witch_F_1", {"room.clean": 3, "identity.age": 2.6, "delivery.conversational": 1.8, "delivery.tempo": -0.3}),
    "JOAN": ("Imogen_en-British_F_1", {"room.clean": 4, "identity.age": 1.8, "delivery.conversational": 2.0}),
    "SUNNY": ("Savannah_en-American_F_1", {"room.clean": 4, "identity.age": -0.8, "expressive.expressive": 1.0, "pitch.pitch": 0.4}),
    "GREG": ("Thaddeus_en-announcervoice_M_1", {"room.clean": 4, "identity.age": -0.3, "delivery.conversational": 2.0}),
    "MRS_PELL": ("Morgana_en-witch_F_1", {"room.clean": 3, "identity.age": 3.0, "delivery.conversational": 1.5, "delivery.tempo": -0.4}),
    "FRANK": ("Thaddeus_en-announcervoice_M_1", {"room.clean": 3, "identity.age": 2.6, "delivery.tempo": -0.4, "delivery.conversational": 1.5}),
    "FRANK_YOUNG": ("Thaddeus_en-announcervoice_M_1", {"room.clean": 4, "identity.age": -1.0, "delivery.conversational": 2.0, "pitch.pitch": 0.4}),
    "HELEN": ("Imogen_en-British_F_1", {"room.clean": 4, "identity.age": 0.0, "delivery.conversational": 2.0}),
    "AGENT": ("Morgana_en-witch_F_1", {"room.clean": 4, "identity.age": -0.5, "delivery.conversational": 1.0}),
    "BUYER": ("Jett_en-energetic_M_1", {"room.clean": 4, "delivery.conversational": 1.5, "identity.age": 1.0}),
    "RUTH": ("Imogen_en-British_F_1", {"room.clean": 3, "identity.age": 3.0, "delivery.conversational": 1.5, "delivery.tempo": -0.3}),
    "BARBER": ("Cillian_en-Irish_M_1", {"room.clean": 4, "identity.age": 1.5, "delivery.conversational": 2.0}),
    "KYLE": ("Jett_en-energetic_M_1", {"room.clean": 4, "delivery.conversational": 2.0, "identity.age": 0.5}),   # character -> (base voice, controls)
    "MAYA": ("Savannah_en-American_F_1", {"room.clean": 4, "delivery.conversational": 1.0}),
    "MOM": ("Imogen_en-British_F_1", {"room.clean": 3, "identity.age": 1.5, "delivery.conversational": 1.0}),
    "MOM_OLD": ("Imogen_en-British_F_1", {"room.clean": 3, "identity.age": 3.0, "delivery.tempo": -0.6}),
    "SAM": ("Thaddeus_en-announcervoice_M_1", {"room.clean": 4, "identity.age": -1.5, "delivery.conversational": 2.0,
                                              "pitch.pitch": 0.5}),
    "SAM_OLD": ("Thaddeus_en-announcervoice_M_1", {"room.clean": 4, "identity.age": 2.0, "delivery.conversational": 1.0,
                                                  "pitch.pitch": 0.5}),
    "LEO": ("Imogen_en-British_F_1", {"room.clean": 4, "identity.age": -3.0, "pitch.pitch": 1.5}),
    "LEO_TEEN": ("Wyatt_en-American_M_1", {"room.clean": 4, "identity.age": -2.5, "pitch.pitch": 0.6}),
    "LEO_ADULT": ("Wyatt_en-American_M_1", {"room.clean": 4, "identity.age": -1.0, "pitch.pitch": 0.8,
                                           "delivery.conversational": 1.5}),
    "DAD": ("Thaddeus_en-announcervoice_M_1", {"room.clean": 3, "identity.age": 2.5, "delivery.tempo": -0.5,
                                               "delivery.conversational": 1.0}),
    "DAN": ("Wyatt_en-American_M_1", {"room.clean": 4, "identity.age": -0.5, "delivery.conversational": 1.0}),
    "DAN_MID": ("Wyatt_en-American_M_1", {"room.clean": 4, "identity.age": 1.0, "delivery.conversational": 1.0}),
    "DAN_OLD": ("Wyatt_en-American_M_1", {"room.clean": 4, "identity.age": 3.0, "emotions.sad": 1.0,
                                          "delivery.tempo": -0.6}),
}
OVERRIDE = {}
out = []
for raw in open(SRC):
    m = re.match(r"^([a-j]\d+[a-z]?)\.\s+(.*)$", raw.strip())
    if not m: continue
    lid, t = m.groups()
    who = None
    sm = re.match(r'^(NIKO|DOCTOR|TEACHER|NURSE|MUM_OLD|MUM|JOAN|SUNNY|GREG|MRS_PELL|FRANK_YOUNG|FRANK|HELEN|AGENT|BUYER|RUTH|BARBER|KYLE|MAYA|MOM_OLD|MOM|DAD|SAM_OLD|SAM|LEO_TEEN|LEO_ADULT|LEO|DAN_OLD|DAN_MID|DAN)\b[^:]*:\s*"?(.*?)"?\s*$', t)
    if sm:
        who, t = sm.group(1), sm.group(2)
    who = OVERRIDE.get(lid, who)
    t = t.replace("U.S.", "US").replace("Agent", "agent").replace("GTA 6", "GTA Six")
    t = re.sub(r"\b(19|20)\d\d\b", year, t)
    t = re.sub(r"\$(\d+)", r"\1 dollars", t)
    t = t.replace(" —", ",").replace("—", ",").replace("…", ",").replace("  ", " ").strip()
    if not re.search(r"[.!?][\"”]?$", t): t += "."
    t = t[0].upper() + t[1:]
    ln = {"id": lid, "text": t}
    if who:
        b, c = V[who]; ln.update(base=b, controls=c, who=who)
    out.append(ln)
json.dump(out, open("sound/ep013/ep013_lines.json", "w"), indent=1, ensure_ascii=False)
print(len(out), "lines;", sum(1 for l in out if l.get("who")), "character lines")
for l in out:
    if l.get("who") or re.search(r"\d", l["text"]): print(l["id"], l.get("who", ""), l["text"])
