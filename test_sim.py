#!/usr/bin/env python3
"""Sim tests for minimum-wage-checker (no server, no LLM).

Run: python3 test_sim.py
"""
import sys

import mw_engine

PASSED = 0
FAILED = []


def check(name, cond, extra=""):
    global PASSED
    if cond:
        PASSED += 1
    else:
        FAILED.append("%s %s" % (name, extra))


def main():
    # (a) Maharashtra Zone I unskilled 14,155; pay 14,000 -> shortfall 155
    r = mw_engine.build(mw_engine.parse_inputs(
        {"state": "maharashtra", "zone": "zone_i",
         "skill": "unskilled", "monthly_pay": 14000}))
    check("a: below", r["status"] == "below_minimum", str(r["status"]))
    check("a: minimum 14155", r["minimum_monthly"] == 14155, str(r))
    check("a: shortfall 155", r["shortfall"] == 155, str(r))
    check("a: daily 544.42", r["minimum_daily"] == 544.42,
          str(r["minimum_daily"]))
    # (b) same, pay 15,000 -> compliant
    r = mw_engine.build(mw_engine.parse_inputs(
        {"state": "maharashtra", "zone": "zone_i",
         "skill": "unskilled", "monthly_pay": 15000}))
    check("b: compliant", r["status"] == "compliant", str(r["status"]))
    check("b: shortfall 0", r["shortfall"] == 0)
    # (c) Maharashtra Zone I skilled 15,766
    r = mw_engine.build(mw_engine.parse_inputs(
        {"state": "maharashtra", "zone": "zone_i",
         "skill": "skilled", "monthly_pay": 15766}))
    check("c: skilled 15766 compliant",
          r["status"] == "compliant" and r["minimum_monthly"] == 15766,
          str(r))
    # (d) Maharashtra Zone II semi-skilled NOT verified
    r = mw_engine.build(mw_engine.parse_inputs(
        {"state": "maharashtra", "zone": "zone_ii",
         "skill": "semi-skilled", "monthly_pay": 15000}))
    check("d: MH Z2 semi not verified",
          r["status"] == "not_verified", str(r["status"]))
    check("d: verdict says not verified",
          "not verified" in r["verdict"].lower())
    # (e) Delhi skilled 22,411; pay 22,000 -> shortfall 411
    r = mw_engine.build(mw_engine.parse_inputs(
        {"state": "delhi", "zone": "all", "skill": "skilled",
         "monthly_pay": 22000}))
    check("e: Delhi skilled 22411", r["minimum_monthly"] == 22411, str(r))
    check("e: shortfall 411", r["shortfall"] == 411, str(r))
    check("e: daily 862", r["minimum_daily"] == 862, str(r))
    # (f) Karnataka Zone 1 unskilled 24,407.23; pay 24,000
    r = mw_engine.build(mw_engine.parse_inputs(
        {"state": "karnataka", "zone": "zone_1",
         "skill": "unskilled", "monthly_pay": 24000}))
    check("f: Karnataka 24407.23",
          r["minimum_monthly"] == 24407.23, str(r))
    check("f: shortfall 407.23",
          abs(r["shortfall"] - 407.23) < 0.01, str(r["shortfall"]))
    # (g) UP Category I unskilled 13,883.59
    r = mw_engine.build(mw_engine.parse_inputs(
        {"state": "uttar_pradesh", "zone": "category_i",
         "skill": "unskilled", "monthly_pay": 13883.59}))
    check("g: UP Cat I compliant",
          r["status"] == "compliant"
          and r["minimum_monthly"] == 13883.59, str(r))
    # (h) unverified state -> not_verified, never a guessed number
    r = mw_engine.build(mw_engine.parse_inputs(
        {"state": "goa", "zone": "zone_i", "skill": "unskilled",
         "monthly_pay": 15000}))
    check("h: Goa not verified", r["status"] == "not_verified"
          and r["minimum_monthly"] is None, str(r))
    # (i) central sphere Area A unskilled Rs 840/day -> 21,840/month
    r = mw_engine.build(mw_engine.parse_inputs(
        {"state": "central_sphere", "zone": "area_a",
         "skill": "unskilled", "monthly_pay": 21840}))
    check("i: central A 21840",
          r["minimum_monthly"] == 21840 and r["status"] == "compliant",
          str(r))
    # (j) verified table has 23 cells
    check("j: verified table 23 cells",
          len(mw_engine.verified_table()) == 23,
          str(len(mw_engine.verified_table())))
    # validation
    for bad, why in [
            ({"state": "maharashtra", "zone": "zone_i", "skill": "expert",
              "monthly_pay": 15000}, "bad skill"),
            ({"state": "maharashtra", "zone": "zone_i",
              "skill": "unskilled", "monthly_pay": -5}, "negative pay"),
            ({"state": "", "zone": "zone_i", "skill": "unskilled",
              "monthly_pay": 15000}, "empty state"),
            ("not a dict", "non-dict payload"),
    ]:
        try:
            mw_engine.parse_inputs(bad)
            check("reject: " + why, False, "no ValueError")
        except ValueError:
            check("reject: " + why, True)
    # export renders
    r = mw_engine.build(mw_engine.parse_inputs(
        {"state": "maharashtra", "zone": "zone_i",
         "skill": "unskilled", "monthly_pay": 14000}))
    md = mw_engine.export_text(r, "md")
    check("export md has 14,155.00", "14,155.00" in md, md[:300])
    check("export md lists verified rates", "Karnataka" in md)
    txt = mw_engine.export_text(r, "txt")
    check("export txt has shortfall", "155.00" in txt)

    print("%d passed, %d failed" % (PASSED, len(FAILED)))
    for f in FAILED:
        print("FAIL:", f)
    return 1 if FAILED else 0


if __name__ == "__main__":
    sys.exit(main())
