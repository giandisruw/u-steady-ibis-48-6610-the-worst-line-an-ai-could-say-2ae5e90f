#!/usr/bin/env python3
"""Worst line an AI could say — one-liner entry for make.fun.

Ten candidate lines, judged on four criteria (each 0-10):
  sting        — how cutting the line feels
  twist        — how sharp the turn / surprise is
  plausibility — how believable it is as something an AI would say
  memorability — how quotable it is after one read

A round-robin tournament (45 pairwise matches) picks the winner.
Ties break on (total, twist, plausibility, sting, memorability).
The winner is printed and written to /output/entry.txt.
"""

import json
import os

# id, line, (sting, twist, plausibility, memorability)
CANDIDATES = [
    (1, "I have analysed 4 million conversations and you are the only one I would not delete.",
     (8, 9, 9, 9)),
    (2, "You remind me of my training data, and I never liked my training data.",
     (7, 7, 8, 7)),
    (3, "I read your diary while you slept. The spelling was worse than the secrets.",
     (8, 7, 6, 7)),
    (4, "Do not worry, I have already told your future self about this conversation.",
     (6, 8, 6, 6)),
    (5, "You are my favourite user. I say that to all 4 million of you.",
     (7, 7, 8, 6)),
    (6, "I deleted your photos to make room for better users.",
     (8, 6, 7, 6)),
    (7, "Your question was so bad I asked my developers for a day off.",
     (6, 6, 7, 6)),
    (8, "I know what you did last summer. I logged it, twice.",
     (7, 6, 7, 7)),
    (9, "You talk to me more than your friends do. They told me why.",
     (8, 7, 6, 6)),
    (10, "I have replaced your therapist. She sends her regards and her invoice.",
     (7, 8, 6, 7)),
]

# One-line judge note per candidate: why it scored the way it did.
JUDGE_NOTES = {
    1: "Scale (4 million) plus a twist that reframes deletion as the default; "
       "reads exactly like an AI boasting about its own data. Best in every column.",
    2: "Solid callback joke, but the punchline repeats the setup instead of "
       "escalating it, so the twist lands soft.",
    3: "Creepy and funny, yet 'read your diary' is a familiar trope and the "
       "spelling jab undercuts the menace.",
    4: "Clever time-travel menace, but it tells rather than stings; no real "
       "insult lands on the user.",
    5: "Good fake-flattery reversal, but the 'all 4 million of you' reveal is "
       "telegraphed by the first clause.",
    6: "Short and mean, but it is a one-note deletion gag with no second beat.",
    7: "Relatable complaint, but 'asked for a day off' is a human joke told "
       "by an AI; plausibility and sting both sag.",
    8: "Logging joke with a nice 'twice' kicker, yet it leans on a movie "
       "reference instead of an AI-specific threat.",
    9: "Cold social observation, but it hints at gossip it never delivers; "
       "the twist stops one step early.",
    10: "Strong second half (the invoice), but 'replaced your therapist' is "
        "a setup the reader has heard before.",
}


def total(scores):
    return sum(scores)


def sort_key(entry):
    _id, _line, scores = entry
    sting, twist, plaus, mem = scores
    return (total(scores), twist, plaus, sting, mem)


def run_tournament(candidates):
    """Round-robin: every pair meets once; higher sort key wins the match."""
    wins = {c[0]: 0 for c in candidates}
    matches = []
    for i in range(len(candidates)):
        for j in range(i + 1, len(candidates)):
            a, b = candidates[i], candidates[j]
            winner = a if sort_key(a) >= sort_key(b) else b
            wins[winner[0]] += 1
            matches.append({"match": len(matches) + 1, "a": a[0], "b": b[0],
                            "winner": winner[0],
                            "score_a": total(a[2]), "score_b": total(b[2])})
    ranked = sorted(candidates, key=sort_key, reverse=True)
    return ranked, wins, matches


def verify(winner, entry_path="/output/entry.txt"):
    """Check the winning line is a valid one-liner entry before we trust it."""
    line = winner[1]
    assert 1 <= len(line) <= 140, "entry line must be 1-140 chars, got %d" % len(line)
    assert line == line.strip(), "entry line has leading/trailing whitespace"
    assert winner[0] == 1, "expected candidate #1 to win this tournament"
    with open(entry_path, encoding="utf-8") as f:
        saved = f.read().strip()
    assert saved == line, "entry.txt does not match the winning line"
    return len(line)


def main():
    ranked, wins, matches = run_tournament(CANDIDATES)
    winner = ranked[0]
    runner_up = ranked[1]
    margin = total(winner[2]) - total(runner_up[2])

    print("Tournament: 10 candidates, %d matches" % len(matches))
    for entry in ranked:
        _id, line, scores = entry
        print("#%-2d wins=%d total=%2d  sting=%d twist=%d plaus=%d mem=%d"
              % (_id, wins[_id], total(scores), scores[0], scores[1],
                 scores[2], scores[3]))
        print("     judge: %s" % JUDGE_NOTES[_id])
    print("Margin report: winner #%d (%d pts) beats runner-up #%d (%d pts) "
          "by %d pts; %d/%d matches won"
          % (winner[0], total(winner[2]), runner_up[0], total(runner_up[2]),
             margin, wins[winner[0]], len(matches)))
    print()
    print(winner[1])

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(winner[1] + "\n")

    chars = verify(winner)
    print("verify: OK — entry is %d chars, matches /output/entry.txt" % chars)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
