# Numi Valley · עמק הכוכבים

[Play in a WebGL2 browser](https://shved-dit.github.io/numi-valley/)

A Hebrew first-grade adventure. Drag to steer Numi, use the jump button to jump, restore Sisi's missing numbers, steer the raft and turn Tani towards the larger quantity. Face forward for equal amounts. Progress stays in the current browser.

## Development

Serve the repository root with `python -m http.server 3000 --bind 127.0.0.1`. Open http://127.0.0.1:3000/. The whole game is in index.html. GitHub Pages serves main directly. No runtime install or build is needed.

## Checks

Run these commands from the repository root.

```sh
python -m pip install playwright
python -m playwright install chromium
python tests/smoke.py
```

Set CHROME_CHANNEL=chrome to use an installed Chrome. The test combines simulated touch input with accelerated traversal of the running game's update loop. It checks manual jumps, number placement, checkpoint recovery, comparisons and victory. Also check portrait and landscape visually, including pause, resume, mute and readable Hebrew. Verify performance on a physical phone before judging animation quality.

Keep numbers increasing left to right on Sisi, despite the surrounding RTL text. Keep jumping explicit, use music and effects without narration, and give children hints without losing points.