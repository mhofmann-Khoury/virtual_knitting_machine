Related Projects
================

This package is part of a broader ecosystem of knitting software and research projects. This page provides an overview of related tools, libraries, and research initiatives.

🧶 Northeastern ACT Lab Knitting Ecosystem
------------------------------------------

virtual-knitting-machine is developed as part of the Northeastern University ACT Lab's comprehensive knitting software ecosystem. These projects work together to provide end-to-end knitting machine programming capabilities.

Core Knitting Libraries
~~~~~~~~~~~~~~~~~~~~~~~

**knit-graphs** |knit_graphs_version|
   Knitting graph data structures and analysis tools.

   - **Purpose**: Models fabric topology and stitch relationships
   - **Key Features**: Stitch dependency tracking, fabric analysis, pattern validation
   - **Integration**: Used by virtual-knitting-machine to represent the knit graphs it constructs
   - **Repository**: `knit-graphs on PyPI <https://pypi.org/project/knit-graphs/>`_

**knit-script** |vkm_version|
   A general purpose machine knitting langauge

   - **Purpose**: Fully programmatic support to control knitting machines.
   - **Repository**: `knit-script on PyPI <https://pypi.org/project/knit-script/>`_

**knitout-interpreter** |knitout_interp_version|
   Knitout processing and execution framework.

   - **Purpose**: Processes and validates knitout instruction files
   - **Key Features**: Instruction parsing, carriage pass organization, error detection
   - **Integration**: Uses virtual-knitting-machine to simulate and validate knitout instructions
   - **Repository**: `knitout-interpreter on PyPI <https://pypi.org/project/knitout-interpreter/>`_

Optimization and Analysis Tools
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**koda-knitout** |koda_version|
   Optimization framework for knitout instructions.

   - **Purpose**: Optimizes knitout files for faster execution and better quality
   - **Key Features**: Carriage pass optimization, instruction reordering, resource minimization
   - **Integration**: Post-processes knitout files for optimization
   - **Repository**: `koda-knitout on PyPI <https://pypi.org/project/koda-knitout/>`_

.. |knit_graphs_version| image:: https://img.shields.io/pypi/v/knit-graphs.svg
   :target: https://pypi.org/project/knit-graphs/

.. |vkm_version| image:: https://img.shields.io/pypi/v/knit-script.svg
   :target: https://pypi.org/project/knit-script/

.. |knitout_interp_version| image:: https://img.shields.io/pypi/v/knitout-interpreter.svg
   :target: https://pypi.org/project/knitout-interpreter/

.. |koda_version| image:: https://img.shields.io/pypi/v/koda-knitout.svg
   :target: https://pypi.org/project/koda-knitout/

🏛️ CMU Textiles Lab
--------------------

This package builds upon foundational work from Carnegie Mellon University's Textiles Lab, which created the knitout specification and ecosystem.

Original Knitout Specification
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**knitout**
   The original knitout specification and reference implementation.

   - **Purpose**: Low-level instruction format for V-bed knitting machines
   - **Key Features**: Machine-independent instruction set, standardized format
   - **Documentation**: `Knitout Specification <https://textiles-lab.github.io/knitout/knitout.html>`_
