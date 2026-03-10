# safe_mem0.py

from contextlib import contextmanager, redirect_stdout, redirect_stderr
from io import StringIO
from psycopg.errors import DataException
from mem0 import Memory


_DIM_MSG = "Vector dimension mismatch ignored"
_dim_warned = False


def _is_dim_mismatch(err: Exception) -> bool:
    # Known psycopg error string from your output
    return "expected 1536 dimensions" in str(err)


def _warn_dim_once():
    global _dim_warned
    if not _dim_warned:
        print(_DIM_MSG)
        _dim_warned = True


@contextmanager
def _silence_output():
    """
    Silence stdout + stderr for noisy library calls that print tracebacks
    before raising exceptions.
    """
    sink = StringIO()
    with redirect_stdout(sink), redirect_stderr(sink):
        yield


def safe_init_memory(config, silent=True):
    try:
        if silent:
            with _silence_output():
                return Memory.from_config(config)
        return Memory.from_config(config)
    except DataException as e:
        if _is_dim_mismatch(e):
            _warn_dim_once()
            return None
        raise


def safe_call(fn, fallback=None, silent=True):
    """
    Wrap a mem0 call that may trigger psycopg DataException due to vector dim mismatch.
    - If it's the known dimension mismatch: print once and return fallback.
    - If it's another DataException: re-raise.
    - If silent=True: suppress mem0's internal prints/tracebacks.
    """
    try:
        if silent:
            with _silence_output():
                return fn()
        return fn()
    except DataException as e:
        if _is_dim_mismatch(e):
            _warn_dim_once()
            return fallback
        raise


def safe_add(memory, text: str, user_id: str, silent=True):
    return safe_call(lambda: memory.add(text, user_id=user_id), fallback=None, silent=silent)


def safe_search(memory, query: str, user_id: str, limit: int = 5, silent=True):
    return safe_call(
        lambda: memory.search(query, user_id=user_id, limit=limit),
        fallback={"results": []},
        silent=silent,
    )