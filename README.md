# Child Shield Interactive Demo

A fictional Thai chat walkthrough. Open `index.html` in a modern browser or visit the GitHub Pages site.

## Try it

Select **เปิดข้อความถัดไป** below the chat to advance the conversation and explore the private support prompt. Change the scenario or reset using the secondary controls. You can dismiss it, view help options, or simulate blocking the conversation. Reset to try another scenario. Scenario controls sit beside the chat on desktop and below it on mobile. The support prompt appears inside the chat, with the next action in the same area.

## Scope

The embedded character n-gram classifier evaluates incoming fictional text in the browser. Its tiny training set and uncalibrated scores cannot establish safety or detect grooming reliably. The expandable assessment shows experimental scores. Chat delivery and blocking are simulated. No other apps are read and no alerts are sent. Please use fictional text only.

## Rebuild

Run `python3 src/build.py` with Python 3 to regenerate `index.html`. The editable template and fictional examples are in `src/`. No dependencies or downloads are required.

## License

The demo is MIT licensed. See `LICENSE`. The retained Pretext source in `src/` includes its separate license and is no longer used by the page.
