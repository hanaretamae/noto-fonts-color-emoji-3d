# noto-fonts-color-emoji-3d

**English** · [日本語](README.ja.md)

This Nix flake packages [Google’s Noto Emoji](https://github.com/googlefonts/noto-emoji) 3D artwork, including flags, for `x86_64-linux`. It preserves the original 128 px images and uses the same baseline as the standard Noto Color Emoji font to keep emoji aligned with surrounding text.

## Build

```sh
nix build github:hanaretamae/noto-fonts-color-emoji-3d
```

The font is available at `result/share/fonts/truetype/NotoColorEmoji-3D.ttf`.

See [Installation and updates](usage.en.md) for NixOS configuration, details of the CBDT/CBLC conversion, and automatic updates.

## License

The font is licensed under the [SIL Open Font License 1.1](OFL.txt).
