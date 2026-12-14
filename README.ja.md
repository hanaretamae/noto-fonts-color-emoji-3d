# noto-fonts-color-emoji-3d

[English](README.md) · **日本語**

[Google の Noto Emoji](https://github.com/googlefonts/noto-emoji) の国旗を含む 3D 版を `x86_64-linux` 向けに提供する Nix flake です。本文と絵文字の高さが揃うように、元の 128 px の画像を保ったまま、ベースラインを通常版の Noto Color Emoji に合わせています。

## ビルド

```sh
nix build github:hanaretamae/noto-fonts-color-emoji-3d
```

フォントは `result/share/fonts/truetype/NotoColorEmoji-3D.ttf` に生成されます。

NixOS の設定、CBDT/CBLC 形式への変換、自動更新については、[導入と更新](usage.ja.md) を参照してください。

## ライセンス

フォントのライセンスは [SIL Open Font License 1.1](OFL.txt) です。
