#!/usr/bin/env python3
"""Minimum Wage Checker — MY_apps #117.

Rates below are ONLY the cells verified 11 Nov 2026 against the
official notification they cite (see README for the full source list).
Every other state / zone / skill cell returns "not verified" — the
tool never guesses a rate. Rates are for Shops & Commercial
Establishments unless stated; other scheduled employments have their
own schedules in the same notifications. Daily rate = monthly / 26
unless the notification itself states a daily rate.

Verified cells (monthly, Rs):
- Maharashtra, Shops & Est., eff. 1 Jul–31 Dec 2026, Labour
  Commissioner notification No. 7997 dated 5 Aug 2026, VDA Rs 4,134:
  Zone I unskilled 14,155 (basic 10,021), semi-skilled 14,990
  (basic 10,856), skilled 15,766 (basic 11,632); Zone II unskilled
  13,559 (basic 9,425), skilled 15,170 (basic 11,036); Zone III
  unskilled 12,962 (basic 8,828), skilled 14,574 (basic 10,440).
  Zone II / III semi-skilled NOT verified.
- Delhi (NCT), all scheduled employments, eff. 1 Apr 2025, Labour
  Dept order F.No.(142)/02/MW/VII/Part file/211-241 dated 15 Apr
  2025 (latest order on labour.delhi.gov.in as of 10 Nov 2026;
  a forged Oct 2025 DA order is in circulation — ignore it):
  unskilled 18,456 (Rs 710/day), semi-skilled 20,371, skilled
  22,411 (Rs 862/day). No zones.
- Karnataka, eff. 22 May 2026, final notification No. KaE 411 LWA
  2023 (Gazette 25 May 2026), VDA Rs 1,030.80; in force (HC declined
  interim relief 21 Sep 2026): Zone 1 unskilled 24,407.23
  (basic 23,376.43), semi-skilled 26,744.87, skilled 29,316.27;
  Zone 2 unskilled 22,282.10; Zone 3 unskilled 20,350.16, skilled
  24,407.23. Other Zone 2/3 cells NOT verified.
- Uttar Pradesh, eff. 1 Oct 2026 (verify at uplabour.gov.in):
  Category I (Gautam Buddh Nagar / Ghaziabad) unskilled 13,883.59,
  semi-skilled 15,271.41, skilled 17,106.39; Category III unskilled
  12,530. Other UP cells NOT verified.
- Central sphere, eff. 1 Oct 2026, Labour Bureau VDA orders
  30 Sep 2026 (File 6/1/2026-VDA), construction / scheduled
  employments: Area A unskilled Rs 840/day, Area B Rs 704/day,
  Area C Rs 565/day. Central-sphere rates do NOT apply to a private
  shop/office/factory — the state notification governs there.
- No national floor wage has been notified under the Code on Wages,
  2019 as of Oct 2026.

The Code on Wages, 2019 and the Code on Social Security, 2020 are in
force from 21 Nov 2025; state rules/notifications continue during
the transition.
"""

# state -> zone -> skill -> {monthly, basic, vda, effective, source}
RATES = {
    "maharashtra": {
        "label": "Maharashtra",
        "employment": "Shops & Commercial Establishments",
        "zones": {
            "zone_i": {
                "label": "Zone I (Mumbai/MMR, Pune, Nagpur, Thane — municipal corporations / industrial areas)",
                "skills": {
                    "unskilled": {"monthly": 14155.0, "basic": 10021.0, "vda": 4134.0},
                    "semi_skilled": {"monthly": 14990.0, "basic": 10856.0, "vda": 4134.0},
                    "skilled": {"monthly": 15766.0, "basic": 11632.0, "vda": 4134.0},
                },
            },
            "zone_ii": {
                "label": "Zone II (municipal councils / smaller towns)",
                "skills": {
                    "unskilled": {"monthly": 13559.0, "basic": 9425.0, "vda": 4134.0},
                    "skilled": {"monthly": 15170.0, "basic": 11036.0, "vda": 4134.0},
                },
            },
            "zone_iii": {
                "label": "Zone III (all other areas)",
                "skills": {
                    "unskilled": {"monthly": 12962.0, "basic": 8828.0, "vda": 4134.0},
                    "skilled": {"monthly": 14574.0, "basic": 10440.0, "vda": 4134.0},
                },
            },
        },
        "effective": "1 Jul 2026 – 31 Dec 2026",
        "source": "Office of the Labour Commissioner, Maharashtra — notification No. 7997 dated 5 Aug 2026 (special allowance / VDA Rs 4,134/month). Next VDA due 1 Jan 2027.",
    },
    "delhi": {
        "label": "Delhi (NCT)",
        "employment": "All scheduled employments (no zones)",
        "zones": {
            "all": {
                "label": "All areas (no zones in Delhi)",
                "skills": {
                    "unskilled": {"monthly": 18456.0, "basic": 18066.0, "vda": 390.0, "daily": 710.0},
                    "semi_skilled": {"monthly": 20371.0, "basic": 19929.0, "vda": 442.0},
                    "skilled": {"monthly": 22411.0, "basic": 21917.0, "vda": 494.0, "daily": 862.0},
                },
            },
        },
        "effective": "1 Apr 2025 (latest order as of 10 Nov 2026)",
        "source": "Labour Department, GNCTD — order F.No.(142)/02/MW/VII/Part file/211-241 dated 15 Apr 2025, listed at labour.delhi.gov.in/labour/current-minimum-wage-rate. A forged Oct 2025 DA order is in circulation; ignore it.",
    },
    "karnataka": {
        "label": "Karnataka",
        "employment": "Shops & Commercial Establishments (Annexure-4 general rates; special industries have a separate higher table)",
        "zones": {
            "zone_1": {
                "label": "Zone 1 (Greater Bengaluru Authority areas)",
                "skills": {
                    "unskilled": {"monthly": 24407.23, "basic": 23376.43, "vda": 1030.80},
                    "semi_skilled": {"monthly": 26744.87, "basic": 25714.07, "vda": 1030.80},
                    "skilled": {"monthly": 29316.27, "basic": 28285.47, "vda": 1030.80},
                },
            },
            "zone_2": {
                "label": "Zone 2",
                "skills": {
                    "unskilled": {"monthly": 22282.10, "basic": 21251.30, "vda": 1030.80},
                },
            },
            "zone_3": {
                "label": "Zone 3 (all other areas)",
                "skills": {
                    "unskilled": {"monthly": 20350.16, "basic": 19319.36, "vda": 1030.80},
                    "skilled": {"monthly": 24407.23, "basic": 23376.43, "vda": 1030.80},
                },
            },
        },
        "effective": "22 May 2026",
        "source": "Karnataka final notification No. KaE 411 LWA 2023 dated 22 May 2026 (Karnataka Gazette, 25 May 2026), 81 scheduled employments. Employers' challenge pending in Karnataka HC; interim relief declined 21 Sep 2026, so the notification is in force.",
    },
    "uttar_pradesh": {
        "label": "Uttar Pradesh",
        "employment": "Scheduled employments (verify the schedule for your employment)",
        "zones": {
            "category_i": {
                "label": "Category I (Gautam Buddh Nagar / Noida, Ghaziabad)",
                "skills": {
                    "unskilled": {"monthly": 13883.59, "basic": None, "vda": None},
                    "semi_skilled": {"monthly": 15271.41, "basic": None, "vda": None},
                    "skilled": {"monthly": 17106.39, "basic": None, "vda": None},
                },
            },
            "category_iii": {
                "label": "Category III (all other districts)",
                "skills": {
                    "unskilled": {"monthly": 12530.0, "basic": None, "vda": None},
                },
            },
        },
        "effective": "1 Oct 2026",
        "source": "UP Labour Department order (Oct 2026 VDA revision) — figures as summarised from the notification; VERIFY at uplabour.gov.in before use.",
    },
    "central_sphere": {
        "label": "Central sphere (central-government scheduled employments only)",
        "employment": "Construction, loading/unloading, sweeping & cleaning, watch & ward, agriculture, certain mines",
        "zones": {
            "area_a": {
                "label": "Area A (metros incl. Delhi, Greater Mumbai, Kolkata, Chennai, Bengaluru, Hyderabad)",
                "skills": {"unskilled": {"monthly": 21840.0, "basic": None, "vda": None, "daily": 840.0}},
            },
            "area_b": {
                "label": "Area B",
                "skills": {"unskilled": {"monthly": 18304.0, "basic": None, "vda": None, "daily": 704.0}},
            },
            "area_c": {
                "label": "Area C",
                "skills": {"unskilled": {"monthly": 14690.0, "basic": None, "vda": None, "daily": 565.0}},
            },
        },
        "effective": "1 Oct 2026",
        "source": "Labour Bureau VDA orders dated 30 Sep 2026 (File No. 6/1/2026-VDA). Central-sphere rates do NOT apply to a private shop, office or factory — the state notification governs there.",
    },
}

STATES = sorted(RATES.keys())
SKILLS = ("unskilled", "semi_skilled", "skilled")


def _num(value, field, minimum=None, maximum=None):
    try:
        n = float(value)
    except (TypeError, ValueError):
        raise ValueError("%s must be a number" % field)
    if n != n or n in (float("inf"), float("-inf")):
        raise ValueError("%s must be a finite number" % field)
    if minimum is not None and n < minimum:
        raise ValueError("%s must be >= %s" % (field, minimum))
    if maximum is not None and n > maximum:
        raise ValueError("%s must be <= %s" % (field, maximum))
    return n


def _norm(value, field):
    s = str(value or "").strip().lower().replace(" ", "_").replace("-", "_")
    if not s:
        raise ValueError("%s is required" % field)
    return s


def parse_inputs(payload):
    if not isinstance(payload, dict):
        raise ValueError("payload must be an object")
    state = _norm(payload.get("state"), "state")
    zone = _norm(payload.get("zone"), "zone")
    skill = _norm(payload.get("skill"), "skill")
    if skill not in SKILLS:
        raise ValueError("skill must be one of %s" % ", ".join(SKILLS))
    pay = _num(payload.get("monthly_pay"), "monthly_pay", minimum=0,
               maximum=10000000)
    return {"state": state, "zone": zone, "skill": skill,
            "monthly_pay": pay}


def lookup(state, zone, skill):
    """Return (rate_dict, state_entry) or (None, state_entry_or_None)."""
    entry = RATES.get(state)
    if entry is None:
        return None, None
    z = entry["zones"].get(zone)
    if z is None:
        return None, entry
    rate = z["skills"].get(skill)
    return rate, entry


def verified_table():
    out = []
    for key in STATES:
        e = RATES[key]
        for zkey, z in e["zones"].items():
            for skill, r in z["skills"].items():
                out.append({"state": e["label"], "zone": z["label"],
                            "skill": skill.replace("_", "-"), "monthly": r["monthly"],
                            "effective": e["effective"]})
    return out


def build(inp):
    rate, entry = lookup(inp["state"], inp["zone"], inp["skill"])
    pay = inp["monthly_pay"]
    state_label = entry["label"] if entry else inp["state"].replace("_", " ").title()
    if rate is None:
        return {
            "title": "Minimum wage — %s, %s, %s: rate NOT verified"
                     % (state_label, inp["zone"].replace("_", " "),
                        inp["skill"].replace("_", "-")),
            "inputs": inp,
            "status": "not_verified",
            "minimum_monthly": None,
            "verdict": "Rate not verified — check the official "
                       "notification before paying or deciding. This "
                       "state / zone / skill cell is not in the verified "
                       "table (see README). Do not use a guessed rate.",
            "shortfall": None,
            "effective": None,
            "source": None,
            "verified_rates": verified_table(),
            "footnotes": [
                "Only the rates in the verified table were checked "
                "against the official notification they cite.",
                "Rates differ by scheduled employment and zone — confirm "
                "the applicable employment and zone in the notification.",
                "No national floor wage has been notified under the Code "
                "on Wages, 2019 as of Oct 2026.",
                "Estimate / checker only — not legal advice.",
            ],
        }
    minimum = rate["monthly"]
    daily = rate.get("daily") or round(minimum / 26.0, 2)
    compliant = pay >= minimum
    shortfall = 0.0 if compliant else round(minimum - pay, 2)
    return {
        "title": "Minimum wage — %s, %s, %s: Rs %s/month"
                 % (entry["label"], inp["zone"].replace("_", " "),
                    inp["skill"].replace("_", "-"), _inr(minimum)),
        "inputs": inp,
        "status": "compliant" if compliant else "below_minimum",
        "minimum_monthly": minimum,
        "minimum_daily": daily,
        "basic": rate.get("basic"),
        "vda": rate.get("vda"),
        "employment": entry["employment"],
        "verdict": (
            "COMPLIANT: Rs %s/month is at or above the verified minimum "
            "of Rs %s/month." % (_inr(pay), _inr(minimum))
            if compliant else
            "BELOW MINIMUM: Rs %s/month is Rs %s/month BELOW the verified "
            "minimum of Rs %s/month. Paying below the notified minimum "
            "wage is an offence under minimum-wage law."
            % (_inr(pay), _inr(shortfall), _inr(minimum))),
        "shortfall": shortfall,
        "effective": entry["effective"],
        "source": entry["source"],
        "verified_rates": verified_table(),
        "breakdown": [
            "Verified minimum (%s, %s): Rs %s/month (Rs %s/day)"
            % (entry["label"], inp["skill"].replace("_", "-"), _inr(minimum), _inr(daily)),
            "Pay entered: Rs %s/month" % _inr(pay),
            ("Shortfall: Rs %s/month" % _inr(shortfall)
             if not compliant else "Shortfall: none"),
            "Effective: %s" % entry["effective"],
            "Source: %s" % entry["source"],
        ],
        "footnotes": [
            "Rates are for the scheduled employment stated; other "
            "scheduled employments have their own schedules.",
            "Maharashtra: HRA of 5% of (basic + VDA) is separately "
            "payable in establishments with 50+ employees — verify in "
            "the notification.",
            "No national floor wage has been notified under the Code on "
            "Wages, 2019 as of Oct 2026.",
            "Checker only — not legal advice. Verify the current "
            "notification before acting.",
        ],
    }


def _inr(n):
    return "{:,.2f}".format(n)


def export_text(result, fmt):
    lines = []
    if fmt == "md":
        lines.append("# " + result["title"])
        lines.append("")
        lines.append("**Status:** %s" % result["status"])
        if result["minimum_monthly"] is not None:
            lines.append("**Verified minimum:** Rs %s/month (Rs %s/day)"
                         % (_inr(result["minimum_monthly"]),
                            _inr(result["minimum_daily"])))
            lines.append("**Pay entered:** Rs %s/month"
                         % _inr(result["inputs"]["monthly_pay"]))
            lines.append("**Shortfall:** Rs %s"
                         % _inr(result["shortfall"]))
            lines.append("**Effective:** %s" % result["effective"])
            lines.append("**Source:** %s" % result["source"])
        lines.append("")
        lines.append(result["verdict"])
        lines.append("")
        lines.append("## Verified rates table")
        for r in result["verified_rates"]:
            lines.append("- %s — %s — %s: Rs %s/month (eff. %s)"
                         % (r["state"], r["zone"], r["skill"],
                            _inr(r["monthly"]), r["effective"]))
        lines.append("")
        lines.append("## Notes")
        for f in result["footnotes"]:
            lines.append("- " + f)
    else:
        lines.append(result["title"])
        lines.append("Status: %s" % result["status"])
        if result["minimum_monthly"] is not None:
            lines.append("Verified minimum: Rs %s/month (Rs %s/day)"
                         % (_inr(result["minimum_monthly"]),
                            _inr(result["minimum_daily"])))
            lines.append("Pay entered: Rs %s/month"
                         % _inr(result["inputs"]["monthly_pay"]))
            lines.append("Shortfall: Rs %s" % _inr(result["shortfall"]))
            lines.append("Effective: %s" % result["effective"])
            lines.append("Source: %s" % result["source"])
        lines.append("")
        lines.append(result["verdict"])
        lines.append("")
        for r in result["verified_rates"]:
            lines.append("- %s — %s — %s: Rs %s/month (eff. %s)"
                         % (r["state"], r["zone"], r["skill"],
                            _inr(r["monthly"]), r["effective"]))
        lines.append("")
        for f in result["footnotes"]:
            lines.append("- " + f)
    return "\n".join(lines) + "\n"
