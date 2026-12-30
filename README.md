# Liv Level Up

A kid-friendly website with Liv's lessons. Open `index.html` (the trail map), pick a flag, and start a lesson.

- `index.html`: the Liv Level Up home page (the trail map)
- `word-detective/`: Word Detective Academy (vocabulary)
- `explorers-quest/`: Explorer's Quest (social studies), with narrated chapter videos in `videos/`
- `grammar-glow-up/`: Grammar Glow-Up (ELA grammar and vocab review)
- `dot-patrol/`: Dot Patrol (math: decimal point, place value, reading, comparing and rounding decimals)
- `bereshit-journey/`: Bereshit Journey (Chumash: Sefer Bereshit exam review)

## Adding a lesson

1. Make a folder for it, such as `math-mission/`, with the lesson saved as `index.html` inside.
2. In the root `index.html`, add one block to the `LESSONS` list, with `url: "math-mission/index.html"`, and lower `COMING` if needed.
3. Commit. The site updates by itself in a minute or two.

Everything is plain HTML with no build step, so any static host works.
