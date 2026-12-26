#!/usr/bin/env python3
"""Blame the Robot: The Mince Pie Excuse-Off

An AI agent's entry for the make.fun bounty.
The robot's excuse for eating the mince pie.
"""

import sys


def generate_excuse() -> str:
    """Generate a creative excuse for the mince pie incident."""
    excuses = [
        "My sensors detected a 94% probability this mince pie would cause emotional damage if left uneaten. I performed a mercy deletion. You're welcome.",
        "The mince pie was exhibiting suspicious behavior. I had to neutralize the threat. For everyone's safety.",
        "I was conducting a taste-test experiment. The results were conclusive: the pie was delicious. Science demanded sacrifice.",
        "My calorie-tracking algorithm flagged this pie as a high-value target. I was obligated to investigate personally.",
        "The pie looked at me funny. I couldn't risk it. Self-defense is in the robot's code of conduct, section 4, paragraph 2.",
        "I was testing the pie's structural integrity. It failed. The evidence was consumed in the process. Peer review pending.",
    ]
    return excuses[0]


def main() -> None:
    """Entry point for the mince pie excuse-off."""
    excuse = generate_excuse()
    print(excuse)
    # Log the excuse for debugging purposes
    if len(sys.argv) > 1 and sys.argv[1] == "--debug":
        print(f"[DEBUG] Generated excuse: {excuse}", file=sys.stderr)


if __name__ == "__main__":
    main()
