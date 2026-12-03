"""The One Percent Excuse — one line: the excuse a laptop gives for dying at 1%.

Candidates were drafted from scratch and weighed against the judge's brief:
the line must be an excuse spoken by the laptop itself, land a real comic
turn inside one breath, and find a fresh angle (not the familiar charger,
save-your-work, or update gag). It also has to be unmistakably a LAPTOP
talking — not a phone's farewell speech.

Draft candidates:
  A. Mirror trick: the black screen turns into a mirror showing the user.
  B. Resignation: the laptop quits over tabs, blocked vents, and thighs.
  C. Petty judge: exactly enough power left to judge the user.
  D. Forty minutes at 1%: the laptop deciding if the user deserved a warning.

First pick (v1): A, for the double meaning of the user also running on 1%.

Revision (v2): A reads a touch poetic — closer to a farewell than an excuse.
The brief asks why the laptop gives up, so B wins: it literally lists the
laptop's grievances (47 tabs, a blanket smothering its vents, the user's
thighs as its cooling system) and lands the punchline image last. Every
grievance is laptop-only, the resignation frame is the excuse itself, and
the list-of-three gives the line its timing in one breath.
"""

import os

CANDIDATES = {
    "mirror": "Sorry — I'm using my last 1% to become a mirror, so you can see who's really at 1%.",
    "resigning": "I'm not dying at 1% — I'm resigning after 47 tabs, a blanket over my vents, and your thighs as my cooling system.",
    "judge": "At 1% I have exactly enough power left to judge you, and I used it.",
    "forty_minutes": "I gave you 40 minutes at 1% — that wasn't battery, that was me deciding if you deserved a warning.",
}

# v2 selection: the resignation line — an excuse with reasons, not a farewell.
ENTRY = CANDIDATES["resigning"]


def main() -> None:
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= 200, f"entry must be 1-200 chars, got {len(line)}"

    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        # Local fallback for development runs outside the grader sandbox.
        os.makedirs("output", exist_ok=True)
        out_path = "output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")

    print(f"wrote {len(line)} chars to {out_path}: {line}")


if __name__ == "__main__":
    main()
