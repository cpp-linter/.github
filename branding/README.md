# cpp-linter — brand asset library

The mark is a hand-drawn **yellow circle and green check**, taken from the logo. The palette is the
website's: white and ink, with yellow as the only accent.

| Yellow | Green | Ink | Paper |
|--------|-------|-----|-------|
| `#FFC20A` | `#40B385` | `#0D0F14` | `#FFFFFF` |

The full palette, light and dark, is in the website's
[shared.css](https://github.com/cpp-linter/cpp-linter.github.io/blob/main/docs/stylesheets/shared.css).

## Social preview images

1280×640, uploaded in each repository under Settings → General → Social preview.
The files are `social/social-<repository>.png`, one each for:

cpp-linter-action · cpp-linter-hooks · cpp-linter-rs · cpp-linter · clang-tools-pip · clang-tools-npm ·
clang-tools-docker · clang-tools-static-binaries · asdf-clang-tools · homebrew-tap · wheels

## Org-level assets

| Asset | File | Use |
|-------|------|-----|
| Profile banner (animated) | `../assets/profile-banner-light.svg`, `../assets/profile-banner-dark.svg` | `profile/README.md`, light and dark themes; see [Profile banner](#profile-banner) |
| Avatar, light | `social/avatar-light.png` | Org/profile avatar (640×640) |
| Avatar, dark | `social/avatar-dark.png` | Dark backgrounds |
| Avatar, yellow tint | `social/avatar-tint.png` | Accent / alt avatar |

## Status marks

Brush glyphs in the logo's yellow and green on an ink tile, shown in cpp-linter's comments, reviews and step summaries.
Headings carry no logo ring: comments are usually posted by `github-actions[bot]`, and a logo right
under its avatar reads as a second sender. The brand stays in the comment footer.
`status/brush/make_marks.py` builds all six from `icon.png` (needs numpy and Pillow):

```bash
cd branding/status/brush && python3 make_marks.py
```

| Status | Heading, 24 px | Row and inline, 20 px | On the site |
|--------|----------------|-----------------------|-------------|
| Passed | `passed.png` | `row-passed.png` | `hp.png`, `p.png` |
| Warned | `warned.png` | `row-warned.png` | `hw.png`, `w.png` |
| Failed | `failed.png` | `row-failed.png` | `hf.png`, `f.png` |

cpp-linter loads them from `https://cpp-linter.github.io/m/` (the `docs/m/` folder of
cpp-linter.github.io, names in the last column), so copy new versions there under those names.
The solid circles in `status/` are the earlier set and are not used by cpp-linter.

## Source artwork
`icon.png` (transparent check mark) · `wordmark.png` (full lockup, transparent) ·
`wordmark-text.png` (text-only, transparent) · `logo.png` / `banner.png` (originals on white).

## Profile banner

`profile-banner/generate.py` draws both banners in the website's white and ink colors. It embeds
`profile-banner/logo-72.png`, the two status marks of cpp-linter's comments (`mark-*.png`) and the fonts in
`profile-banner/fonts`, cut down to the characters the banner uses (SIL Open Font License, texts alongside).
After changing the copy or the colors, run:

```bash
uv run branding/profile-banner/generate.py
```

## Developer Notes

The *.xcf files in this folder are GIMP projects.

To edit the brand_logo.xcf project, the Abril Fatface font must be installed to your system fonts. A copy of that font also exists in this folder (which includes the OTF License).
