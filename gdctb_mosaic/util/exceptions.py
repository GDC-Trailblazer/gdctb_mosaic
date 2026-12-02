"""
This module provides errors/exceptions and warnings of general use.

Exceptions that are specific to a given package should **not** be here,
but rather in the particular package.

This code is based on that provided by SunPy see
    licenses/SUNPY.rst
"""

import warnings

__all__ = [
    "mosaicDeprecationWarning",
    "mosaicPendingDeprecationWarning",
    "mosaicUserWarning",
    "mosaicWarning",
    "warn_deprecated",
    "warn_user",
]


class mosaicWarning(Warning):
    """
    The base warning class from which all GDCTB MOSAIC warnings should inherit.

    Any warning inheriting from this class is handled by the GDCTB MOSAIC
    logger. This warning should not be issued in normal code. Use
    "mosaicUserWarning" instead or a specific sub-class.
    """


class mosaicUserWarning(UserWarning, mosaicWarning):
    """
    The primary warning class for GDCTB MOSAIC.

    Use this if you do not need a specific type of warning.
    """


class mosaicDeprecationWarning(FutureWarning, mosaicWarning):
    """
    A warning class to indicate a deprecated feature.
    """


class mosaicPendingDeprecationWarning(PendingDeprecationWarning, mosaicWarning):
    """
    A warning class to indicate a soon-to-be deprecated feature.
    """


def warn_user(msg, stacklevel=1):
    """
    Raise a `mosaicUserWarning`.

    Parameters
    ----------
    msg : str
        Warning message.
    stacklevel : int
        This is interpreted relative to the call to this function,
        e.g. ``stacklevel=1`` (the default) sets the stack level in the
        code that calls this function.
    """
    warnings.warn(msg, mosaicUserWarning, stacklevel + 1)


def warn_deprecated(msg, stacklevel=1):
    """
    Raise a `mosaicDeprecationWarning`.

    Parameters
    ----------
    msg : str
        Warning message.
    stacklevel : int
        This is interpreted relative to the call to this function,
        e.g. ``stacklevel=1`` (the default) sets the stack level in the
        code that calls this function.
    """
    warnings.warn(msg, mosaicDeprecationWarning, stacklevel + 1)
