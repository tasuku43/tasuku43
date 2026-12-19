<!-- Generated from content/portfolio.yaml. Edit the YAML and run python build.py. -->
# 📁 ポートフォリオ

> [!TIP]
> 職務経歴やスキルの概要については [resume.md](./resume.md) にてご紹介しています。

## 📝 技術記事

### SRE・クラウド
- [K8sで数百Podのローリングアップデートを、最悪30分超から約2分に縮めるまでにやったこと全部](https://zenn.dev/kubell/articles/24ee426fe76eca)（Zenn kubell、2026年12月）  
  リリース時のPodの入れ替えを区間ごとに測り、ALBへの登録待ち、起動時のファイルコピー、旧Podの停止待ちを縮めた記録
- [AWSのコスト予測で±5%を目指してClaude Codeと300通り試したら、単純なモデルに落ち着いた](https://zenn.dev/kubell/articles/95d72bb4606dfa)（Zenn kubell、2026年12月）  
  AWS費用の予測モデルを、過去の実績に当てるバックテストで300通り以上比べて選んだ記録
- [スポットインスタンスの可用性をSpot Placement Scoreで事前評価する](https://creators-note.chatwork.com/entry/2026/01/07/080000)（kubell Creator's Note、2026年1月）
- [SREグループにおけるJiraタスク可視化の取り組み](https://creators-note.chatwork.com/entry/2025/09/09/115740)（kubell Creator's Note、2025年9月）
- [Datadog Workflow Automationを使って「当日」と「翌日」のオンコール当番をチャットツールに通知する](https://creators-note.chatwork.com/entry/2025/06/26/180650)（kubell Creator's Note、2025年6月）

### AI活用・開発者体験
- [Claude Code の Bash permissions を YAML とテストで育てる cc-bash-guard を作りました](https://zenn.dev/tasteck/articles/570ea1210dd356)（Zenn、2026年4月）
- [Claude Code の permissions を効かせるには、CLI の正規形を決めるとやりやすかった](https://zenn.dev/tasteck/articles/827af3cbe31a5b)（Zenn、2026年4月）
- [チケット／作業場／cmuxを1:1対応させて、並行タスクを迷わない状態にするCLI「kra」](https://zenn.dev/tasteck/articles/59f56f67aa5584)（Zenn、2026年3月）
- [Claude Code のためのコンテキスト設計で実現した Helmfile README の大量生成](https://creators-note.chatwork.com/entry/2025/12/22/000000_1)（kubell Creator's Note、2025年12月）

### PHP
- [リリースして11年経過したPHPアプリケーションにPHPStanを導入した](https://creators-note.chatwork.com/entry/2022/05/24/084828)（kubell Creator's Note、2022年5月）

---

## 🎤 登壇実績

既存システムやCIのボトルネックを可視化し、改善を開発基盤やチームの運用に近づける取り組みを中心に発表しています。

- [Atlantisのジョブ実行状況を見えるようにした話](https://speakerdeck.com/kubell_hr/250729-yamashita)（[After SRE NEXT 2025 LT&交流 Night](https://chatwork.connpass.com/event/362004/)、2025年7月）  
  Atlantisのジョブの実行状況を表示する画面をALBのセキュリティグループで社内からのアクセスに限って公開し、開発チームがplan/applyの進捗を確かめられるようにした取り組み
- [既存の開発資産を活かしながら、《新規開発コスト抑制》と《開発体験向上》を両立する拡張アーキテクチャ事例](https://speakerdeck.com/kubell_hr/250508-yamashita)（[技術的負債への向き合い PHP編](https://codmon.connpass.com/event/347561/)、2025年5月）  
  PHPベースの独自Webフレームワークを拡張し、PSR準拠化やテスト基盤の整備で保守性と開発効率を改善した事例
- [Xdebug Profileを使ったCIのボトルネック解析](https://speakerdeck.com/tasuku43/php-conference-japan-2024)（[PHP Conference Japan 2024](https://phpcon.php.gr.jp/2024/)）  
  テストケースの多いCIで、Xdebug Profileを使ってメソッド単位で遅い処理を特定する手法
- [リリースして11年経過したPHPアプリケーションにPHPStanを導入した](https://speakerdeck.com/tasuku43/php-conference-japan-2022)（[PHP Conference Japan 2022](https://phpcon.php.gr.jp/2022/)、[動画](https://www.youtube.com/watch?v=NTw0gxIAYNw)）  
  11年もののPHPコードベースにPHPStanを導入し、開発チームに定着させるまでの工夫と成果

---

## 👨‍💻 OSS活動

個人OSSでは、見えにくい依存関係や作業状態を扱いやすい形にし、手作業や個人技になりやすい開発ワークフローを道具として残すことを重視しています。

### 現在継続的にメンテしているOSS

### [artifact-pages](https://github.com/artifact-pages/artifact-pages)

> Git Artifact Pages turns Git-managed static artifacts into searchable, browsable websites.

Gitで管理しているHTMLのレポートや設計文書、図などの静的な成果物を、検索・閲覧できるサイトとして公開する仕組み。リクエストの経路にアプリケーションサーバーを置かず、Gitの内容をそのまま静的に配信します。配信先はAWS（S3 + CloudFront）とCloudflare（R2）から選べます。公開デプロイは [artifact-pages.dev](https://artifact-pages.dev) で動いています。

- **使用言語**: TypeScript / JavaScript、Go、HCL（Terraform）
- **主な特徴**: 公開用CLI、GitHub Actions（publish / preview / registry / app-deploy）、AWSとCloudflare向けのTerraformモジュール（Terraform Registryで公開）、サイト横断の検索とナビゲーション
- **サイト（日本語）**: [artifact-pages.dev/ja](https://artifact-pages.dev/ja)
- **ガイド**: [artifact-pages.dev/guide](https://artifact-pages.dev/guide)
<br><br>

### [tasuku43/kra](https://github.com/tasuku43/kra)

> Ticket-driven local workspaces with per-task Git worktrees and optional cmux workspace mapping.

チケット駆動のローカル開発ワークスペース運用を支援するCLI。タスクごとに分離したワークスペースを作成し、必要なリポジトリだけをGit worktreeで接続しながら作業を進められます。完了時は `archive/` に安全に退避でき、`cmux` と組み合わせることで ticket / workspace / terminal workspace を揃えた運用を実現します。

- **使用言語**: Go
- **主な特徴**: タスク単位のワークスペース管理、Git worktree の選択的な接続、`archive/` を前提にしたライフサイクル運用、`cmux` 連携
- **紹介記事**: [チケット／作業場／cmuxを1:1対応させて、並行タスクを迷わない状態にするCLI「kra」](https://zenn.dev/tasteck/articles/59f56f67aa5584)
<br><br>

### [tasuku43/gion](https://github.com/tasuku43/gion)

> Task workspaces as code, with guardrails. Built on Git worktrees: define a YAML inventory, then plan/apply to reconcile safely.

Git worktree ベースの task workspaces as code ツール。YAML マニフェストを正本にして `plan/apply` で差分を確認しながら、ワークスペースの一括作成・削除を安全に扱えます。PRレビュー、issue調査、再現環境の切り出しなど、複数リポジトリにまたがる作業を宣言的に管理できるようにしています。

- **使用言語**: Go
- **主な特徴**: YAML による宣言的管理、差分確認を前提にした一括作成・削除、削除リスクの可視化、GitHub PR / issue 起点のワークスペース作成
- **紹介記事**: [Git worktreeを宣言的に管理するCLI「gion」を作りました](https://zenn.dev/tasteck/articles/50ecb1926a26a9)
<br><br>

### 過去に公開したOSS

現在は主に `kra` と `gion` のメンテナンスに注力しており、以下はこれまでに公開してきたOSSです。

### [tasuku43/php-mermaid-class-diagram](https://github.com/tasuku43/php-mermaid-class-diagram)

> Generate Mermaid-js class diagram from php code.  
> This tool focuses on the relationships between classes and omits the details of class internals at this stage.

PHPコードからMermaid.jsのクラス図を生成するツール。

- **使用言語**: PHP
- **紹介記事**: [[PHP]コードからmermaidjsのクラス図を自動生成するツールを作りました](https://zenn.dev/tasteck/articles/41e0fbd5f6888f)
<br>

このツールは、以下の外部プロジェクトのREADMEに掲載されているクラス図の生成に使用された実績があります（※当該プロジェクトの開発には関与していません）：
> [MyIntervals/PHP-CSS-Parser](https://github.com/MyIntervals/PHP-CSS-Parser)
> A Parser for CSS Files written in PHP. Allows extraction of CSS files into a data structure, manipulation of said structure and output as (optimized) CSS.

<br>

### [tasuku43/puml-parser-php](https://github.com/tasuku43/puml-parser-php)

> This package builds AST of class definitions from plantuml files. This package works only with php.

PlantUMLからASTを構築するライブラリ。PlantUMLからPHPコードを生成するツールの基盤として開発。

- **使用言語**: PHP
- **紹介記事**: [[PHP]PlantUMLで定義されたクラス図からコードを自動生成するツールを作成しました](https://zenn.dev/tasteck/articles/e81cd61339dc69)
<br><br>
