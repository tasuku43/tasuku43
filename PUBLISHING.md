# プロフィールサイトの更新と公開

公開先はこのリポジトリの GitHub Pages。独自ドメインを設定していない場合のURLは次の通り。

- [Resume](https://tasuku43.github.io/tasuku43/)
- [Portfolio](https://tasuku43.github.io/tasuku43/#portfolio)

## 編集するファイル

- `content/resume.yaml` に基本情報、職務要約、実績、職務経歴、スキルを記載する。
- `content/portfolio.yaml` に技術記事、登壇、OSSを記載する。

この2ファイルを編集して `python build.py` を実行する。生成されたルートの `resume.md` と `portfolio.md` は GitHub のプロフィールから読めるように原稿と一緒にコミットする。HTML は同じ YAML から直接生成する。各形式のテンプレートは `site/` にあり、ルートの Markdown を読み込む処理はない。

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

改善前後をグラフにしたい実績には `comparison` を追加する。本文の `{before}` と `{after}` にも同じ数値を使う。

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
3. Deployment branches and tags で **Selected branches and tags** を選び、**Tag** のルールに `[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]` と `[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9].[0-9]` を個別に追加する。連番が2桁になる場合は末尾が `.[0-9][0-9]` のルールも追加する。ブランチだけに制限されているとタグからのデプロイが失敗する。公開を担当する人だけが対象タグを作成できるようにする場合は、タグの Ruleset も設定する。

## リリース

PR と main への push ではテストと `python build.py --check` が走る。生成済み Markdown が古い場合はエラーになるため、再生成して差分をコミットする。公開するコミットを確認してから、公開日を8桁で表した `YYYYMMDD` のタグを作成し、対象タグだけを push する。

```sh
git fetch origin main --tags
git log -1 --oneline origin/main
git tag -a 20261219 origin/main -m "Publish profile 2026-12-19"
git push origin refs/tags/20261219
```

同日中の再公開は `20261219.2`、`20261219.3` のように連番を付ける。既存のタグは移動しない。
タグ名にコミットハッシュや Actions の実行番号を入れる必要はない。Actions の Summary でタグ、コミットの SHA、実行番号、再実行回数を確認できる。
旧形式の `202612.19` や `v1.0.0` は公開対象外。存在しない日付はビルドで拒否する。
[Profile Pages](https://github.com/tasuku43/tasuku43/actions/workflows/pages.yml) がタグのコミットをビルドし、テスト成功後に Pages へ配信する。
GitHub Releases の作成は不要。ロールバックは公開したい過去のコミットに新しい日付タグを付けて行う。
