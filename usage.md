# 導入と更新

[English](usage.en.md) · **日本語**

## NixOS

flake の inputs に次を追加します。

```nix
noto-fonts-color-emoji-3d = {
  url = "github:hanaretamae/noto-fonts-color-emoji-3d";
  inputs.nixpkgs.follows = "nixpkgs";
};
```

`inputs` をモジュールに渡し、次のように設定します。通常版の Noto Color Emoji と同じファミリー名を使うため、同時にインストールするとどちらが選ばれるかは環境に依存します。

```nix
fonts.packages = [ inputs.noto-fonts-color-emoji-3d.packages.x86_64-linux.default ];
fonts.fontconfig.defaultFonts.emoji = [ "Noto Color Emoji" ];
```

利用側で `nix flake update noto-fonts-color-emoji-3d` を実行し、NixOS を再構築すると更新が反映されます。

## 画像と表示位置

上流の Noto-3D-192.ttf は複数のサイズの画像を sbix 形式で収録しています。描画エンジンによって縦位置に差が出るため、[変換処理](convert.py) は通常版の Noto Color Emoji と同じ 109 ppem の CBDT/CBLC を生成します。ベースラインより上に 101 px、下に 27 px を割り当てます。192 px の画像では上側の値が符号付き 8 ビットに収まらないため、上流が収録する 128 px の PNG をそのまま使います。

## 自動更新

[GitHub Actions](.github/workflows/update.yml) が毎週月曜日に [最新リリース](https://github.com/googlefonts/noto-emoji/releases/latest) を確認します。タグと 3D 版のバージョンは別々に取得し、Git LFS に記録された SHA-256 を使って Nix がダウンロードを検証します。毎月最初の月曜日には、この flake 単体で使う nixpkgs も更新します。ビルドに成功し、差分がある場合だけ main にコミットします。

手元ではリポジトリのルートで次を実行します。

```sh
python3 update.py
nix flake check
git diff -- source.json
```
