# AIDesign-Post-Modeling User Guide

# Installation

AIDesign-Post-Modeling uses `uv` and Python 3.12.

1. Open a command line window in the repository root.
2. Run `uv sync`.
   This command creates `.venv`, installs `aid_post` in editable mode, and installs the dependencies.
3. Run `uv run aid-post help` to verify the command installation.

# Commands

All commands run through the `aid-post` console script.

```text
uv run aid-post <command> ...
```

- `help` prints the command help page.
- `info` prints the package version, author, license, and description.
- `create <path-to-project>` copies the default blend project folder to the target path.
- `status` prints the current project and fragment selections.
- `project <path-to-project>` selects the blend project for the next session.
- `frags <path-to-frags>` selects the fragment folder for the next session.
- `start` starts a blending session.
- `reset` restores the default app data.

The `start` command shows the active configuration and asks for confirmation.
Press Enter to accept the default answer.

# Session Workflow

1. Run `uv run aid-post create <path-to-project>` to create a blend project.
2. Run `uv run aid-post frags <path-to-frags>` to select the fragment folder.
3. Run `uv run aid-post project <path-to-project>` to select the blend project.
4. Edit `blenders_config.json` in the project folder if needed.
5. Run `uv run aid-post start` to produce the blended images.

# Blenders Configuration

The blend project folder contains `blenders_config.json`.

The configuration fields are:

- `manual_seed` is the optional random seed.
- `random_frags` enables random fragment selection.
- `avoid_random_duplicates` prevents duplicate random fragment choices when possible.
- `random_flipping` enables random horizontal and vertical flipping.
- `random_rotating` enables random 180-degree rotation.
- `frag_resolution` is the square fragment resolution in pixels.
- `x_frag_count` is the horizontal fragment count.
- `y_frag_count` is the vertical fragment count.
- `save_frag_locations` saves the source image location of each fragment.
- `frag_resolution_overrides` sets a separate horizontal and vertical fragment resolution.
- `frags_grid` controls the optional fragment grid image and its padding.
- `custom_gradient` controls the optional custom polynomial blend gradient.

# Results

The session writes the following files to the blend project folder:

- `Blended-From-<source>-Time-<time>.jpg` contains the blended images.
- `Frags-From-<source>-Time-<time>.jpg` contains the fragment grid when `frags_grid.save` is true.
- `Frag-Locations-From-<source>-Time-<time>.txt` contains the fragment locations when `save_frag_locations` is true.
- `log.txt` contains the session log.
