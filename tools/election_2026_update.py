#!/usr/bin/env python3
"""One-time content update: the November 2026 federal midterm elections.

Exact-string replacements; every target must match exactly once or nothing is
written. No scored element is added or removed. Sources: ELECTION-2026-UPDATE.md.
"""
import sys

EDITS = {}


def ed(fname, old, new):
    EDITS.setdefault(fname, []).append((old, new))


CH7 = "Chapter 7 - Voting and Elections (Expanded Edition).html"
CH9 = "Chapter 9 - Political Parties (Expanded Edition).html"
CH11 = "Chapter 11 - Congress (Expanded Edition).html"
CH12 = "Chapter 12 - Presidency (Expanded Edition).html"

ed(CH7,
   "Example: The 2018 election, in which control of the House returned to Democrats after eight years of Republican control.",
   "Example: The 2018 election, in which control of the House returned to Democrats after eight years of Republican control. The 2026 election is a more recent example: two years into a Republican presidency, Democrats won majorities in both the House and the Senate.")

ed(CH9,
   "Three record-setting shutdowns in eight years is the clearest practical measure of what divided government plus polarization produces.</li>",
   "Three record-setting shutdowns in eight years is the clearest practical measure of what divided government plus polarization produces.</li>\n"
   "                            <li>The 2026 midterm elections restored divided government. Voters sent a Republican president a Congress with Democratic majorities in both chambers, beginning in January 2027</li>")

ed(CH11,
   "<p>Since the Civil War, with only rare exceptions (1934, 1998, 2002), the president's party has <strong>consistently lost seats in Congress during midterm elections</strong>. This pattern persists regardless of the president's popularity or the state of the economy.</p>",
   "<p>Since the Civil War, with only rare exceptions (1934, 1998, 2002), the president's party has <strong>consistently lost seats in Congress during midterm elections</strong>. This pattern persists regardless of the president's popularity or the state of the economy. The 2026 midterm was a textbook case: with Republican Donald Trump in the White House, Democrats gained enough seats to win both the House and the Senate.</p>")

ed(CH11,
   "<p>Leadership reflects that control. In the House, <strong>Mike Johnson</strong> (R-LA) was reelected Speaker; in the Senate, <strong>John Thune</strong> (R-SD) became Majority Leader, succeeding Mitch McConnell. Vice President <strong>JD Vance</strong> serves as President of the Senate and can cast tie-breaking votes. The Democratic leaders are Hakeem Jeffries in the House and Chuck Schumer in the Senate.</p>",
   "<p>Leadership reflected that control. In the House, <strong>Mike Johnson</strong> (R-LA) was reelected Speaker; in the Senate, <strong>John Thune</strong> (R-SD) became Majority Leader, succeeding Mitch McConnell. Vice President <strong>JD Vance</strong>, as President of the Senate, could cast tie-breaking votes. The Democratic leaders were Hakeem Jeffries in the House and Chuck Schumer in the Senate.</p>")

ed(CH11,
   "Unified government makes it easier for the majority to move its agenda (as with the 2025 budget reconciliation law), but internal divisions can still stall it.</p>",
   "Unified government makes it easier for the majority to move its agenda (as with the 2025 budget reconciliation law), but internal divisions can still stall it.</p>\n"
   "                        <p><strong>The 2026 midterms ended unified government.</strong> Democrats won both chambers: a 56&ndash;44 Senate majority (54 Democrats plus two independents who caucus with them) after flipping nine Republican-held seats, and about 260 of the 435 House seats, their largest House majority in more than three decades. For the <strong>120th Congress</strong> (2027-2029), Senate Democrats chose <strong>Chuck Schumer</strong> (D-NY) as Majority Leader after he turned back an internal challenge, 38&ndash;12, and House Democrats nominated <strong>Hakeem Jeffries</strong> (D-NY) for Speaker. The full House elects its Speaker when the new Congress convenes on January 3, 2027; Jeffries would be the first Black Speaker in the chamber&#39;s history.</p>\n"
   "                        <p>With a Republican president and a Democratic Congress, Washington returns to <strong>divided government</strong>. The congressional majority can pass bills, set the agenda, and conduct oversight hearings, but the president can veto what it passes, and overriding a veto takes two-thirds of both chambers. Expect more negotiation, more vetoes, and more investigations than in the two years before.</p>")

ed(CH11,
   "In the 119th Congress (2025-2027), which party holds the presidency, the Senate, and the House?",
   "In the 119th Congress (2025-2027), which party held the presidency, the Senate, and the House?")
ed(CH11, ">Republicans hold all three (unified government)<", ">Republicans held all three (unified government)<")
ed(CH11, ">Democrats hold all three<", ">Democrats held all three<")
ed(CH11, ">Republicans hold the House; Democrats hold the Senate and presidency<", ">Republicans held the House; Democrats held the Senate and presidency<")
ed(CH11, ">Control is split with no clear majority<", ">Control was split with no clear majority<")

ed(CH12,
   "has served as an active spokesman for the administration's agenda and cast tie-breaking votes in a narrowly divided Senate",
   "has served as an active spokesman for the administration's agenda and, during the 119th Congress (2025-2027), cast tie-breaking votes in a narrowly divided Senate")

ed(CH12,
   "scored more successes with Republicans in control of Congress than he did with Democrats in charge.",
   "scored more successes with Republicans in control of Congress than he did with Democrats in charge. Divided government returned in January 2027, when Democratic majorities in both chambers took office for the final two years of Donald Trump's second term.")


def main():
    staged, problems = {}, []
    for fname, edits in EDITS.items():
        text = open(fname, encoding="utf-8").read()
        for old, new in edits:
            n = text.count(old)
            if n != 1:
                problems.append(f"{fname}: expected 1 match, found {n}: {old[:70]!r}")
                continue
            text = text.replace(old, new)
        staged[fname] = text
    if problems:
        print("\n".join(problems)); sys.exit("No files written.")
    for fname, text in staged.items():
        open(fname, "w", encoding="utf-8").write(text); print(f"updated {fname} ({len(EDITS[fname])} edits)")


if __name__ == "__main__":
    main()
