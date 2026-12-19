# プロフィールサイトの作業ガイド

## 編集元と生成物

- 職務経歴は `content/resume.yaml`、公開成果物は `content/portfolio.yaml` を編集する。この2つが公開原稿の正本。
- 各 `*.schema.yaml` は JSON Schema。項目を追加・変更する場合はスキーマ、両形式のテンプレート、テストを一緒に見直す。
- `build.py` が YAML を検証し、`site/` の Jinja テンプレートから GitHub 用の Markdown と Pages 用の HTML をそれぞれ直接生成する。
- ルートの `resume.md` と `portfolio.md` はリリース時に Actions が更新する。手で編集せず、通常の原稿・デザイン変更にはステージしない。`dist/index.html` は公開用の生成物で Git 管理外。
- `README.md` は GitHub プロフィール用の手書き原稿。非公開の履歴書やメモを公開原稿・配信対象に含めない。

## 変更時の確認

初回は `python3 -m venv .venv` と `.venv/bin/python -m pip install -r requirements.txt` を実行する。

```sh
.venv/bin/python -m unittest
.venv/bin/python build.py
.venv/bin/python -m http.server 8000 --bind 127.0.0.1 --directory dist
```

- ビルドはルートの Markdown も更新する。実行前にユーザーの未コミット変更を確認し、生成差分と混ぜない。コミット時は対象ファイルを明示する。
- `build.py --check` はコミット済み Markdown と生成結果の一致を確認する。リリース前の main では差分があってよい。タグの検証で使う。
- 表示変更時は `/#resume` と `/#portfolio` を両テーマで確認する。両タブで章番号の丸を細い縦線でつなぎ、本文は見出しの文字位置に揃える。会社・チームの分岐は職務経歴だけ。終了月が `null` のチームだけをティールで光らせる。数値の強調は YAML 内の `**強調**`、比較グラフは `comparison` から生成する。

## 公開

1. PR と main への push はテスト・ビルドのみ。公開依頼がある場合は最新の main で `gh workflow run release.yml --ref main` を実行する。手動でタグを打つ必要はない。
2. **Release profile** が生成した Markdown に差分がある場合だけコミットし、最終 HEAD に `YYYYMMDD.<GITHUB_RUN_NUMBER>` のタグを付ける。日付は日本時間。main とタグはまとめて push される。
3. **Profile Pages** がそのタグで明示的に起動される。テストと Markdown の照合後に HTML をビルドし、Pages の成果物をデプロイする。タグの push だけでは起動しない。
4. 両方のワークフローの成功、タグが指すコミット、公開 URL を確認する。自動コミットがあればローカルに取り込む。未コミット変更を破棄しない。

main が進んで停止したら最新の main から実行し直す。タグ作成後に公開だけが失敗した場合は、そのタグの **Profile Pages** を再試行する。既存タグは移動しない。設定と復旧手順は [PUBLISHING.md](PUBLISHING.md) を参照。
