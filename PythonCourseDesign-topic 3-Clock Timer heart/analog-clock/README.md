# Analog Clock (Python Turtle)

## About the project

A live analog clock with three hands, the weekday and the date.

## Features

- Hour, minute and second hands
- Dial with 60 marks
- Weekday and date in Chinese
- Refreshes every 100 ms

## Project structure

```
analog-clock/
├── README.md
└── analog_clock.py
```

## Requirements and installation

Python 3.8 or later. 

`turtle` comes with the standard Python installer, so there is nothing else to install.

## How to launch

Open a terminal in this folder and run:

```bash
python analog_clock.py
```

In VS Code, you can also open `analog_clock.py` and press **Run**. 

## How it works

`createHand()` registers a shape for each hand. `createClock()` draws the dial, with longer marks every five minutes. `startTick()` reads the time and turns the hands: seconds `6 × s`, minutes `6 × m`, hours `30 × h`. It then writes the text and uses `ontimer()` to run again. In `'logo'` mode, 0° points up and angles increase clockwise.

## Customisation

| To change | Edit |
|---|---|
| Dial size | `createClock(160)`; adjust the hands and text distances too |
| Hand lengths | `createHand()` calls |
| Text font | `font` in `startTick()` |
| Refresh rate | `100` in `ontimer()` |

## Troubleshooting

| Problem | Solution |
|---|---|
| Wrong time | Check the computer's clock and time zone |
| Chinese shows as boxes | Use a system with a Chinese font |


