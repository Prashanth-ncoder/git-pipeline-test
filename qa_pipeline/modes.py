"""Decide whether a run action is allowed or needs approval for a permission mode."""

MODES = ("full", "approve_each", "custom")


def permission_for(mode, action, ask_actions=()):
    """Return 'allow' or 'ask' for action under mode.

    full allows everything, approve_each asks for everything, custom asks only
    for actions listed in ask_actions. Raises ValueError for an unknown mode.
    """
    if mode not in MODES:
        raise ValueError(f"unknown mode: {mode!r}")
    if mode == "full":
        return "allow"
    if mode == "approve_each":
        return "ask"
    return "ask" if action in (ask_actions or ()) else "allow"
