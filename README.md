# lib-b

Load typed settings from environment variables, reporting every problem at once.

```python
from lib_b import Field, load

cfg = load({"port": Field(int), "debug": Field(bool, default=False)}, prefix="app")
```

A sandbox library for the skills marketplace: publishing a GitHub release runs
`.github/workflows/release.yml`, which regenerates this library's Claude skill and
opens a PR on `skills-marketplace`.
