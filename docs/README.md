# AIDesign-Blend Documentation

AIDesign-Blend is a Python application that arranges and blends image fragments into blended images.

# Documents

- [User guide](user-guide.md) describes installation, commands, and configuration.
- [Architecture](architecture.md) describes the package layout, blender pipeline, and config classes.
- [Development guide](development.md) describes the environment, tests, style, and release workflow.

# Quick Start

Run `uv sync` in the repository root to create `.venv` and install the application.

Run `uv run blend help` to see the commands.

Run `uv run pytest` to run the test suite.

# Key Facts

- The package name is `aidesign_blend`.
- The command name is `blend`.
- The Python requirement is 3.12 or newer.
- The application depends on NumPy and Pillow.
- The project metadata is in `pyproject.toml`.
- The dependency lock is in `uv.lock`.
