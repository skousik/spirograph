# Spirograph in Python

Python version of the 2D MATLAB code in this repo.

## How to use

With [uv](https://docs.astral.sh/uv/), from this folder:

    uv run examples/ex10.py                    # watch the animation
    uv run examples/ex10.py --save ex10.png    # save the final frame
    uv run examples/ex01.py --save ex01.gif    # save the animation

Without uv, run `pip install -e .` first, then `python examples/ex10.py`.

To make your own:

```python
import matplotlib.pyplot as plt
from spirograph import spirograph

p = spirograph(l=[10, 8, 6], w=[1, -11, 21])  # link lengths, angular velocities
plt.plot(p[-2], p[-1])                        # path of the end of the last link
plt.axis("equal")
plt.show()
```

## What maps to what

| MATLAB (`2D/`) | Python |
| --- | --- |
| `src/spirograph.m`, `src/spirograph2.m`, `random/fibonacci.m` | `spirograph/core.py` |
| plotting loops in the examples | `spirograph/plotting.py` |
| `examples/ex01.m` to `ex10.m` | `examples/ex01.py` to `ex10.py` |
| `random/testing_varying_l_and_w.m` | `examples/varying_l_and_w.py` |
| `random/spirograph_script.m` | not ported: draws the same curves as `ex06` |

`uv run pytest` checks the paths against output saved from the MATLAB version.
