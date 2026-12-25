"""Open the same OpenGL context for diagnostics and rendering."""

import sys

import moderngl


def create_context():
    try:
        return moderngl.create_standalone_context(require=330)
    except Exception as default_error:
        if not sys.platform.startswith("linux"):
            raise
        try:
            return moderngl.create_standalone_context(require=330, backend="egl")
        except Exception as egl_error:
            raise RuntimeError(f"Default context: {default_error}. EGL: {egl_error}") from egl_error
