# AIDesign-Post-Modeling Architecture

# Package Layout

```text
aid_post/
  __init__.py
  exes/
    aid_post.py
    aid_post_create.py
    aid_post_frags.py
    aid_post_help.py
    aid_post_info.py
    aid_post_project.py
    aid_post_reset.py
    aid_post_start.py
    aid_post_status.py
  libs/
    blenders.py
    configs.py
    contexts.py
    defaults.py
    grads.py
    pack_info.py
    utils.py
  tests/
    test_as_blackbox.py
aid_post_default_configs/
  app_data/
  blend_project/
  default_frags/
  test_data/
docs/
```

# Command Layer

`aid_post/exes/aid_post.py` is the main command entry point.
It reads the first argument and dispatches to one command executable in `aid_post/exes/`.

The command executables read and write the app data in `.aid_post_appdata/`.
The default app data file is in `aid_post_default_configs/app_data/`.

# Library Layer

`aid_post/libs/blenders.py` defines the `Blender` class.
The class reads the project configuration, prepares the fragments, allocates the canvas matrices, blends the fragment
blocks, and saves the output images.

`aid_post/libs/configs.py` defines the `Config` base class and the `BlendersConfig` class.
`BlendersConfig.verify` clamps and converts the configuration values to valid types and ranges.

`aid_post/libs/grads.py` defines the gradient functions:

- `GradFunc` is the base class with a linear unity default.
- `LU` is the linear unity gradient function.
- `Poly1V` is a one-variable polynomial gradient function.

`aid_post/libs/contexts.py` defines `BlenderContext` and the context data objects.

`aid_post/libs/defaults.py` defines the default folder paths and config file names.

`aid_post/libs/pack_info.py` reads the package metadata at runtime.

`aid_post/libs/utils.py` provides JSON input and output helpers, the dot-access dictionary, logging helpers,
clamping helpers, random boolean generation, and timed input.

# Blending Pipeline

The `Blender` class runs the following pipeline:

1. Read `blenders_config.json` from the blend project folder.
2. Verify and parse the configuration values.
3. Set the random seed from the configuration or from the system entropy.
4. Read the fragment images and resample them to the configured fragment size.
5. Build the fragment selection matrix and the blend weight matrices.
6. Prepare the output canvas.
7. Blend each fragment block into the canvas.
8. Save the blended output images and the log file.

# Gradient Functions

A gradient function maps a normalized coordinate value to a blend weight in the range from 0 to 1.

`Blender` uses the gradient function to combine adjacent fragments smoothly.
When `custom_gradient.enabled` is true, the application builds a `Poly1V` function from the configured coefficients and
exponents.
Otherwise, the application uses the `LU` function.

# Configuration Classes

The `BlendersConfig` class validates the following groups:

- The random seed and random operation switches.
- The fragment resolution and fragment count values.
- The fragment resolution override values.
- The fragment grid save option, padding, and padding color.
- The custom gradient coefficients and exponents.

The class clamps each value into the supported range and converts numeric values to the expected type.

# Result Handling

The blender writes images with Pillow and NumPy arrays.
The fragment grid image is optional.
The fragment location record is optional.
The log file records the parsed configuration, fragment information, and progress messages.
