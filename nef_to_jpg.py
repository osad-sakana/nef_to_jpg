import argparse
import sys
from pathlib import Path

import imageio.v2 as imageio
import rawpy


def find_nef_files(directory: Path) -> list[Path]:
    """Return sorted list of NEF files (case-insensitive)."""
    return sorted(
        [p for p in directory.rglob("*") if p.is_file() and p.suffix.lower() == ".nef"]
    )


def convert_nef_to_jpg(src: Path, dest: Path, quality: int = 95) -> None:
    """Convert a single NEF file to JPEG."""
    # 一部の環境で Path を直接渡すと encode エラーになるため str に変換
    with rawpy.imread(str(src)) as raw:
        rgb = raw.postprocess(use_camera_wb=True, no_auto_bright=True, output_bps=8)
    imageio.imwrite(str(dest), rgb, quality=quality)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Batch convert Nikon NEF (RAW) files to JPEG."
    )
    parser.add_argument("input_dir", help="NEFファイルが入った入力ディレクトリ")
    parser.add_argument("output_dir", help="JPGを保存する出力ディレクトリ")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    input_dir = Path(args.input_dir).expanduser().resolve()
    output_dir = Path(args.output_dir).expanduser().resolve()

    if not input_dir.exists() or not input_dir.is_dir():
        print(f"入力ディレクトリが見つかりません: {input_dir}", file=sys.stderr)
        return 1

    output_dir.mkdir(parents=True, exist_ok=True)

    nef_files = find_nef_files(input_dir)
    if not nef_files:
        print("NEFファイルが見つかりませんでした。", file=sys.stderr)
        return 1

    total = len(nef_files)
    success = 0
    failures = 0

    print(f"{total} 件のNEFファイルを変換します。")
    for idx, src in enumerate(nef_files, start=1):
        dest = output_dir / (src.stem + ".jpg")
        try:
            print(f"[{idx}/{total}] 変換中: {src.name} -> {dest.name}")
            convert_nef_to_jpg(src, dest)
            success += 1
        except Exception as exc:  # noqa: BLE001
            failures += 1
            print(f"  エラー: {src} の変換に失敗しました ({exc})", file=sys.stderr)

    print(f"変換完了: 成功 {success} 件 / 失敗 {failures} 件")
    return 0 if failures == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
