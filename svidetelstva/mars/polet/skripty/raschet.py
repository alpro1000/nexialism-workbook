#!/usr/bin/env python3
"""Calculation for the appendix "A Flight to Mars and Back". Standard library only.

Run:  python3 -I svidetelstva/mars/polet/skripty/raschet.py     -> vystup/raschet.json, vystup/RASCHET.md
The option --kontrola compares the numbers with files of the working repository and does not run here.
"""
import json
import math
import sys
from datetime import date
from pathlib import Path

TU = Path(__file__).resolve().parent.parent
G0 = 9.80665


def c(x, n=1):
    return f"{x:.{n}f}"


def zasoba(rychlost_t_den, ztrata, dni, start=0.0):
    """Reserve in the tank, t: a constant inflow and a loss of a share of the reserve per day."""
    s = start
    for _ in range(int(dni)):
        s = (s + rychlost_t_den) * (1 - ztrata)
    return s


def spocti():
    v = json.loads((TU / "data/vstupy.json").read_text(encoding="utf-8"))
    okna = json.loads((TU / "data" / v["okna"]["tab"]).read_text(encoding="utf-8"))["okna"]
    mise = {}
    for o in okna:
        m = o["mise_dlouhy_pobyt"]
        s = m["tam"]["start"]
        mise[s[:4]] = {"start": s, "prilet": m["tam"]["prilet"], "vzlet": m["zpet"]["start"], "zeme": m["zpet"]["prilet"]}
    d = lambda a, b: (date.fromisoformat(b) - date.fromisoformat(a)).days
    m31, m33, m35 = mise["2031"], mise["2033"], mise["2035"]
    r = {"mise": {k: mise[k] for k in ("2031", "2033", "2035")}}
    r["let_tam"], r["pobyt"], r["let_zpet"] = d(m33["start"], m33["prilet"]), d(m33["prilet"], m33["vzlet"]), d(m33["vzlet"], m33["zeme"])
    r["celkem"] = d(m33["start"], m33["zeme"])
    k = v["davka"]
    r["davka_mSv"] = (r["let_tam"] + r["let_zpet"]) * k["let_mSv_den"] + r["pobyt"] * k["povrch_mSv_den"]
    r["davka_podil"] = r["davka_mSv"] / k["limit_mSv"]

    w = v["vzlet_1sol"]
    r["dv_celkem"] = sum(w["dv_m_s"])
    r["podil_paliva_rovnice"] = 1 - math.exp(-r["dv_celkem"] / (w["isp_s"] * G0))
    r["podil_paliva_zdroj"] = (w["kyslik_t"] + w["metan_t"]) / w["start_t"]
    r["bez_kysliku_t"] = w["na_povrch_t"]
    r["nizka_orbita_t"] = v["vzlet_nizka_orbita"]["na_povrch_t"]

    r["mezi_priletem_a_startem"] = d(m31["prilet"], m33["start"])
    r["prace_dni"] = r["mezi_priletem_a_startem"] - v["rozbeh_a_rezerva_dni"]["hodnota"]
    hod = r["prace_dni"] * 24
    r["kg_h_25"] = w["kyslik_t"] * 1000 / hod
    r["kg_h_31"] = v["kyslik_hoffman_t"]["hodnota"] * 1000 / hod
    r["krat_moxie"] = r["kg_h_25"] * 1000 / v["moxie"]["spicka_g_h"]
    r["krat_celkem"] = w["kyslik_t"] * 1e6 / v["moxie"]["celkem_g"]
    r["cryofill_kg"] = v["cryofill"]["kg_h"] * v["cryofill"]["hodin"]

    r["cekani_do_vzletu"] = d(m33["start"], m33["vzlet"])
    prit = w["kyslik_t"] / r["prace_dni"]
    r["ztraty"] = [{"procent": p, "k_odletu_t": zasoba(prit, p / 100, r["prace_dni"]),
                    "vzlet_bez_vyroby_t": zasoba(0, p / 100, r["cekani_do_vzletu"], w["kyslik_t"]),
                    "dorabeni_kg_h": w["kyslik_t"] * 1000 * p / 100 / 24} for p in v["ztraty_procent_den"]["hodnoty"]]
    n = v["vzlet_bez_kysliku_marsu"]
    r["nto_palivo_t"] = n["NTO_t"] + n["MMH_t"]
    r["nto_start_t"] = n["start_t"]
    r["nto_nad_limit_t"] = n["start_t"] - n["limit_pristani_t"]
    # the chain "ascent without people first": test 2031, ascent 2033, the crew's own cargo 2033, crew 2035
    r["zkouska_vzlet"] = m33["start"]
    r["prah_ztrat_procent"] = 100 * prit / w["kyslik_t"]
    r["druhy_naklad_dni"] = d(m33["prilet"], m35["start"])
    return r


def md(r):
    z = "\n".join(f"| {c(x['procent'], 2)} | {c(x['k_odletu_t'])} | {c(x['vzlet_bez_vyroby_t'])} | {c(x['dorabeni_kg_h'], 2)} |" for x in r["ztraty"])
    m = "\n".join(f"| {a} | {x['start']} | {x['prilet']} | {x['vzlet']} | {x['zeme']} |" for a, x in r["mise"].items())
    return f"""# Calculation for the appendix

Built by `skripty/raschet.py`, not edited by hand. Inputs and assumptions: `data/vstupy.json`. The window dates are taken from the earlier calculation `../mars-volne/`.

| Window | launch | arrival at Mars | ascent from Mars | Earth |
|---|---|---|---|---|
{m}

| Quantity | Value |
|---|---|
| flight of 2033: out / on Mars / back / total, days | {r['let_tam']} / {r['pobyt']} / {r['let_zpet']} / {r['celkem']} |
| dose, mSv (share of the 600 mSv limit) | {r['davka_mSv']:.0f} ({c(r['davka_podil'], 2)}) |
| velocity change for the ascent to an orbit with a period of 1 sol, m/s | {r['dv_celkem']} |
| share of propellant in the lift-off mass: Tsiolkovsky equation without staging / source P5 | {c(100 * r['podil_paliva_rovnice'])} % / {c(100 * r['podil_paliva_zdroj'])} % |
| to the surface if oxygen is made on Mars [5], t | {c(r['bez_kysliku_t'])} |
| to the surface if all the propellant is brought and the ascent is to a low orbit [5], t | {c(r['nizka_orbita_t'])} |
| from cargo arrival to crew launch, days; of which the plant operates | {r['mezi_priletem_a_startem']}; {r['prace_dni']} |
| output needed for 25 and 31 t, kg/h | {c(r['kg_h_25'], 2)} and {c(r['kg_h_31'], 2)} |
| how many times more than MOXIE's best hour | {r['krat_moxie']:.0f} |
| how many times 25 t exceeds all of MOXIE's oxygen | {r['krat_celkem']:.0f} |
| liquefied in the best CryoFILL run (48 h), kg | {r['cryofill_kg']:.0f} |
| from crew launch to the ascent from Mars, days | {r['cekani_do_vzletu']} |
| option without Martian oxygen: propellant / lift-off mass / above the landing limit of 25 t, t | {c(r['nto_palivo_t'])} / {c(r['nto_start_t'])} / {c(r['nto_nad_limit_t'])} |
| daily loss at which the plant only makes up for what 25 t loses, % | {c(r['prah_ztrat_procent'], 2)} |
| second batch of cargo: from arrival in 2033 to crew launch in 2035, days | {r['druhy_naklad_dni']} |

## Losses in storage (the share lost is an assumption)

| Loss of the reserve per day, % | accumulated by crew launch, t | would remain by the ascent out of 25 t without topping up, t | topping up needed to hold 25 t, kg/h |
|---|---|---|---|
{z}
"""


def kontrola(r):
    pril = (TU / "PRILOZHENIE.md").read_text(encoding="utf-8")
    lst = (TU / "LIST.md").read_text(encoding="utf-8")
    z = {x["procent"]: x for x in r["ztraty"]}
    cekat = {
        "flight time": (f"{r['celkem']} days", (pril, lst)), "stay": (f"{r['pobyt']} days", (pril,)),
        "dose": (f"{r['davka_mSv']:.0f} mSv", (pril, lst)), "wait": (f"{r['cekani_do_vzletu']} days", (pril, lst)),
        "plant operation": (f"{r['prace_dni']} days", (pril, lst)), "kg/h": (f"{c(r['kg_h_25'])} kg", (pril, lst)),
        "without oxygen": (f"{r['bez_kysliku_t']:.0f} t", (pril,)),
        "low orbit": (f"{c(r['nizka_orbita_t'])} t", (pril, lst)),
        "remainder 0.1%": (f"{r['ztraty'][2]['vzlet_bez_vyroby_t']:.0f} t", (pril, lst)),
        "accumulated 0.1%": (f"{r['ztraty'][2]['k_odletu_t']:.0f} t", (pril,)),
        "loss threshold": (f"{c(r['prah_ztrat_procent'])} %", (pril, lst)),
        "ratio": (f"{round(r['krat_moxie'], -1):.0f} times", (pril, lst)),
    }
    assert z[0.1]
    chyby = [f"{k}: missing \"{t}\"" for k, (t, ds) in cekat.items() for d in ds if t not in d.replace("\u00a0", " ")]
    klice = {l.split("\t")[0][1:] for l in (TU / "data/zdroje.tsv").read_text(encoding="utf-8").splitlines()[1:]}
    import re
    for d in (pril, lst):
        chyby += [f"source {k} is not described" for k in {n for g in re.findall(r"\[(\d+(?:, \d+)*)\](?!\()", d) for n in g.split(", ")} - klice]
    print("\n".join(chyby) or f"all right: {len(cekat)} numbers, {len(klice)} sources")
    return bool(chyby)


if __name__ == "__main__":
    r = spocti()
    if "--kontrola" in sys.argv:
        sys.exit(kontrola(r))
    (TU / "vystup/raschet.json").write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (TU / "vystup/RASCHET.md").write_text(md(r), encoding="utf-8")
    print(md(r))
