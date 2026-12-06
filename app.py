"""Compatibility entry point for WSGI servers."""

from server import app, application

__all__ = ["app", "application"]
