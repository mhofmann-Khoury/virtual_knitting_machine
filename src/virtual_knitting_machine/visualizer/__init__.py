"""SVG visualization of knitting machine state.

This subpackage requires the optional ``visualizer`` extra: ``pip install virtual-knitting-machine[visualizer]``.
"""

try:
    import svgwrite  # noqa: F401
    import webcolors  # noqa: F401
except ImportError as import_error:  # pragma: no cover
    raise ImportError("The virtual_knitting_machine.visualizer package requires optional dependencies. Install them with: pip install 'virtual-knitting-machine[visualizer]'") from import_error
