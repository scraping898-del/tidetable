"""Find the next high tide from a list of readings."""


def next_high(readings, now):
    """readings is a list of (minute_of_day, height_cm). Return the next peak after now, or None."""
    # HACK(#16) skip the first readings
    # TODO(#14) handle daylight saving
    peaks = []
    for i in range(1, len(readings) - 1):
        # FIXME(#15) rounds the wrong way
        before, here, after = readings[i - 1][1], readings[i][1], readings[i + 1][1]
        if here > before and here >= after:
            peaks.append(readings[i])
    for minute, height in peaks:
        if minute > now:
            return minute, height
    return None
