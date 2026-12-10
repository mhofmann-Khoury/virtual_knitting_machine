Installation
============

Requirements
------------

* Python 3.12 to 3.15 (3.14.1 is excluded because networkx does not support it)
* `knit-graphs <https://pypi.org/project/knit-graphs/>`_ 0.2.0 or higher (installed automatically)

Install from PyPI
-----------------

.. code-block:: bash

   pip install virtual-knitting-machine

Or with Poetry:

.. code-block:: bash

   poetry add virtual-knitting-machine

The SVG diagram tools in ``virtual_knitting_machine.visualizer`` need the optional ``visualizer`` extra (``svgwrite`` and ``webcolors``):

.. code-block:: bash

   pip install "virtual-knitting-machine[visualizer]"

Or with Poetry:

.. code-block:: bash

   poetry add "virtual-knitting-machine[visualizer]"

Verify the installation:

.. code-block:: python

   from importlib.metadata import version

   print(version("virtual-knitting-machine"))

Install from Test-PyPI
----------------------

To try unreleased versions, install from Test-PyPI:

.. code-block:: bash

   pip install --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ virtual-knitting-machine

.. note::
   Development versions may be unstable and are not recommended for production use.

Development Installation
------------------------

.. code-block:: bash

   git clone https://github.com/mhofmann-Khoury/virtual_knitting_machine.git
   cd virtual_knitting_machine
   poetry install --with dev,docs --extras visualizer
   poetry run pre-commit install
   poetry run pytest

Building These Docs Locally
---------------------------

The API pages are generated from docstrings and are not stored in git:

.. code-block:: bash

   poetry run sphinx-apidoc -o docs/source/api src/virtual_knitting_machine/ --force --module-first --separate --no-toc
   poetry run sphinx-build -b html docs/source/ docs/build/html/

Open ``docs/build/html/index.html`` to view the result.
