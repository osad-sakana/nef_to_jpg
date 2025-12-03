# NEF to JPG 変換スクリプト

Nikon の NEF (RAW) ファイルを JPEG に一括変換する Python スクリプトです。依存関係は [uv](https://github.com/astral-sh/uv) で管理します。

## セットアップ

1. uv をインストールしていない場合はインストールしてください。  
   （例）`curl -LsSf https://astral.sh/uv/install.sh | sh`
2. 仮想環境を作成: `uv venv`
3. 仮想環境を有効化: `source .venv/bin/activate`
4. 依存関係を同期: `uv sync`

## 使い方

```
python nef_to_jpg.py <入力ディレクトリ> <出力ディレクトリ>
```

- 入力ディレクトリ内の `.nef` / `.NEF` を再帰的に探索し、JPEG に変換して出力ディレクトリに保存します。
- 出力ディレクトリが存在しない場合は自動作成します。
- JPEG 品質はデフォルト 95 固定です。
- 変換後、成功/失敗件数を表示します。

## 動作要件

- Python 3.9 以上
- 依存: `rawpy`, `imageio`
