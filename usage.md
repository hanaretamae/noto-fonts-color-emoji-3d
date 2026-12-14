# Installation and updates

**English** · [日本語](usage.ja.md)

## NixOS

Add the following entry to your flake’s `inputs`.

```nix
noto-fonts-color-emoji-3d = {
  url = "github:hanaretamae/noto-fonts-color-emoji-3d";
  inputs.nixpkgs.follows = "nixpkgs";
};
```

Pass `inputs` to your NixOS module and configure the default emoji font as shown below. The 3D and standard versions share the family name `Noto Color Emoji`. If you install both, the selected version depends on your environment.

```nix
fonts.packages = [ inputs.noto-fonts-color-emoji-3d.packages.x86_64-linux.default ];
fonts.fontconfig.defaultFonts.emoji = [ "Noto Color Emoji" ];
```

To pick up an update, run `nix flake update noto-fonts-color-emoji-3d` in your configuration repository and rebuild NixOS.

## Image size and alignment

The upstream `Noto-3D-192.ttf` contains several image sizes in the sbix format. Rendering engines can position these images at different heights. The [converter](convert.py) generates a CBDT/CBLC font with the same metrics as standard Noto Color Emoji at 109 pixels per em. Each image extends 101 px above the baseline and 27 px below it.

The vertical bearing for a 192 px image would exceed the signed 8-bit range allowed by CBDT. The converter therefore uses the original 128 px PNGs without resampling them.

## Automatic updates

Every Monday, [GitHub Actions](.github/workflows/update.yml) checks the [latest upstream release](https://github.com/googlefonts/noto-emoji/releases/latest). The updater reads the release tag and the 3D font version separately. Nix verifies the download against the SHA-256 hash recorded in Git LFS.

On the first Monday of each month, the workflow also updates the nixpkgs input for standalone builds. It commits changes to `main` only if the build succeeds and there are changes to publish.

To check for a font update locally, run these commands from the root of this repository.

```sh
python3 update.py
nix flake check
git diff -- source.json
```
