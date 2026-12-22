"""Offline geometry diagnostics for a common axial focus grid. No optical calls."""

from fractions import Fraction


def focus_diagnostics(zero_positions_mm, *, base_max_ttl_mm, detector_gap_mm,
                      half_stroke_um, focus_steps_per_side):
    """Summarize one prescription and one perturbation scale.

    Supply one (TTL, last-surface gap) pair per unit, before refocusing.
    Use None for an unknown dimension. Include unresolved units in the input.
    Decimal strings can preserve the original geometry at exact boundaries.
    """
    n = focus_steps_per_side
    if type(n) is not int or n < 1:
        raise ValueError("The grid needs at least one step on each side of zero")
    limit, minimum, stroke = (Fraction(str(v)) for v in
                              (base_max_ttl_mm, detector_gap_mm, half_stroke_um))
    if not 0 < minimum < limit or stroke <= 0:
        raise ValueError("Check the frozen length limits and focus stroke")
    step_mm = stroke / (1000 * n)
    planned = known = long_count = short_gap_count = 0
    for length, gap in zero_positions_mm:
        planned += 2*n+1
        if length is None or gap is None:
            continue
        length, gap = Fraction(str(length)), Fraction(str(gap))
        for j in range(-n, n+1):
            shift = j * step_mm
            known += 1
            long_count += length + shift > limit
            short_gap_count += gap + shift < minimum
    return dict(planned=planned, known=known, unknown=planned-known,
                coverage=known/planned if planned else None,
                ttl_excluded=long_count, gap_excluded=short_gap_count,
                ttl_excluded_fraction=long_count/known if known else None,
                gap_excluded_fraction=short_gap_count/known if known else None)
