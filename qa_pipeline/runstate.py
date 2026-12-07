"""Run state helpers: a restarted runner must not resume an earlier run unconfirmed."""


def mark_interrupted(state):
    """Set the run status to 'interrupted' and return the state."""
    state["status"] = "interrupted"
    return state


def resume_run(state, confirmed):
    """Set the run status back to 'running', only when confirmed is True.

    Raises ValueError (status unchanged) for anything other than True.
    """
    if confirmed is not True:
        raise ValueError("resuming a run requires confirmed=True")
    state["status"] = "running"
    return state
