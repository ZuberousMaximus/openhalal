"""openhalal: explainable halal screening of food ingredient lists.

    >>> from openhalal import check
    >>> r = check("sugar, pork gelatin")
    >>> r.verdict
    'haram'
    >>> r.reasons[0].found
    'pork gelatin'

The rules live in rules.json, shared with the JavaScript and Dart packages.
A product is only ever called halal when it carries a halal certification label.
"""
from __future__ import annotations

import json
import re
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

__all__ = ["check", "normalize", "Reason", "Result", "RULES", "VERDICTS"]
__version__ = "0.4.3"

VERDICTS = ("halal_certified", "no_forbidden", "doubtful", "haram", "unknown")


def _load() -> dict:
    here = Path(__file__).resolve().parent
    for p in (here / "rules.json", here.parent.parent / "data" / "rules.json"):
        if p.is_file():
            return json.loads(p.read_text(encoding="utf-8"))
    raise FileNotFoundError("rules.json not found")


RULES = _load()
_ACCENTS = RULES["accents"]
# re.ASCII gives \b, \w and \d the same meaning as in JavaScript (no "u" flag), so both engines
# agree next to CJK, Arabic or superscript characters. normalize() maps Unicode spaces to " ".
# The text is already lower-case and patterns are written in lower case, so no IGNORECASE: it
# would only switch off the fast first-character checks of the regex engine.
_FLAGS = re.ASCII
_RULES = [(r["id"], r["level"], re.compile(r["pattern"], _FLAGS), r["explanation"]) for r in RULES["rules"]]
_EXCEPTIONS = [re.compile(e["pattern"], _FLAGS) for e in RULES["exceptions"]]
_REWRITES = [(re.compile(w["pattern"], _FLAGS), w.get("keep"), w.get("replace")) for w in RULES.get("rewrites", [])]
_FLAVOURS = [(re.compile(f["pattern"], re.ASCII), f["group"]) for f in RULES["flavourings"]]
# Invisible characters (soft hyphen, zero-width space/joiners, direction marks, word joiner, invisible
# operators, BOM) can sit inside a word ("r\u200bum") or between two words ("no\ufeffpork"), and a word
# can be split by a hyphen or a soft hyphen at a line break ("Kochschin-\nken", even across blank lines).
# Such a list is read twice, once with the word joined and once as printed, and every reason found in
# either reading is kept.
_INVISIBLE = re.compile(r"[\u00ad\u180e\u200b-\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\ufeff]")
_LINE_HYPHEN = re.compile(
    r"(?<=[a-z\u00df-\u024f\u0370-\u03ff\u0400-\u04ff])[-\u00ad][ \t]*(?:\r?\n[ \t]*)+(?=[a-z\u00df-\u024f\u0370-\u03ff\u0400-\u04ff])")
# An empty list is one made only of these characters: whitespace for Python str.strip() and for JavaScript
# trim() alike, plus the invisible characters above. The JavaScript engine uses the same class.
_BLANK = re.compile(r"[\s\x1c-\x1f\x85\u00ad\u180e\u200b-\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\ufeff]")
_MARKERS = [(re.compile(r"^arome_(?:alcool|viande)_(\w+)$"), r"\1 flavouring"), (re.compile(r"^levure_biere$"), "brewer's yeast"),
            (re.compile(r"^(root|birch|ginger)_beer$"), r"\1 beer"), (re.compile(r"^(malz|ingwer|gember)_bier$"), r"\1bier")]
_LABELS = set(RULES["halal_labels"])
# A vegetarian or vegan mark on the whole product (halal-finder 2.1.4, user 2026-12-20: "should read V labels"): the
# emulsifiers and other additives that may be of animal origin (E471, E481, ...) can't be, so they are not doubtful.
# Open Food Facts tags: en:vegetarian, en:vegan, en:v-label-vegetarian, ... (never en:non-vegetarian or en:not-vegan).
_VEG_LABEL = re.compile(r"^(?:[a-z]{2}:)?(?!non|not|no-)[a-z-]*\b(vegan|vegetarian)\b")
_ACCEPTED_ALCOHOL = {"alcohol", "alcohol-de", "alcohol-fi", "alcohol-ml", "alcohol-bn", "alcohol-hi", "alcohol-so", "alcohol-ar",
                     "alcohol-ps", "alcohol-zh"}
# A kosher mark (halal-finder 2.1.4, user 2026-12-20: "Muslims can eat kosher"): no pork, and meat, fat, gelatine,
# rennet and animal-origin additives are accepted. Alcohol is not (kosher allows wine), and haram words still count.
_KOSHER_LABEL = re.compile(r"kosher|casher|cacher|koosjer|pareve|parve")
_KOSHER_CLEARS = ("meat", "animal-fat", "gelatin", "beef-gelatin", "collagen", "rennet", "animal-origin-additive", "animal-origin-item",
                  "meat-flavouring")
# Allergy advice ("may contain crustaceans", "peut contenir des mollusques", "kan schaaldieren bevatten") is about
# traces from the factory, not an ingredient: shellfish named only there does not count.
_ADVICE = re.compile(r"(?:\bmay (?:also )?contain|\bcan contain|\bproduced (?:in|on)|\bmade (?:in|on) a|\bfactory (?:that|which)"
                     r"|\btraces? of|\bpeut contenir|\btraces? (?:eventuelles? )?(?:de|d')|\bfabrique dans"
                     r"|\bbevat mogelijk|\bsporen van|\bkan (?:[a-z]+ ){0,8}?bevatten|\bkann spuren|\bspuren von"
                     r"|\ballerg\w*(?: advice| info\w*)?\s?:)[^.;]*")
_NOT_ETHANOL = re.compile(r"arom|wein|wine|wijn|vin")   # a spirit's flavouring, or alcohol named after wine (Weingeist)
_NOT_RENNET = re.compile(r"peps|lipas|porc|pork|pig|swine|varken|schwein|cerdo|maiale|suin")
_SHELLAC = re.compile(r"shellac|schellac?k|laque|laca|lacca|\be ?904\b|glaze|lac resin")
_GELATIN_WORD = re.compile("gelatin|j[ae]latii?n|جيلاتين|젤라틴|جیلاتین|জেলাটিন|जिलेट[िी]न")
# An emulsifier the ingredient list itself names (E471, E 472e, INS 471, or "mono- and diglycerides" for E471)
# is judged from the list, where the label may say it is of plant origin. The Open Food Facts additive and
# ingredient tags with the same code would otherwise flag it again, so they are not added. The JavaScript
# engine uses the same two patterns. Both only match what the animal-origin-additive rule itself flags in the
# text, so a tag is never dropped for a wording the text rule would miss ("mono og diglycerider").
_NAMED_CODE = re.compile(r"(?<![a-z0-9])(?:e|ins(?: no\.?)?)[ .\-–]{0,2}(472[a-f]|47[1-7]|48[1-3]|49[1-5]|57[02])(?![0-9a-z])")
_NAMED_E471 = re.compile(r"(?<![a-z0-9_])mono[- ]*(?:(?:et|and|und|en|y|e|ve|ja|og|och|a|es|i|or|&)[- ]*)?di-?gl[iy][cs]eri[dt]")


@dataclass(frozen=True)
class Reason:
    level: str  # "haram" or "doubtful"
    found: str  # the words found in the list
    rule: str  # rule id in rules.json
    explanation: dict  # {"en": ..., "fr": ...}

    def text(self, lang: str = "en") -> str:
        return self.explanation.get(lang) or self.explanation["en"]


@dataclass(frozen=True)
class Result:
    verdict: str
    reasons: list = field(default_factory=list)
    certified: bool = False

    @property
    def found(self) -> list:
        return list(dict.fromkeys(r.found for r in self.reasons))

    def to_dict(self, lang: str = "en") -> dict:
        return {
            "verdict": self.verdict,
            "certified": self.certified,
            "reasons": [{"level": r.level, "found": r.found, "rule": r.rule, "explanation": r.text(lang)} for r in self.reasons],
        }


def normalize(text: str) -> str:
    """Lower-case and strip accents (French, German, Turkish, Spanish...)."""
    # HTML entities, then the accent map (footnote superscripts go before NFKC turns them into digits),
    # then NFKC (half-width kana, NFD kana/Hangul, Arabic presentation forms, fullwidth punctuation).
    text = _ENTITY.sub(_entity, text)
    text = "".join(_ACCENTS.get(c, c) for c in text)
    text = unicodedata.normalize("NFKC", text).replace("İ", "i").lower()
    text = "".join(_ACCENTS.get(c, c) for c in text)
    # Open Food Facts marks allergens as _word_ ("_vin_ rouge", "_Schweinefleisch_"): an underscore is a space here,
    # and the markers the engine makes later (arome_alcool_0, root_beer) cannot be forged from the input.
    text = text.replace("_", " ")
    text = _ARABIC_E.sub("e", text)
    return _MIXED.sub(_unmix, text)


# The letter E spelled in Arabic before an E-number ("إي 471", "اي ١٢٠", "إى 120", Persian "ای") is written as a
# Latin e. The letters that make it part of a longer word are listed explicitly, and the JavaScript engine uses the
# same list: \w (Python) and \p{L} (JavaScript) follow different Unicode versions. A number followed by a unit is a
# quantity, not an E-number: "(أي 120 غرام)" means "that is 120 grams".
_ARABIC_E = re.compile(
    r"(?<![0-9a-zªµºÀ-ÖØ-öø-ɏͰ-ϿЀ-ԯ"
    r"ؠ-ؿف-ي٠-٩ٮ-ۓەۮ-ۿݐ-ݿࡰ-ࣿ\u00ad\u200b-\u200f])"
    r"[إأا][يىی][ .\-–]{0,2}(?=[0-9])"
    r"(?![0-9]+(?:[.,][0-9]+)?[ \t]*(?:%|(?:كيلو|سعر|کیلو|کالری|میلی|لیتر|درصد|عدد)|(?:غ|غم|غرام|جم|جرام|مغ|ملغ|مل|ملل|كغ|كجم|لتر|ل|گرم|گ)"
    r"(?![ء-يٮ-ۓەۺ-ۿݐ-ݿ])|(?:g|mg|ml|kg|kcal|cal|l)(?![a-z])))"
)

# A word that mixes Latin and Cyrillic look-alikes ("pоrk" with a Cyrillic о) is written in the script of
# most of its letters. Words in one script are left alone.
_MIXED = re.compile("[a-zа-яёіјѕ]+")
_TO_LAT = str.maketrans("аеорсухіјѕ", "aeopcyxijs")
_TO_CYR = str.maketrans("aeopcyxijs", "аеорсухіјѕ")


def _unmix(m: re.Match) -> str:
    w = m.group(0)
    lat = sum("a" <= c <= "z" for c in w)
    if lat == 0 or lat == len(w):
        return w
    return w.translate(_TO_LAT if 2 * lat >= len(w) else _TO_CYR)


_ENTITY = re.compile(r"&(?:#(\d{1,7})|#[xX]([0-9a-fA-F]{1,6})|([a-zA-Z]+));")
_NAMED = {"shy": "­", "nbsp": " ", "amp": "&", "quot": '"', "apos": "'", "lt": "<", "gt": ">", "szlig": "ss", "aelig": "ae", "oelig": "oe"}
_NAMED_ACCENT = re.compile(r"([a-zA-Z])(?:grave|acute|circ|uml|tilde|cedil|ring|slash|caron|breve|ogon|macr|dot|dblac)")


def _entity(m: re.Match) -> str:
    if m.group(3):
        name = m.group(3)
        if name.lower() in _NAMED:
            return _NAMED[name.lower()]
        a = _NAMED_ACCENT.fullmatch(name)
        return a.group(1) if a else m.group(0)
    cp = int(m.group(1)) if m.group(1) else int(m.group(2), 16)
    return chr(cp) if 0 < cp <= 0x10FFFF and not 0xD800 <= cp <= 0xDFFF else m.group(0)


def _flavour(m: re.Match, group) -> str:
    groups = group if isinstance(group, list) else [group]
    word = next((m.group(g) for g in groups if m.group(g)), "")
    return f"arome_alcool_{word}"


def _search(ingredients: str, additives: list[str]) -> list[Reason]:
    text = normalize(ingredients)
    joined = _INVISIBLE.sub("", _LINE_HYPHEN.sub("", text))
    if joined == text:
        return _tidy(_scan(text, additives))
    reasons = _scan(joined, additives)
    for r in _scan(_INVISIBLE.sub("|", text), additives):
        if not any(o.level == r.level and o.found == r.found for o in reasons):
            reasons.append(r)
    return _tidy(reasons)


def _scan(text: str, additives: list[str]) -> list[Reason]:
    for ex in _EXCEPTIONS:
        text = ex.sub(" ", text)
    for rx, keep, replace in _REWRITES:
        if keep:
            text = rx.sub(lambda m, k=keep: f" {m.group(k) or ''} ", text)
        else:
            text = rx.sub(lambda m, r=replace: r.format(next((g for g in m.groups() if g), "")), text)
    for pattern, group in _FLAVOURS:
        text = pattern.sub(lambda m, g=group: _flavour(m, g), text)
    codes = " ".join(a.replace("en:", "").replace("fr:", "") for a in additives)
    target = f"{text} {normalize(codes)}"

    reasons: list[Reason] = []
    seen = set()
    for rid, level, rx, expl in _RULES:
        for m in rx.finditer(target):
            word = m.group(0).strip()
            for mk, shown in _MARKERS:
                word = mk.sub(shown, word)
            if (level, word) not in seen:
                seen.add((level, word))
                reasons.append(Reason(level, word, rid, expl))
    return reasons


def _tidy(reasons: list[Reason]) -> list[Reason]:
    # "pork gelatin" found as haram: drop the plain "gelatin" doubt.
    if any(r.level == "haram" and _GELATIN_WORD.search(r.found) for r in reasons):
        reasons = [r for r in reasons if not (r.level == "doubtful" and r.rule == "gelatin")]
    # A pork collagen casing is already classified by its specific haram rule.
    if any(r.level == "haram" and r.rule == "pork-collagen-casing" for r in reasons):
        reasons = [r for r in reasons if not (r.level == "doubtful" and r.rule == "collagen")]
    # "porc" inside "gelatine de porc": keep only the most precise mention.
    # One substring test per reason against the joined longer findings of the same level, so a list with
    # thousands of findings is not quadratic in Python code.
    longer: dict = {}
    keep = set()
    for r in sorted(reasons, key=lambda x: -len(x.found)):
        bucket = longer.setdefault(r.level, {})
        if not any(r.found in joined for n, joined in bucket.items() if n > len(r.found)):
            keep.add(id(r))
        bucket[len(r.found)] = bucket.get(len(r.found), "") + "\x00" + r.found
    return [r for r in reasons if id(r) in keep]


def _named_codes(ingredients: str) -> set:
    text = normalize(ingredients)
    named = {"e" + c for c in _NAMED_CODE.findall(text)}
    if _NAMED_E471.search(text):
        named.add("e471")
    return named


def _tag_code(tag) -> str:
    return str(tag).split(":", 1)[-1].strip().lower()


def check(ingredients: str = "", labels=(), additives=(), tags=()) -> Result:
    """Screen one product.

    ingredients: the ingredient list as printed (any supported language).
    labels: Open Food Facts label tags, e.g. ["en:halal"].
    additives: additive tags, e.g. ["en:e471"].
    tags: Open Food Facts normalized ingredient tags, e.g. ["en:pork-gelatin"].
    """
    named = _named_codes(ingredients or "")
    if named:
        additives = [a for a in additives if _tag_code(a) not in named]
        tags = [t for t in tags if _tag_code(t) not in named]
    reasons = _search(ingredients or "", list(additives))
    if tags:
        t = ", ".join(x.split(":", 1)[-1].replace("-", " ") for x in tags)
        for r in _search(t, []):
            if not any(y.rule == r.rule for y in reasons):
                reasons.append(r)
    certified = any(l.lower() in _LABELS for l in labels)
    # A kosher mark: meat, fat, gelatine, rennet and animal-origin additives accepted (see _KOSHER_CLEARS).
    if any(_KOSHER_LABEL.search(str(l).lower()) for l in labels):
        reasons = [r for r in reasons if not (r.level == "doubtful" and r.rule.startswith(_KOSHER_CLEARS))]
    # Shellfish named only in allergy advice ("may contain crustaceans") is not an ingredient.
    if any(r.rule == "shellfish" for r in reasons):
        text = normalize(ingredients or "")
        advice = " ".join(m.group(0) for m in _ADVICE.finditer(text))
        rest = _ADVICE.sub(" ", text)
        reasons = [r for r in reasons if not (r.rule == "shellfish" and r.found in advice and r.found not in rest)]
    # Hanafi view (halal-finder, user 2026-12-20): accepted, so not doubtful. Ethanol of unstated origin in small amounts
    # (flavour carriers, vanilla extract; wine, beer, spirits and alcoholic strengths stay haram, and a spirit's
    # flavouring such as Finnish rommiaromi and alcohol named after wine such as Weingeist stay doubtful); shellac (an insect
    # secretion, like honey); rennet and cheese enzymes, also from animals not slaughtered by the rite, but never from
    # pigs (the pork word itself is haram) and not pepsin or lipase, which are often porcine.
    reasons = [r for r in reasons if not (r.level == "doubtful" and (
        (r.rule in _ACCEPTED_ALCOHOL and not _NOT_ETHANOL.search(r.found)) or (r.rule.startswith("animal-origin-additive") and _SHELLAC.search(r.found))
        or (r.rule == "rennet" and not _NOT_RENNET.search(r.found))))]
    # A vegetarian or vegan mark: additives that may be of animal origin can't be.
    if any(_VEG_LABEL.match(str(l).lower()) for l in labels):
        reasons = [r for r in reasons if not (r.level == "doubtful" and r.rule.startswith("animal-origin-additive"))]
    empty = not _BLANK.sub("", ingredients or "") and not additives and not tags

    haram = [r for r in reasons if r.level == "haram"]
    doubtful = [r for r in reasons if r.level == "doubtful"]
    if haram:
        return Result("haram", haram + doubtful, certified)
    if certified:
        return Result("halal_certified", doubtful, True)
    if empty:
        return Result("unknown", [], False)
    if doubtful:
        return Result("doubtful", doubtful, False)
    return Result("no_forbidden", [], False)
