<!-- Generated from content/resume.yaml. Edit the YAML and run python build.py. -->
# 職務経歴書

## 基本情報

- 氏名: 山下 祐
- SNS:
  - [GitHub](https://github.com/tasuku43)（継続的に保守しているOSS / 公開成果物）
  - [X](https://x.com/task2021)
  - [Zenn](https://zenn.dev/tasteck)（OSS・開発改善に関する技術記事執筆）

## 職務要約

2019年12月に株式会社kubell（旧Chatwork株式会社）に入社し、PHP部でPHPのバージョンアップ、静的解析の導入、CIの改善を担当しました。その後、職能横断型のチームで、管理画面と認証機能の設計から運用までを担当しました。2025年4月からはSREグループで、EKS基盤の運用、リリースの安全性の向上、クラウド費用の予実管理を担当しています。

## 主な実績

### 信頼性とリリース

- リリース途中で数分〜30分超停止する事象の原因をaws-load-balancer-controllerの既知の不具合と特定し解消。以降**約140回**のリリースで再発なし
- 数百Pod規模のローリングアップデートを区間別に計測して改善し、順調な回の所要時間を約4分から約1.4分に短縮。見積もりで約10分かかっていた全展開後のロールバックは、本番での計測で**約1分半〜3分**（[記事](https://zenn.dev/kubell/articles/24ee426fe76eca)）
- リリース中の異常を検知して自動停止・自動ロールバックする仕組みを導入。本番で検知のみの観測期間を置いて判定基準を調整し、自動停止、自動ロールバックの順に段階的に有効化
- 外部の認証サービスの応答の遅れがアプリケーション全体の処理プロセスを占有し、障害に広がる構造を特定。認証の処理を別のDeploymentに分けてURLのパスごとに振り分け、ほかのチームも数行の追加で同じ分割ができる形にしたうえで段階的に移行（認証チーム）

### FinOps

- AWS費用の予測モデルを、**300通り以上**の候補のバックテストで比べて作成し、運用中。過去19か月のバックテストでは**18〜19か月**で予実差**±10%以内**（[記事](https://zenn.dev/kubell/articles/95d72bb4606dfa)）
- 予算の項目ごとに計画額と実績を毎日自動で集計するダッシュボードを作成し、各項目の担当チームへ共有

### CI/CD

- マルチアーキテクチャのコンテナイメージのビルドを見直し、本番のビルド時間を8〜9分から約3分に短縮
- フロントエンドのE2Eテストを開発チームと分担して改善し、約9〜11分から約3分に短縮（Dockerイメージの取得の廃止と、ワークフローの不要な処理の削減）。診断と移行の手順をまとめ、ほかのチームが使えるよう共有
- 全チームが使うアプリケーションのCIでテスト時間が約4分から約10分に延びた原因を、Xdebugのプロファイルで処理ごとの累積時間から2つ特定して解消。解析の手順はGitHub Actionsから誰でも実行できる形で共有（認証チーム、[登壇](https://speakerdeck.com/tasuku43/php-conference-japan-2024)）

### アプリケーションの設計と品質

- 担当チームも既存画面の置き換えも決まっていない中で、管理画面のバックエンドを、今は作り直さず必要になったときにすぐ直せる形で設計し、実装をリード。乗り換えられない独自フレームワークの上に軽量のルーターを載せ、ヘキサゴナルアーキテクチャで既存コードへの依存を一か所に限定。エンドポイント単位の自動テスト基盤と、OpenAPIからのコード生成を整備（モバイル管理画面チーム、[登壇](https://speakerdeck.com/kubell_hr/250508-yamashita)）
- リリースから11年経ったアプリケーションへのPHPStanの導入を主導。本番で起きたエラーをもとに検知する項目と解析のレベルを決め、既存の**約2万件**のエラーは除外して新しいエラーをCIで止める形で導入し、チームに定着（PHP部、[登壇](https://speakerdeck.com/tasuku43/php-conference-japan-2022)、[記事](https://creators-note.chatwork.com/entry/2022/05/24/084828)）

### AI活用と開発者体験

- Claude CodeをKubernetes上で動かす実行基盤を構築。スキルやプラグインをコンテナイメージに入れ、セットアップ用のプラグインを配布し、チームごとに同じ構成を再現できる仕組みを用意。SREの定期レポートがこの基盤上で稼働
- HTTPサービス向けの言語に依存しないHelmチャート、共通のGitHub Actions、Claude Codeのプラグインをまとめたスターターキットを作成し、開発チームへ紹介。社内の標準的な構成として定着しつつあり、既存のマニフェストリポジトリもこの構成への移行が進行中

## 職務経歴

### 株式会社kubell（旧Chatwork株式会社）: 2019年12月 ~ 現在

#### SREグループ（2025年4月 ~ 現在）

- EKS基盤（Helmfile・Helm・Argo CD）の運用と、CI/CD・IaC（GitHub Actions・Terraform・Atlantis）の改善（関連: [Atlantisの登壇](https://speakerdeck.com/kubell_hr/250729-yamashita)、[Spot Placement Scoreの記事](https://creators-note.chatwork.com/entry/2026/01/07/080000)、[Helmfile READMEの記事](https://creators-note.chatwork.com/entry/2025/12/22/000000_1)）
- リリースの安全性の向上とクラウド費用の予実管理を主担当として推進
- そのほかの主な仕事
  - Aurora MySQLのバージョンアップで、本番の負荷を再現する検証方法を作成し、クエリ結果の一致とレイテンシを確認
  - Aurora MySQLのWriterの負荷の原因調査と、開発チームとの改善
  - 新規に導入するデータベースサービスの統制（権限、監査ログ、暗号鍵）の整備

#### 認証チーム（2023年6月 ~ 2025年3月）

職能横断型のチームで、認証機能の要件定義から運用までを担当。

#### モバイル管理画面チーム（2022年10月 ~ 2023年5月）

職能横断型のチームで、管理画面の要件定義から運用までを担当。バックエンドの設計を起案し、アプリケーションとインフラをリード。

#### PHP部（2019年12月 ~ 2022年9月）

PHP 7.3から8.0へのバージョンアップと、それに伴うCIの改善を担当。PHPStanの導入を主導。

### NECフィールディング株式会社: 2016年4月 ~ 2019年11月

カスタマーエンジニアとして、サーバやPCなどのハードウェア修理作業を担当。

## スキル

- 基盤・信頼性: Kubernetes（EKS）、Helm / Helmfile、Argo CD、AWS（EKS、Aurora MySQL、ALBなど）
- FinOps: AWS Cost Explorer、Amazon QuickSight、Amazon Athena
- CI/CD・IaC: GitHub Actions、Terraform、Atlantis
- 可観測性: Datadog、Amazon CloudWatch
- AI活用: Claude Code、Codex
- 言語: Go、PHP（5年）、TypeScript

## 公開成果物

技術記事・登壇・OSSの一覧と概要は [portfolio.md](./portfolio.md) にまとめています。
