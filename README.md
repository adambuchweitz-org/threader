# Threader

Combine recent screenshots into one vertical image on Linux, macOS or Windows. Select screenshots in reading order, then copy the result or save a PNG in the Threads folder under Pictures.

The gallery shows the ten most recently modified PNG, JPEG or WebP files. On Linux it watches Screenshots under your XDG Pictures directory. On Windows it uses Screenshots under Pictures in your profile. On macOS it reads the screenshot save location and defaults to the Desktop. Set `THREADER_SCREENSHOTS` to an absolute folder path before launch to override discovery on any platform.

Hold the right mouse button on a thumbnail to inspect it. Click a selection again to remove it. Use Reverse if you selected the newest first.

On Omarchy, the editor follows live theme changes. Other desktops use the original light palette. The active card uses the theme accent in the preview and export. Click the canvas background to clear the outline and keep all cards.

The sidebar estimates line counts from horizontal bands of contrasting pixels. Where that fails, it shows the screenshot height. Drag a card or its dotted handle to reorder captures. Nearby cards slide aside as you move. Hold near the top or bottom to scroll. Press Escape to cancel, or select a card and use the arrows. The zoom controls only affect the preview, and zooming in stops once the cards fill the width of the pane.

Merge overlaps checks the bottom of each screenshot against the top of the next. It removes a matching run of pixel rows when enough detail matches and some new content remains. Turn it off to preserve repeated lines. Different scales, fonts or compression can prevent a match.

Auto crop samples the edges of each screenshot and trims blank space around visible content. It runs locally without OCR or a model. Screenshots with varied edges keep their full frame. Turn off Auto crop to keep all original borders.

Threader left-aligns the results at their original scale, pads them to the widest block and leaves 20 px around the content inside each card. Saved PNGs and clipboard images have rounded cards with soft shadows on a canvas matching the most common uniform screenshot background. The active card keeps its accent outline above the connector. The 32 px outer margin matches the gaps between cards, each crossed by a centered vertical connector. Each card uses its own screenshot’s sampled edge color for padding.

The input total and output canvas each have a 100 megapixel limit. Export uses 8-bit RGBA. Files stay local. The selection lasts until you close the window.

On macOS, use Command in place of Ctrl.

| Key | Action |
| --- | --- |
| 1 through 9, then 0 | Toggle a screenshot, newest first |
| Ctrl+C or Space | Copy the image |
| Ctrl+S | Save a PNG |
| Ctrl+Z / Ctrl+Shift+Z | Undo / redo |
| Ctrl++ / Ctrl+- | Zoom in / out |
| Ctrl+0 | Fit the thread |
| F5 | Refresh the gallery |
| ? | Show shortcuts |
| Q | Quit |

## Download a build

Download the package for your system from [GitHub Releases](https://github.com/adambuchweitz-org/threader/releases/latest).

- On Arch Linux x86-64, run `sudo pacman -U ./Threader-arch-x86_64.pkg.tar.zst` from the download directory.
- On Ubuntu 24.04 x86-64, run `sudo apt install ./Threader-ubuntu-amd64.deb` from the download directory.
- On macOS 15 or later, unzip the universal archive and move Threader.app to Applications. The bundle includes Apple Silicon and Intel code.
- On Windows x64, extract the entire Windows zip and launch threader.exe alongside its `share` and `Licenses` folders.

The Linux and Windows builds need a processor with AVX2 (x86-64-v3, roughly 2013 or later). Linux also needs a Vulkan driver, and `wl-copy` (or `xclip` on X11) to copy the image.

These builds have no publisher certificate or Apple notarization. The OS may warn or block launch. Untagged development builds are also available as artifacts on [Desktop workflow runs](https://github.com/adambuchweitz-org/threader/actions/workflows/desktop.yml) (extract the outer GitHub artifact archive first). Pushing a version tag such as `v0.1.0` publishes all four packages to GitHub Releases after every job passes.

## Build from source

Threader is written in [Blood](https://github.com/anomalyco/blood) and draws with its `ui` package. Install Blood 0.0.26 and Clang 19 or later, then run these from the repository root.

```sh
blood test
blood build -o threader
./threader
```

`bin/build` and `bin/test` wrap the same commands. The app loads its logo and fonts from `share` beside the executable, from `../share/threader` when installed under a prefix, or from the folder named by `THREADER_SHARE`.

On Linux the `ui` package renders through [wgpu-native](https://github.com/gfx-rs/wgpu-native) v29, and needs the Wayland, xkbcommon, XCB, HarfBuzz, Fontconfig and FreeType development files. `bin/wgpu-native` downloads the pinned release into `~/.local/wgpu-native` and prints the compiler wrapper to build with.

```sh
BLOOD_CC="$(bin/wgpu-native)" bin/build
bin/install ~/.local
```

`bin/install` puts the app, its launcher entry and its notices under a prefix. Ensure `~/.local/bin` is on the launcher's PATH.

macOS needs the Xcode Command Line Tools 16.3 or later. Windows needs the Visual Studio C++ build tools, a Windows SDK and LLVM, with the build run from a Visual Studio developer shell. The [Desktop workflow](.github/workflows/desktop.yml) has the packaging steps for each system.

## Licensing

Threader uses the [MIT License](LICENSE), including starter code from David Heinemeier Hansson’s Omarchy app templates.

- Geist and Geist Mono by Vercel and basement.studio use the [SIL Open Font License 1.1](licenses/Geist.txt).
- Lucide icons use the [ISC license, with MIT terms for icons derived from Cole Bemis’s Feather project](licenses/Lucide.txt).
- The Blood runtime, standard library and packages compiled into the app use the [MIT License](licenses/Blood.txt), with their own [third-party notices](licenses/Blood-third-party.md) and the [Unicode license](licenses/Unicode.txt).
- The Linux builds link wgpu-native, under the [MIT](licenses/wgpu-native-MIT.txt) or [Apache 2.0](licenses/wgpu-native-Apache-2.0.txt) license.

The app includes these notices in `Licenses` beside the Windows executable, in `Threader.app/Contents/Resources/Licenses` on macOS, and under `share/doc/threader` on Linux.
