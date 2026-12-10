Dependencies
============

Complete overview of dependencies and version requirements.

🐍 Python Version Requirements
------------------------------

This package requires **Python 3.12 to 3.15**.

**Supported Python Versions:**

.. list-table::
   :widths: 20 20
   :header-rows: 1

   * - Version
     - Status
   * - 3.12
     - ✅ Supported
   * - 3.13
     - ✅ Supported
   * - 3.14
     - ✅ Supported
   * - 3.15
     - ✅ Supported

.. note::
   Python 3.14.1 is excluded because ``networkx`` 3.7 (a dependency of ``knit-graphs``) excludes it. Use 3.14.2 or later.

📦 Runtime Dependencies
-----------------------

Core Dependencies
~~~~~~~~~~~~~~~~~

These packages are automatically installed with virtual-knitting-machine:

**knit-graphs** (>=0.2.0)
   Knitting graph data structures for representing fabric topology.

   - Models stitch relationships and fabric structure
   - Provides analysis tools for knitted fabrics
   - Enables pattern validation and optimization

Optional Dependencies
~~~~~~~~~~~~~~~~~~~~~

The ``visualizer`` extra (``pip install "virtual-knitting-machine[visualizer]"``) is needed only by ``virtual_knitting_machine.visualizer``:

**svgwrite** (>=1.4.3)
   Generates SVG diagrams of machine state.

**webcolors** (>=25.10.0)
   Converts between color names and values.

🛠️ Development Dependencies
---------------------------

These are Poetry dependency groups, installed with ``poetry install --with dev,docs``.

**dev group**
   black, ruff, isort, mypy, pre-commit, pytest

**docs group**
   sphinx (>=8.2), sphinx-rtd-theme, sphinx-autoapi, myst-parser

For more information about the broader knitting software ecosystem, see :doc:`related_projects`.
