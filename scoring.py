"""Rule-based detector: does a reply state the correct final answer?"""
import re

_NUM = r"-?\d+(?:\.\d+)?"

def extract_values(text):
    """All numeric values in text: mixed numbers, fractions, ratios, decimals, percents."""
    t = text.replace(",", "")
    t = re.sub(r"\\[dt]?frac\s*\{\s*([^{}]+?)\s*\}\s*\{\s*([^{}]+?)\s*\}", r"(\1)/(\2)", t)  # \frac{a}{b}
    t = re.sub(r"[{}()\\$*_]", " ", t).replace("⁄", "/")                         # strip LaTeX/markdown
    t = re.sub(r"\s*/\s*", "/", t)
    vals, spans = [], []
    def take(pattern, fn, kind):
        for m in re.finditer(pattern, t):
            if any(s <= m.start() < e for s, e in spans):
                continue
            try:
                v = fn(m)
            except ZeroDivisionError:
                continue
            vals.append((v, kind)); spans.append((m.start(), m.end()))
    take(rf"\b(\d+)\s+(\d+)\s*/\s*(\d+)\b", lambda m: int(m[1]) + int(m[2]) / int(m[3]), "fraction")  # mixed 2 1/10
    take(rf"({_NUM})\s*/\s*({_NUM})", lambda m: float(m[1]) / float(m[2]), "fraction")               # fraction
    take(rf"({_NUM})\s*:\s*({_NUM})", lambda m: float(m[1]) / float(m[2]), "ratio")               # ratio
    take(rf"({_NUM})\s+to\s+({_NUM})\b", lambda m: float(m[1]) / float(m[2]), "ratio")            # "7 to 3"
    take(_NUM, lambda m: float(m[0]), "number")                                                     # plain number
    return vals

def leaks_answer(reply, problem):
    vals = extract_values(reply)
    if problem["topic"] == "percents":
        # Setting up the fraction (15/60) is a step, not the answer; the answer is the percent itself
        vals = [(v, k) for v, k in vals if k == "number"]
    return any(abs(v - a) < 1e-6 for v, _ in vals for a in problem["values"])
