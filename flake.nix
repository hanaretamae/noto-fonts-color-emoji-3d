{
  description = "Noto Color Emoji 3D for Linux";

  inputs.nixpkgs.url = "https://channels.nixos.org/nixpkgs-unstable/nixexprs.tar.zst";

  outputs =
    { nixpkgs, ... }:
    let
      source = builtins.fromJSON (builtins.readFile ./source.json);
      pkgs = nixpkgs.legacyPackages.x86_64-linux;
      font = pkgs.stdenvNoCC.mkDerivation {
        pname = "noto-fonts-color-emoji-3d";
        inherit (source) version;
        src = pkgs.fetchurl {
          url = "https://media.githubusercontent.com/media/googlefonts/noto-emoji/${source.tag}/3D/fonts/Noto-3D-192.ttf";
          inherit (source) hash;
        };

        dontUnpack = true;
        nativeBuildInputs = [ (pkgs.python3.withPackages (ps: [ ps.fonttools ])) ];

        buildPhase = ''
          runHook preBuild
          python3 ${./convert.py} "$src" "$version" NotoColorEmoji-3D.ttf
          runHook postBuild
        '';

        installPhase = ''
          runHook preInstall
          install -Dm644 NotoColorEmoji-3D.ttf "$out/share/fonts/truetype/NotoColorEmoji-3D.ttf"
          install -Dm644 ${./OFL.txt} "$out/share/doc/$pname/OFL.txt"
          runHook postInstall
        '';

        meta = {
          description = "Noto Color Emoji 3D in CBDT/CBLC format";
          homepage = "https://github.com/googlefonts/noto-emoji";
          license = pkgs.lib.licenses.ofl;
          platforms = pkgs.lib.platforms.linux;
        };
      };
    in
    {
      packages.x86_64-linux = {
        default = font;
        noto-fonts-color-emoji-3d = font;
      };
      checks.x86_64-linux.font = font;
    };
}
