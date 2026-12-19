# Inkframe

Inkframe is a local-first manga creation studio for storyboarding, page planning, lettering, and reference-aware workflows. This repository contains an early, usable desktop-first release. It is not a cloud image-generation client and the built-in demo provider does not generate AI artwork.

## Architecture

The current app uses React and Vite for the interface, with an Electron desktop shell for Windows, macOS, and Linux packaging. Project pages and editable panel text autosave to browser local storage in the renderer. The JSON project package is a portable export of the current script and page layouts. UI concerns are in `src/main.jsx` and `src/style.css`; `electron.cjs` contains only desktop window setup. The generation control is an explicit, offline demo adapter boundary, ready to be replaced by separately tested local-model or cloud adapters. No provider credentials, image uploads, analytics, or network generation are implemented.

The interface demonstrates connected story, storyboard, editor, lettering, character reference, privacy confirmation, and export flows. Story text is preserved as entered. Panel framing and descriptions are editable. Pages and panels can be added, page order can be changed, and text layers are independent from artwork. The included artwork is a CSS storyboard placeholder, not an AI image or distributable artwork asset.

## Requirements and running

- Node.js 20 or newer and npm.
- Development: `npm install`, then `npm run dev`.
- Production web build: `npm run build`.
- Electron desktop: build first with `npm run build`, then `npm run desktop`.
- Windows installer: `npm run dist:win` on Windows. The NSIS installer is written to `release/`.

A GitHub Actions workflow builds a Windows NSIS installer on tagged releases. Download the `.exe` from the release assets after the workflow completes. The repository itself cannot attach a prebuilt `.exe` from this Linux development environment.

## Privacy and providers

Project editing works offline after the application assets are available. Current persistence is browser local storage, not a full filesystem project database. Do not treat browser storage as a backup. Export the JSON package regularly. No image-generation provider is currently connected. Any future cloud adapter must state provider, model, data handling, and current price or usage estimates, then obtain per-job upload approval before transmitting user content. Local provider adapters should document hardware requirements and model licenses. Credentials belong in operating-system secure storage, not project files. There is no telemetry or training. Optional fine-tuning is not implemented.

## Honest limitations and current gaps

This release is a coherent interaction prototype, not the complete production application described in the product brief. It has no live image model, actual image import, PDF parsing, true freeform panel drag/resize, image inpainting, font embedding, print raster export, TIFF/PDF output, OS credential vault integration, backup recovery, accessibility audit, or full project archive importer. It does not promise character consistency, text rendering, or panel continuity. Cloud uploads and model training are unavailable. Export is an editable JSON package of text and layout, not layered artwork. The page illustration is deliberately a placeholder.

## Licensing and attribution

The project is licensed under the MIT License. This permissive OSI-approved license makes the application easy to use, modify, and redistribute, while preserving copyright and license notices. It does not grant rights to user-imported artwork, model weights, fonts, or generated assets. Users are responsible for having permission to use their materials and for observing model and provider terms. The demo contains no bundled manga pages or training datasets. See `THIRD_PARTY_NOTICES.md` for dependency notices.

## Contributions

See `CONTRIBUTING.md`. Please include tests for behavior changes, preserve local-first defaults, never silently upload project data, and avoid claims that simulated output is real model output. User-facing copy and docs must not use em dash punctuation.
