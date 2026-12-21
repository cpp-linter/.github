# cpp-linter — brand asset library

Built from the org's existing mark: hand-drawn **amber circle + green check**, green serif
wordmark, and the yellow **lint squiggle**. Colors: Gold `#F8C418` · Green `#48B888` ·
Ink `#26241F` · Paper `#FAF6EE`.

## Social preview images (1280×640 — GitHub: Settings → General → Social preview)

| Repo | File |
|------|------|
| cpp-linter-action | `social/social-cpp-linter-action.png` |
| cpp-linter-hooks | `social/social-cpp-linter-hooks.png` |
| cpp-linter | `social/social-cpp-linter.png` |
| cpp-linter-rs | `social/social-cpp-linter-rs.png` |
| clang-tools-pip | `social/social-clang-tools-pip.png` |
| clang-tools-docker | `social/social-clang-tools-docker.png` |
| clang-tools-static-binaries | `social/social-clang-tools-static-binaries.png` |
| asdf-clang-tools | `social/social-asdf-clang-tools.png` |
| cpp-linter.github.io | `social/social-cpp-linter.github.io.png` |

## Org-level assets

| Asset | File | Use |
|-------|------|-----|
| README hero banner | `social/org-readme-banner.png` | `.github/profile/README.md`, repo READMEs |
| Profile banner (animated) | `../assets/profile-banner-light.svg`, `../assets/profile-banner-dark.svg` | `profile/README.md`, light and dark themes; see [Profile banner](#profile-banner) |
| Avatar — light | `social/avatar-light.png` | Org/profile avatar (640×640) |
| Avatar — dark | `social/avatar-dark.png` | Dark backgrounds |
| Avatar — gold tint | `social/avatar-tint.png` | Accent / alt avatar |

## Status marks

Brush glyphs from the logo on an ink tile, shown in cpp-linter's comments, reviews and step summaries.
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

Browse everything live in **Brand Assets.dc.html**.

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
