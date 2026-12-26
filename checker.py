#!/usr/bin/env python3
"""Antigravity Mobile App - Eligibility Checker (AI with Hasnain, video #25).

Rules encoded from Google's launch/docs as reported 21-23 Dec 2026:
  - Android 14+ or iOS/iPadOS 26+
  - Age 18+
  - Pakistan is supported; EEA, UK and Switzerland are NOT (mobile app)
  - Remote Agents: all personal plans incl. Free (weekly quota, not unlimited)
  - Remote Control: needs your own computer running Antigravity desktop/CLI

Usage:
  python3 checker.py            # interactive questions
  python3 checker.py --demo     # non-interactive sample cases (used in video)
No installs, no API key, no internet needed.
"""
import sys

BLOCKED = {"eea", "uk", "united kingdom", "switzerland", "germany", "france",
           "spain", "italy", "netherlands", "ireland", "poland", "sweden"}

def check(platform, version, age, country, plan):
    reasons = []
    ok = True
    if platform == "android" and version < 14:
        ok = False
        reasons.append(f"Android {version} purana hai - Android 14 ya naya chahiye.")
    if platform == "ios" and version < 26:
        ok = False
        reasons.append(f"iOS {version} purana hai - iOS 26 ya naya chahiye.")
    if age < 18:
        ok = False
        reasons.append("Age 18 se kam hai - app 18 plus ke liye hai.")
    if country.strip().lower() in BLOCKED:
        ok = False
        reasons.append(f"{country} me mobile app abhi nahi hai (EEA, UK, Switzerland excluded).")
    if not ok:
        return False, reasons, None
    if country.strip().lower() == "pakistan":
        reasons.append("Pakistan supported hai - personal Google account se chalega.")
    else:
        reasons.append(f"{country}: apne account me supported country check kar lo.")
    mode = "Remote Agents (cloud) + Remote Control (apna computer)"
    if plan.strip().lower() == "free":
        reasons.append("Free plan: Remote Agents chalega, lekin WEEKLY QUOTA hai - unlimited nahi.")
        reasons.append("Settings > Usage me apna quota check karo.")
    else:
        reasons.append(f"{plan} plan: zyada quota, takreeban 5 ghante me refresh (weekly cap ke andar).")
    reasons.append("Safety: Settings > Permissions > Remote ko Request Review par rakho, Turbo par nahi.")
    return True, reasons, mode

def show(label, platform, version, age, country, plan):
    ok, reasons, mode = check(platform, version, age, country, plan)
    print(f"--- {label} ---")
    print(f"Phone: {platform} {version} | Age: {age} | Country: {country} | Plan: {plan}")
    print("ELIGIBLE: YES" if ok else "ELIGIBLE: NO")
    if mode:
        print(f"Mode: {mode}")
    for r in reasons:
        print(f"  - {r}")
    print()

if __name__ == "__main__":
    if "--demo" in sys.argv:
        show("Case 1: Pakistan, naya Android, free plan", "android", 15, 24, "Pakistan", "Free")
        show("Case 2: Pakistan, purana Android", "android", 12, 24, "Pakistan", "Free")
        show("Case 3: iPhone, UK", "ios", 26, 30, "UK", "Pro")
    else:
        platform = input("Platform (android/ios): ").strip().lower()
        version = int(input("Version number (maslan 14 ya 26): "))
        age = int(input("Age: "))
        country = input("Country: ")
        plan = input("Plan (Free/Plus/Pro/Ultra): ")
        show("Tumhara result", platform, version, age, country, plan)
