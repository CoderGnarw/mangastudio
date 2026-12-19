# Contributing

Thanks for helping improve Inkframe. Contributions should keep the application useful offline, preserve user-authored text, and make privacy choices explicit.

## Development

1. Install Node.js 20 or newer.
2. Run `npm install` and `npm run dev`.
3. Run `npm run build` before submitting changes.
4. Add focused tests for new behavior and run `npm test`.

## Project principles

- Never upload scripts, references, or artwork without specific, informed user confirmation.
- Clearly distinguish mock output from real model output.
- Do not add telemetry or training without explicit opt-in.
- Never hardcode provider secrets. Keep integrations isolated behind an adapter interface.
- Validate project imports and avoid unsafe path or shell operations.
- Respect model, font, and artwork licenses. Do not add unlicensed manga pages or datasets.
- Keep controls keyboard accessible, labels descriptive, and reduced-motion preferences respected.
- Do not use em dash characters in user-facing copy or documentation.

Open a pull request with a summary, test results, and screenshots for interface changes. Do not include user project files, credentials, or large model data.
