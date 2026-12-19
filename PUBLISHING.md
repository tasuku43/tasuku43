# プロフィールサイトの更新と公開

公開先はこのリポジトリの GitHub Pages。独自ドメインを設定していない場合のURLは次の通り。

- [Resume](https://tasuku43.github.io/tasuku43/)
- [Portfolio](https://tasuku43.github.io/tasuku43/#portfolio)

## 編集するファイル

- `content/resume.yaml` に基本情報、職務要約、実績、職務経歴、スキルを記載する。
- `content/portfolio.yaml` に技術記事、登壇、OSSを記載する。

普段は YAML だけを編集して main に反映する。ルートの `resume.md` と `portfolio.md` はリリース時に自動更新される。手元でプレビューした場合も、生成した Markdown をコミットする必要はない。HTML は同じ YAML から直接生成する。各形式のテンプレートは `site/` にある。

### 項目の書き方

各 YAML に対応する `*.schema.yaml` が必須項目や型を定義している。配列の順序が表示順になる。記事・登壇・OSS のタイトルと URL は別々の項目に記載する。文章中のリンクやインラインコードには Markdown 記法を使える。

職歴は会社の `roles` にチームを入れる。日付は「YYYY年M月」で、在籍中の会社・チームは `end: null` にする。現在のチームは1つまでで、そのノードだけが光る。異動したら以前のチームの終了月を記載し、新しいチームを先頭に追加する。

```yaml
experience:
  - company: 株式会社サンプル
    start: 2019年12月
    end: null
    roles:
      - team: SREグループ
        start: 2025年4月
        end: null
        description: リリース基盤の運用を担当。
```

実績の強調箇所は `**約140回**` のように囲む。改善前後をグラフにしたい実績には `comparison` を追加する。本文の `{before}` と `{after}` にも同じ数値を使う。

```yaml
- text: ビルド時間を約{before}分から約{after}分に短縮
  comparison:
    label: ビルド時間
    before: 8
    after: 3
    unit: 分
```

## 手元で確認する

リポジトリのルートで実行する。GitHub Actions は Python 3.12 を使用する。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m unittest
.venv/bin/python build.py
.venv/bin/python -m http.server 8000 --bind 127.0.0.1 --directory dist
```

[ローカルプレビュー](http://127.0.0.1:8000/) を開く。原稿を更新したら再度ビルドし、ブラウザを更新する。
出力は CSS・JavaScript・SVG を埋め込んだ `dist/index.html`。この HTML はコミットしない。

## 初回の設定

1. [Settings → Pages](https://github.com/tasuku43/tasuku43/settings/pages) の Build and deployment で Source を **GitHub Actions** にする。ワークフローは同梱している。
2. [Settings → Environments](https://github.com/tasuku43/tasuku43/settings/environments) の `github-pages` を開く。まだなければ作成する。
3. Deployment branches and tags で **Selected branches and tags** を選び、**Tag** のルールに `[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9].[0-9]*` を追加する。Environment の `*` は数字以外にも一致するため、公開ワークフローでも日付と数字の形式を検証する。
4. Release profile の release ジョブは `GITHUB_TOKEN` の `contents: write` で main とタグを push し、`actions: write` で Profile Pages を起動する。ブランチやタグの保護ルールを追加するときは、この処理が許可されるか確認する。

## リリース

[Actions → Release profile](https://github.com/tasuku43/tasuku43/actions/workflows/release.yml) で **Run workflow** を選び、ブランチを **main** にして実行する。PR と main への通常の push ではテストとビルドだけが走る。

1. YAML を検証してテストを実行し、Markdown と HTML を生成する。
2. 生成した Markdown 2ファイルのうち差分があるものだけを main にコミットする。差分がなければそのまま進む。
3. 最終 HEAD に `YYYYMMDD.<実行番号>` のタグを付け、main とタグをまとめて push する。日付は日本時間、番号は Release profile の `GITHUB_RUN_NUMBER`。例えば実行番号が42なら `20261219.42` になる。日付が変わっても番号はリセットされない。
4. そのタグを指定して [Profile Pages](https://github.com/tasuku43/tasuku43/actions/workflows/pages.yml) を自動で起動する。タグの YAML から再生成した Markdown とコミット内容の一致を確認し、ビルド済み HTML を Pages に公開する。

公開完了は **Profile Pages** の deploy ジョブで確認する。リリース後は `git pull --ff-only` で自動コミットを取り込める。タグを直接 push しても自動公開されない。

実行中に main が進んだ場合は最新の main から新しくリリースする。タグ作成後に公開だけが失敗した場合は、既存のタグを移動せず、該当する Profile Pages の実行を再試行する。公開ワークフローが起動しなかった場合は `gh workflow run pages.yml --ref 20261219.42` のように作成済みのタグを指定する。
