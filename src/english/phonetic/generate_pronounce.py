from __future__ import annotations
from typing import Optional, List
import re

import eng_to_ipa as engipa
from g2p_en import G2p

_g2p_model: Optional[G2p] = None

def _get_g2p_model() -> G2p:
    global _g2p_model
    if _g2p_model is None:
        _g2p_model = G2p()
    return _g2p_model


def _clean_eng_to_ipa_result(s: str) -> Optional[str]:
    if not s:
        return None
    s = s.strip()
    if not s:
        return None
    if not (s.startswith("/") and s.endswith("/")):
        s = f"/{s.strip('/')}/"
    return s


def _arpabet_tokens(word: str) -> List[str]:
    g2p = _get_g2p_model()
    raw = g2p(word)
    return [tok for tok in raw if re.match(r"^[A-Z]+[0-2]?$", tok)]


def _arpabet_to_ipa_with_stress(tokens: List[str]) -> Optional[str]:
    ipa_parts: List[str] = []
    for tok in tokens:
        m = re.match(r"^([A-Z]+)([0-2]?)$", tok)
        if not m:
            continue
        base, stress = m.group(1), m.group(2)

        ipa_symbol = ARPABET_TO_IPA.get(base)
        if ipa_symbol is None:
            ipa_symbol = base.lower()

        if stress == "1":
            ipa_parts.append("ˈ" + ipa_symbol)
        elif stress == "2":
            ipa_parts.append("ˌ" + ipa_symbol)
        else:
            ipa_parts.append(ipa_symbol)

    ipa = "".join(ipa_parts)
    if not ipa:
        return None
    return f"/{ipa}/"


def auto_ipa(word: str) -> Optional[str]:
    ipa1 = _clean_eng_to_ipa_result(engipa.convert(word))
    if ipa1:
        return ipa1
    else :
        tokens = _arpabet_tokens(word)
        ipa2 = _arpabet_to_ipa_with_stress(tokens)
        if ipa2:
            return ipa2
    return None


if __name__ == "__main__":
    tests = ["hello", "world", "photography", "throughout", "record", "AI", "Xiaoyu"]
    print("Initializing G2p model...")
    for w in tests:
        print(w, "->", auto_ipa(w))
