import os

# One Line: The Funniest Excuse for Being Late to Work.
# $2, 10 places, fee $0.00 verified on the detail page
# and API, gate 1-140 chars, R1 2026-12-18 07:05 WIB.
#
# Tournament notes, from the comedy-writer and
# one-liner-tournament skills:
# - Judge order: joke lands, fresh twist, and it must
#   be sayable out loud to a manager. That kills the
#   flooded field of alarm-clock, traffic and cat
#   excuses, plus anything too absurd to say with a
#   straight face in a standup.
# - The winning angle is blameless lateness: he left
#   on time, the building betrayed him. Everyone has
#   ridden that elevator, so recognition does the
#   first half of the laugh before the twist lands.
# - Twist: every stop collects another punctual
#   person, so the excuse quietly indicts the whole
#   office, including possibly the manager.
# - Punch phrase last: "also on time" is the turn,
#   so nothing follows it. Cut "sorry" framing; the
#   deadpan report sounds more believable than an
#   apology with a joke stapled to it.

LINE = (
    "I left on time, but the elevator stopped at "
    "every floor to collect people who were also on time."
)


# Revision tonight: read the line aloud once more
# after rejection; it still sounds like something
# a person could say deadpan in a standup meeting,
# which keeps it inside the brief. "Left on time"
# stays over "was early" so the closing "also on
# time" echoes it exactly; the echo is the joke.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


main()
