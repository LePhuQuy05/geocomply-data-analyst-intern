# Appendix — Part 1 verdicts, data-quality notes and link evidence

The main write-up keeps the argument short; this appendix contains the full
row-by-row table. Confidence is my confidence in the stated verdict. For the
one “can’t tell” row, it is my confidence that the evidence is insufficient to
choose fraud or legit.

## A1. Verdict table (21 transactions)

| # | Customer | Time (GMT+7) | Amount (VND) | Vendor | Verdict (confidence) | Strongest evidence | Data-quality / limitation |
|---|---|---|---:|---|---|---|---|
| 1 | Thao | 02 Sep 18:43 | 1,000,000 | Tiki | **Legit (99%)** | Usual device F4:5C:89:A3:03:A7; home area; VN IP; ordinary amount | None |
| 2 | Thao | 05 Sep 20:40 | 2,000,000 | Apple | **Fraud (95%)** | A8:20:66:58:8D:41 is new for Thao; US IP vs VN GPS (Rule A); A8 later appears on Lan’s account (#17–20) and on Thao #8 | GPS is Hai Phong, not HCMC; plausible domestic travel on its own, so the later cross-account use is what makes this strong |
| 3 | Thao | 06 Sep 05:26 | 3,000,000 | Microsoft | **Fraud (97%)** | GPS at White House, IP in Hong Kong; 1,524 km/h from Hai Phong in 8.8 h; new device BC:3D:85:22:19:BC; reused on #10 | IP 13.32.32.0 is syntactically valid (AWS/CloudFront) although .0 is unusual; not counted as a data error |
| 4 | Thao | 10 Sep 08:06 | 3,000,000 | Nike | **Fraud (90%)** | New device D0:77:14:9C:77:24; GPS Ukraine vs US IP (Rule A); high amount; no travel note | Exact IP 173.166.164.121 also appears on Minh #15 (weak link; see A3); valid Ukraine coordinates could be spoofed |
| 5 | Thao | 15 Sep 22:40 | 3,000,000 | Amazon | **Fraud (75%)** | New UUID device; 3M “first Amazon” purchase; GPS at White House; IP in the 156.33.x US Senate range used by other suspicious rows | Rule A and Rule B both miss it; no shared device/IP exact match; weaker than #2/#3/#8/#10. Could be a device-rotating fraudster, or a less likely legitimate new-device purchase |
| 6 | Thao | 16 Sep 21:15 | 3,200,000 | Adidas | **Fraud (80%)** | New MAC device 00:9D:6B:0D:03:0C; high amount on a compromised account; US IP | Valid-range coordinates fall in the South Pacific Ocean; location is unreliable (spoof or data error); verdict does not rest on the ocean point |
| 7 | Thao | 18 Sep 23:40 | 3,500,000 | Chanel | **Fraud (80%)** | New UUID device; high-value luxury purchase; US IP; account already showing takeover pattern | Latitude −92.253425 is invalid (outside −90..90); location cannot be used. Error does not change the verdict because device/amount/context remain |
| 8 | Thao | 19 Sep 20:42 | 2,000,000 | Lazada | **Fraud (99%)** | Same A8 device as Lan #17–20 and Thao #2; runs inside Lan’s 20:31–20:50 card-testing/Apple window; DC GPS; US Senate DC IP | None. This is the transaction that most tightly joins the Thao and Lan cases |
| 9 | Thao | 20 Sep 09:58 | 5,000,000 | Puma | **Can’t tell (65%)** | New UUID device; 5M at home-area GPS; no shared device/card-testing link; Rule A cannot be evaluated | IP 156.33.341.9 is invalid (octet 341). Could be a typo for a valid US 156.33.34.19 address, but I do not silently repair it. The 1,091 km/h flag from #8 may be an artefact of #8’s fraudulent DC location. Needs IP repair and customer/vendor confirmation |
| 10 | Thao | 25 Sep 03:56 | 2,500,000 | Google | **Fraud (95%)** | Same BC device as #3; GPS Melbourne vs US IP (Rule A); 03:56; high amount | Rule B misses #10 because the device is not new (reused from #3) and the amount is below 3× the prior average; BC reuse is strong evidence |
| 11 | Minh | 03 Sep 09:10 | 350,000 | Grab | **Legit (99%)** | Usual device 3C:22:FB:10:4A:91; home area; VN IP; ordinary amount | IP city geolocates to Đồng Hới (central VN) rather than HCMC; country matches, so not a fraud signal |
| 12 | Minh | 03 Sep 21:05 | 1,800,000 | Changi Duty Free | **Legit (95%)** | Usual device; Singapore GPS and SG IP; travel context; duty-free purchase | None |
| 13 | Minh | 04 Sep 07:30 | 4,500,000 | Agoda | **Legit (90%)** | Usual device; Tokyo GPS; travel context; hotel booking; SG IP is consistent with a company VPN | Rule A flags it; this is the expected VPN/travel false positive, not evidence of fraud |
| 14 | Minh | 09 Sep 22:15 | 600,000 | Shopee | **Legit (97%)** | Usual device; home area; VN IP; ordinary amount | None |
| 15 | Minh | 12 Sep 23:50 | 260,000 | Netflix | **Legit (85%)** | Usual device; home area; small recurring-type purchase; US IP explained by company VPN | Rule A flags it; exact IP also used on Thao #4. The Sep 12 freeze is temporally consistent with this transaction, though the alert trigger is not in the data. If the VPN explanation were false, this row would warrant review |
| 16 | Lan | 07 Sep 12:20 | 85,000 | Circle K | **Legit (99%)** | Usual device D8:BB:2C:71:0E:5A; Hanoi; VN IP; small amount | None |
| 17 | Lan | 19 Sep 20:31 | 10,000 | Steam | **Fraud (95%)** | New A8 device for Lan; DC GPS; US Senate DC IP; first of three micro-purchases before #20; A8 is also Thao’s device | Lan did not dispute this row; the pattern, not her report, is the evidence |
| 18 | Lan | 19 Sep 20:33 | 10,000 | Steam | **Fraud (95%)** | Same A8, DC GPS, same IP as #17; card-testing burst; cross-account device | Same |
| 19 | Lan | 19 Sep 20:36 | 20,000 | Steam | **Fraud (95%)** | Same A8, DC GPS, same IP as #17–18; card-testing burst; cross-account device | Same |
| 20 | Lan | 19 Sep 20:50 | 4,800,000 | Apple | **Fraud (99%)** | A8 device; card-testing #17–19 immediately before; cross-account with Thao #2/#8; high-value Apple purchase; Lan disputed it | Not “never seen on any account”: A8 has six transactions on two customers. Real local time is 09:50 EDT, not 20:50; IP is 156.33.242.12, not .242.9 |
| 21 | Lan | 20 Sep 08:15 | 55,000 | Highlands Coffee | **Legit (98%)** | Usual device D8; Hanoi; VN IP; small amount; normal next-morning purchase | 1,169 km/h flag from #20 is an artefact: #20’s DC location is the fraudulent one, not this purchase. A naive velocity rule would victimise Lan again |

Counts: **12 fraud, 8 legit, 1 can’t tell**. Frauds: Thao #2–8 and #10; Lan #17–20.

## A2. Data errors vs fraud signals

| Row | Value | Finding | Treatment | Does it change the verdict? |
|---|---|---|---|---|
| 7 | latitude `-92.253425` | Hard error: outside valid latitude range | Flagged; excluded from travel calculation | No: #7 remains fraud on new device, high amount, US IP and account pattern; confidence is lower than for rows with valid location |
| 9 | IP `156.33.341.9` | Hard error: third octet 341 > 255 | Flagged; IP not geolocated; Rule A not evaluable | Yes: with a valid IP, #9 would be easier to classify; with the IP unusable, the remaining evidence is balanced, so **can’t tell** |
| 6 | `(-30.418506, -131.569966)` | Valid range but open South Pacific Ocean; not a plausible purchase location | Flagged as unreliable location, not automatically as fraud | No: fraud rests on new device, high amount, US IP and account context, not the ocean point |
| 7 | `(-92.253425, -12.5684220)` | Invalid latitude; location unusable | Flagged; excluded from travel and location evidence | Same as above |
| 3 | IP `13.32.32.0` | Valid IPv4 in AWS/CloudFront anycast space; ends in `.0` (unusual host); databases disagree on country (this snapshot says HK) | Noted; not a hard error; Rule A country comparison on #3 is unstable | No: #3 remains fraud on speed, new device, DC coordinates and BC reuse, not on IP country |
| 11 | IP city Đồng Hới vs GPS HCMC | City-level IP geolocation discrepancy; country matches | Not a data error; IP geolocation is approximate | No |
| 13, 15 | IP country SG/US vs GPS JP/VN | Expected with travel and a company VPN | Not a data error | No; they are the Rule A false positives |
| 3, 5, 8, 17–20 | Coordinates at/near the White House | Valid coordinates, but implausible as physical purchases for these customers | Treated as a weak/medium pattern (possible spoof preset or placeholder), not proof | No verdict rests on coordinates alone; it supports the cluster theory |
| 20 (AI summary) | `156.33.242.9` | Wrong IP cited for #20; the table has `.242.12` | Reasoning error, not source-data error | Reject the claim; the correct IP still geolocates to DC |

IP/geo references are documented snapshots in `data/ip_intel.csv` and
`data/location_reference.csv` (checked 2026-12-18; ipinfo.io, ARIN RDAP,
BigDataCloud). IP ownership and geolocation are approximate and may differ from
September 2020; they are supporting signals, never sole proof. ARIN RDAP lists
`156.33.0.0/16` under the United States Senate (AS3495), which is public
registry ownership — not evidence that the Senate is involved in the fraud, nor
that the address is a “known VPN”.

## A3. Links ranked

| Link | Transactions (customers) | Rank | Reasoning |
|---|---|---|---|
| Shared device A8:20:66:58:8D:41 | #2, #8 (Thao); #17–20 (Lan) | **Strong** | Six transactions, two unrelated customers, same device; #8 and Lan’s burst overlap within 19 minutes on 19 Sep; card-testing followed by Apple on Lan; cross-account device is the cleanest identity-like link in the data |
| Shared device BC:3D:85:22:19:BC | #3, #10 (Thao) | **Strong (within Thao)** | Same device two weeks apart; both locations are inconsistent with the previous transactions (DC/HK, Melbourne/US); does not connect customers by itself |
| White House coordinates | #3, #5, #8 (Thao); #17–20 (Lan) | **Medium** | Seven transactions cluster within a short walk of the White House; suggests a common spoof preset or data placeholder, but GPS is spoofable and the cluster may be synthetic; not identity proof |
| 156.33.0.0/16 (AS3495 US Senate) | #2, #5, #8, #10, #17–20 | **Medium–weak** | Shared network/ASN across the suspicious cluster; could be a proxy egress or dataset artefact; IP infrastructure is not an actor identifier |
| Exact IP 173.166.164.121 | #4 (Thao), #15 (Minh) | **Weak** | Usually an exact shared IP is notable, but #15 is on Minh’s usual device at home and is plausibly his company VPN; shared NAT/proxy can also explain it. If the VPN claim is false, re-open #15 and upgrade this link |
| 173.166.x Comcast IPs | #4, #6 (Thao), #15 (Minh) | **Weak** | Same ISP/region, different IPs; not enough to link |
| Card-testing timing | #17–19 → #20 | **Strong** | Three tiny Steam purchases in five minutes, then a 4.8M Apple purchase 14 minutes later, same customer/device; classic card-testing pattern |
| Same amount / same vendor | several | **Not evidence** | 3M appears repeatedly; amounts alone do not identify a common actor |

**Are the three cases related?** The data supports a strong **Thao–Lan** link via
A8 (plus the shared DC coordinate/IP cluster). Minh is not clearly linked: the
only exact connection is the weak IP shared with Thao #4, and his own behaviour
(usual device throughout, travel, VPN, no complaint) is consistent with a false
positive. I would investigate Thao and Lan as one ring/device compromise, and
treat Minh as a separate rule-A review, not as a third member of the ring.

**Was the bank right to freeze Minh?** Right to flag and verify, wrong to freeze
on this evidence. Rule A flags #13 (Tokyo GPS, SG VPN IP) and #15 (HCMC GPS, US
VPN IP); both are on his usual device and fit his known travel/VPN pattern. The
bank should have used step-up verification/contact rather than treating a
country mismatch as fraud. Operationally, a temporary hold pending verification
is understandable; a freeze based solely on Rule A is a false positive that
punishes a legitimate customer.
