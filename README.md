# Child Shield Interactive Demo

A standalone, browser-based research demonstration of a local text decision flow. Open `index.html` in a modern browser or visit the GitHub Pages site if enabled.

## Try it

Choose a scene, edit its fictional Thai transcript, and select **ประเมินตัวอย่าง**. Try **ข้อความทั่วไป** to compare an ordinary message. The page computes a result in your browser. No server, account, network connection, or installation is required.

## Scope

- The embedded character n-gram classifier is trained on a very small set of fictional examples. Scores are uncalibrated and cannot establish safety or detect grooming reliably.
- Voice, call, image and video scenes are illustrations using supplied text. The demo does not analyze media, access other apps, or monitor a device.
- The displayed time measures browser computation only. It does not establish phone latency or end-to-end performance.
- No alerts are sent. Please use fictional text only.

The HTML contains the interface, model parameters and inference code. Edit it directly to explore the implementation. This repository contains only the public demonstration.

## License

The demo code is available under the MIT License. See `LICENSE`.

## Rebuild

The editable HTML template and fictional training examples are in `src/`. With Python 3 installed, run `python3 src/build.py` from the repository root to regenerate `index.html`. No dependencies or downloads are required.
