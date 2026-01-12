---
name: favicon-generator
description: Generate favicon.ico and PNG favicon/app icons from a source image. Use when the user asks to create or update website favicon assets (favicon.ico, favicon-16x16.png, favicon-32x32.png, apple-touch-icon.png, android-chrome-192x192.png, android-chrome-512x512.png) or needs a standard favicon output set from an input image.
---

# Favicon Generator

## Overview

Create favicon and related PNG icon assets from a single input image using `scripts/generate_favicons.py`. Use `references/favicon-sizes.md` for size guidance and `references/html-snippets.md` for integration snippets when requested.

## Quick start

1. Confirm input image path and output directory.
2. Run the generator script with defaults (add `--manifest` to emit a `site.webmanifest`).
3. Share the generated file list and any requested HTML/manifest snippet.

Example:

python scripts/generate_favicons.py --input path/to/logo.png --output path/to/public

With manifest:

python scripts/generate_favicons.py --input path/to/logo.png --output path/to/public --manifest

## Workflow

### 1) Validate input

- Prefer a square source image with padding around the mark.
- If the input is not square, default to center-crop (`--mode crop`) unless the user asks to preserve full content; use `--mode pad` and `--bg` to add padding instead.

### 2) Generate assets

- Use default sizes for a standard set: PNG sizes 16, 32, 180, 192, 512 and ICO sizes 16, 32, 48.
- Customize with `--png-sizes` or `--ico-sizes` when a project needs specific sizes or names.
- Skip outputs with `--no-png` or `--no-ico` if the user only wants one format.
- Use `--manifest` to emit a `site.webmanifest` alongside the icons (defaults the app name from the input filename).

### 3) Hand off

- Provide the list of generated files and where they were written.
- If asked about integration, provide snippets from `references/html-snippets.md`.

## Resources

### scripts/

- `generate_favicons.py`: Generate `favicon.ico` plus PNG favicon/app icons from a single input image.

### references/

- `favicon-sizes.md`: Size guidance and filename mapping.
- `html-snippets.md`: HTML link and manifest snippets for integration.
