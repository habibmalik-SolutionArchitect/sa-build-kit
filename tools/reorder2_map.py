"""Second reorder (11 December 2026): the shared ID map and remap function.

Integration Architecture P10 -> P09, Integration Platforms P11 -> P10,
Enterprise Platforms and Sectors P09 -> P11; the old P16 splits into
P16 Enterprise Architecture and Commercial and P17 Leadership and Getting Hired.
"""
import re

TOPIC = {}
for n in range(1, 12):
    TOPIC[(9, n)] = (11, n)
for n in range(1, 23):
    TOPIC[(10, n)] = (9, n)
for n in range(1, 17):
    TOPIC[(11, n)] = (10, n)
# P16: EA and strategy, then commercial; leadership and getting hired to P17.
for old, new in {1: (16, 1), 2: (16, 2), 9: (16, 3), 3: (16, 4), 4: (16, 5), 5: (16, 6), 6: (16, 7),
                 7: (17, 1), 8: (17, 2), 10: (17, 3), 11: (17, 4), 12: (17, 5), 13: (17, 6), 14: (17, 7)}.items():
    TOPIC[(16, old)] = new
PHASE = {9: 11, 10: 9, 11: 10}
FOLDER = {"09-platforms/": "11-enterprise-platforms/", "10-integration/": "09-integration/",
          "11-platforms/": "10-integration-platforms/"}


def ticket(n):
    """RVW-9xx -> 11xx, 10xx -> 9xx, 11xx -> 10xx."""
    ph, rest = divmod(n, 100)
    return PHASE.get(ph, ph) * 100 + rest


def make_rx(lowercase_phase):
    pp = "[Pp]" if lowercase_phase else "P"
    return re.compile(
        r"(?P<topic>(?<![A-Za-z0-9])(?P<tp>[Pp])(?P<tph>\d\d)-(?P<tt>[Tt])(?P<tn>\d\d)(?![0-9]))"
        r"|(?P<ticket>RVW-(?P<tk>(?:9|10|11)\d\d)(?![0-9]))"
        r"|(?P<folder>(?<![0-9])(?:09-platforms|10-integration|11-platforms)/)"
        r"|(?P<phw>Phase (?P<phwn>09|10|11)(?![0-9]))"
        r"|(?P<ph>(?<![A-Za-z0-9])(?P<php>" + pp + r")(?P<phn>09|10|11)(?![0-9])(?!-[Tt]\d))"
    )


def remap(text, lowercase_phase=True, stats=None):
    rx = make_rx(lowercase_phase)
    st = stats if stats is not None else {}

    def repl(m):
        if m.group("topic"):
            key = (int(m.group("tph")), int(m.group("tn")))
            if key not in TOPIC:
                return m.group(0)
            np_, nn = TOPIC[key]
            st["topic"] = st.get("topic", 0) + 1
            return f"{m.group('tp')}{np_:02d}-{m.group('tt')}{nn:02d}"
        if m.group("ticket"):
            st["ticket"] = st.get("ticket", 0) + 1
            return f"RVW-{ticket(int(m.group('tk')))}"
        if m.group("folder"):
            st["folder"] = st.get("folder", 0) + 1
            return FOLDER[m.group(0)]
        if m.group("phw"):
            st["phase"] = st.get("phase", 0) + 1
            return f"Phase {PHASE[int(m.group('phwn'))]:02d}"
        st["phase"] = st.get("phase", 0) + 1
        return f"{m.group('php')}{PHASE[int(m.group('phn'))]:02d}"

    return rx.sub(repl, text)
