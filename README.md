# Minimum Wage Checker

Built by [VisionQuantech](https://visionquantech.com) — AI agents, apps & tools for small businesses.

Compares monthly pay with the verified notified minimum wage for the state, zone and skill. Only rates checked against the official notification they cite are in the table — any other state / zone / skill returns "rate not verified — check official notification", never a guessed number. **Checker only — verify the current notification before acting.**

## Run

```bash
python3 app.py            # http://localhost:8000
PORT=9001 python3 app.py  # custom port
```

Stdlib only. No keys, no sign-in, nothing uploaded.

## Tests

```bash
python3 test_sim.py    # engine tests, no server
python3 test_live.py   # live-server HTTP tests
```

## Verified rates (23 cells, verified 11 Nov 2026)

Rates are for Shops & Commercial Establishments unless stated; other scheduled employments have their own schedules in the same notifications. Daily rate = monthly / 26 unless the notification states a daily rate.

- **Maharashtra** (Shops & Est.), effective 1 Jul–31 Dec 2026, Labour Commissioner notification No. 7997 dated 5 Aug 2026, VDA Rs 4,134/month:
  Zone I — unskilled Rs 14,155 (basic 10,021), semi-skilled Rs 14,990 (basic 10,856), skilled Rs 15,766 (basic 11,632);
  Zone II — unskilled Rs 13,559 (basic 9,425), skilled Rs 15,170 (basic 11,036);
  Zone III — unskilled Rs 12,962 (basic 8,828), skilled Rs 14,574 (basic 10,440).
  Zone II / III semi-skilled NOT verified. Maharashtra HRA of 5% of (basic + VDA) is separately payable in establishments with 50+ employees — verify in the notification.
- **Delhi (NCT)**, all scheduled employments, effective 1 Apr 2025, Labour Department order F.No.(142)/02/MW/VII/Part file/211-241 dated 15 Apr 2025 (latest order on labour.delhi.gov.in as of 10 Nov 2026): unskilled Rs 18,456 (Rs 710/day), semi-skilled Rs 20,371, skilled Rs 22,411 (Rs 862/day). No zones. A forged Oct 2025 DA order is in circulation — ignore it.
- **Karnataka**, effective 22 May 2026, final notification No. KaE 411 LWA 2023 (Gazette 25 May 2026), VDA Rs 1,030.80; in force (HC declined interim relief 21 Sep 2026):
  Zone 1 — unskilled Rs 24,407.23, semi-skilled Rs 26,744.87, skilled Rs 29,316.27;
  Zone 2 — unskilled Rs 22,282.10;
  Zone 3 — unskilled Rs 20,350.16, skilled Rs 24,407.23.
  Other Zone 2/3 cells NOT verified. (Annexure-4 general rates; special industries have a separate higher table.)
- **Uttar Pradesh**, effective 1 Oct 2026 (verify at uplabour.gov.in):
  Category I (Gautam Buddh Nagar / Noida, Ghaziabad) — unskilled Rs 13,883.59, semi-skilled Rs 15,271.41, skilled Rs 17,106.39;
  Category III (all other districts) — unskilled Rs 12,530.
  Other UP cells NOT verified.
- **Central sphere** (central-government scheduled employments only — construction, loading/unloading, sweeping & cleaning, watch & ward, agriculture, certain mines), effective 1 Oct 2026, Labour Bureau VDA orders 30 Sep 2026 (File 6/1/2026-VDA): Area A unskilled Rs 840/day, Area B Rs 704/day, Area C Rs 565/day. Central-sphere rates do NOT apply to a private shop, office or factory — the state notification governs there.
- No national floor wage has been notified under the Code on Wages, 2019 as of Oct 2026.

## Not verified

Every other state / zone / skill (including Goa, Gujarat, Haryana, Tamil Nadu, Telangana, West Bengal, Bihar, Rajasthan, Madhya Pradesh and all unlisted cells above) returns "rate not verified — check the official notification". Rates were taken from summaries that cite the official notification number and date; the .gov.in pages themselves could not be fetched directly in this build, so each rate carries its notification reference for direct checking.

Sources (11 Nov 2026): Office of the Labour Commissioner, Maharashtra, notification No. 7997 dated 5 Aug 2026; Labour Department, GNCTD, current minimum-wage orders at labour.delhi.gov.in/labour/current-minimum-wage-rate; Karnataka notification No. KaE 411 LWA 2023 dated 22 May 2026; UP Labour Department Oct 2026 VDA revision (uplabour.gov.in); Labour Bureau VDA orders 30 Sep 2026; Code on Wages, 2019 (in force 21 Nov 2025).