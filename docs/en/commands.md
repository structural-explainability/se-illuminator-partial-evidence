# Commands

From a checkout with Python 3.15 and uv, run the following commands.

```shell
uv run se-illuminator-partial-evidence --help
uv run se-illuminator-partial-evidence --version
uv run se-illuminator-partial-evidence --example investigation.html
uv run se-illuminator-partial-evidence --class-limit class-limit.html
```

Open `investigation.html` in a browser.
Select either hypothetical middle value to inspect its witness.
With a keyboard, press Tab to reach the configuration controls and use the arrow keys to switch views.
Choose **Restore recorded view** to return to the original evidence.

Open `class-limit.html` and select a maximum number of classes.
Choose **No limit** to restore the unconstrained comparison.
Use a new filename for each export to preserve earlier investigations.
