# Project showcase

These are small, runnable pieces of projects I’ve built around finance, automation and everyday tools. Each folder explains what to try and what the result means. All sample records are fictional.

## Start here

With Python 3.11 or newer, run these commands from the root of the downloaded repository.

```sh
python ym-console/demo.py
python argus/demo.py
```

The first example compares two trading decisions. The second interrupts a worker and shows which task gets retried. Both run offline.

| Project | What to try |
| --- | --- |
| [YM Console](ym-console/) | Compare a simulated portfolio with buying and holding. |
| [ARGUS](argus/) | Recover a task after a worker stops. |
| [Daily Brief](daily-brief/) | Build a student’s morning agenda from a schedule and a deadline list. |
| [YM Console upgrade kit](ym-console-v2/) | Measure how two daily values move together. |
| [StudyBinder](study-binder/) | Create, edit and list notes by subject. |
| [Sakila checkout](sakila/) | Check whether a video rental promotion is expired or used up. |
| [Bell state](bell-state/) | Measure a pair of entangled qubits 1,024 times. |
| [Browser calculators](calculators/) | Compare the original keypad with a second version that remembers results. |

## What’s included

The calculators, Bell state circuit and correlation function use code from the original projects. The other folders are standalone demonstrations of specific features. The full services, account connections and private project histories stay separate.

Only the Bell state example needs a Python package. The calculators load math.js in the browser.
