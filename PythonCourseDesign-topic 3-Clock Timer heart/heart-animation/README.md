# Animated Heart Curve

## About the project

An animation that draws a heart from a mathematical formula using NumPy and Matplotlib.

## Features

- Smooth animated heart
- Label showing the changing value
- Saves the animation as `love.gif`

## Project structure

```
heart-animation/
├── README.md
├── love.py
└── requirements.txt
```

## Requirements and installation

Python 3.8 or later. Install the libraries first:

```bash
pip install -r requirements.txt
```

If `pip` is not recognised, use `python -m pip install -r requirements.txt`.

## How to launch

Open a terminal in this folder and run:

```bash
python love.py
```

In VS Code, you can also open `love.py` and press **Run**. 

## How it works

The curve is:

y = x^(2/3) + 0.9 · √(3.3 − x²) · cos(k·π·x)

`heart_y()` calculates one point. `update()` builds the left and right halves for the current `k`. `FuncAnimation` runs it for 100 values of `k` from 0 to 13.14. As `k` grows, the wave gets denser and fills the heart. At the far left edge the square root is complex, so its absolute value is used.

## Customisation

| To change | Edit |
|---|---|
| Line colour | `color='r'` |
| Window preview speed | `interval=100` |
| GIF speed | `fps=60` |
| Fill density | The `13.14` in `np.linspace` |
| Output name | `'love.gif'` |

## Troubleshooting

| Problem | Solution |
|---|---|
| `ModuleNotFoundError` | Run the installation command with the same Python you use for the script |
| Window takes a while to open | The GIF is being saved first |

## Notes and credits


