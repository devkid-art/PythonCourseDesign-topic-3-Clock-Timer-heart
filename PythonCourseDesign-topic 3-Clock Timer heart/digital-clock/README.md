# Digital Clock (Python Turtle)

## About the project

A live clock whose digits are drawn like a seven-segment calculator display.

## Features

- Shows hours, minutes and seconds
- A different colour for each
- Updates about once per second
- Chinese labels 时, 分 and 秒

## Project structure

```
digital-clock/
├── README.md
└── clock.py
```

## Requirements and installation

Python 3.8 or later. 

`turtle` comes with the standard Python installer, so there is nothing else to install.

## How to launch

Open a terminal in this folder and run:

```bash
python clock.py
```

In VS Code, you can also open `clock.py` and press **Run**. 

## How it works

`drawLine()` draws or skips one segment. `drawDigit()` draws seven segments and decides which are on for each digit. `drawDate()` reads the time string `"%H-%M=%S+"`, where `-`, `=` and `+` mark where the labels go. `main()` clears the screen, draws the current time, calls `update()` and waits one second.

## Customisation

| To change | Edit |
|---|---|
| Colours | `pencolor()` calls in `drawDate()` |
| Window size | `turtle.setup()` |
| Line thickness | `turtle.pensize(5)` |
| Digit size | The `40` in `drawLine()`; also adjust the spacing |

## Troubleshooting

| Problem | Solution |
|---|---|
| Window is too large | Reduce `1920, 1080` |
| Chinese shows as boxes | Use a system with a Chinese font |

