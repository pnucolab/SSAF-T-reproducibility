"""Where the inputs and the outputs of the figure scripts live.

Nothing large is kept in this repository. The raw datasets and the SSAF-T run outputs
are named by environment variables, because neither has a defensible default: both are
machine-specific and run to tens of gigabytes.

================  ==========================================================
``SSAFT_DATA``    the raw public datasets, as downloaded from their accessions
``SSAFT_OUT``     the SSAF-T run outputs: one ``<dataset>/ssaft_sdata.zarr`` and
                  ``<dataset>/ssaft_store`` per section, written by
                  ``<dataset>/run_ssaft.py``
``SSAFT_PANEL``   where panels and tables are written (default: ``figures/`` here)
================  ==========================================================

An unset root raises instead of being guessed. The previous version derived them from
the checkout's grandparent directory, which resolved to a different place in every
tree and so pointed somewhere plausible but wrong rather than failing.

The roots are resolved on first access, not at import, so a dataset that needs only
its own root does not require the others to be set.
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]      # this repository

_ROOTS = {
    "DATA": ("SSAFT_DATA", "the directory holding the raw public datasets"),
    "OUTPUT": ("SSAFT_OUT", "the directory holding the SSAF-T run outputs, one "
                            "<dataset>/ssaft_sdata.zarr and <dataset>/ssaft_store per section"),
}

DATASETS = ("visiumhd_small_intestine", "stereoseq_brain", "xenium_kidney", "merfish_liver")


def root(var, what):
    """The directory named by environment variable ``var``, or exit saying what it is for."""
    v = os.environ.get(var)
    if not v:
        raise SystemExit(f"{var} is not set: point it at {what}. See README.md.")
    return Path(v).expanduser()


def __getattr__(name):                           # PEP 562: resolve DATA / OUTPUT lazily
    if name in _ROOTS:
        return root(*_ROOTS[name])
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


PANEL = Path(os.environ.get("SSAFT_PANEL", ROOT / "figures")).expanduser()


def sdata(dataset):
    """The SpatialData zarr of one dataset's SSAF-T run.

    The path is returned WITHOUT checking that it exists. ``run_ssaft.py`` imports the
    dataset's ``config`` in order to create this zarr, so a check here made the first
    step of a run impossible: it exited telling the caller to run the very script it
    was blocking.
    """
    return root(*_ROOTS["OUTPUT"]) / dataset / "ssaft_sdata.zarr"


def outdir(dataset, sub=""):
    p = PANEL / dataset / sub if sub else PANEL / dataset
    p.mkdir(parents=True, exist_ok=True)
    return p


def need(path, what):
    path = Path(path)
    if not path.exists():
        raise SystemExit(f"missing input: {path}\n  this is {what}")
    return path
