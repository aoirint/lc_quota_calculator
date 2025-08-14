# LC Quota Calculator

Lethal CompanyのQuotaを計算するツールです。

このツールは、Quotaを決定するランダム値を入力として受け取り、達成回数ごとのQuotaを計算します。

## 環境構築

- Python 3.12
- uv 0.8

```shell
uv sync --all-groups
```

## コードフォーマット

```shell
uv run ruff check --fix
uv run ruff format

uv run mypy .
```

## 実行方法

```shell
uv run python -m lc_quota_calculator --input_file <random_value_file>
```

`random_value_file`は、Quota計算式のランダム値を表す小数のリストを改行区切りで記載したファイルです。
