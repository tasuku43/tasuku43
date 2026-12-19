<!-- Generated from content/resume.yaml. Edit the YAML and run python build.py. -->
# 職務経歴書

## 基本情報

- 氏名: 山下 祐
- SNS:
  - [GitHub](https://github.com/tasuku43)（継続的に保守しているOSS / 公開成果物）
  - [X](https://x.com/task2021)
  - [Zenn](https://zenn.dev/tasteck)（OSS・開発改善に関する技術記事執筆）

## 職務要約

ソフトウェアエンジニアとしては2019年にPHPのバックエンド開発から始め、2025年4月からSREとして、EKS上で動くサービスの信頼性、リリース、クラウド費用を担当しています。

強みは、遅さや不具合の原因を計測で突き止めることと、直した結果を共通の基盤や運用の仕組みとして残すことです。調査や検証ではClaude Codeを日常的に使い、多くの仮説を短い期間で確かめています。

## 主な実績

### 信頼性とリリース

- リリース途中で数分〜30分超停止する事象の原因をaws-load-balancer-controllerの既知の不具合と特定し解消。以降**約140回**のリリースで再発なし
- 数百Pod規模のローリングアップデートを区間別に計測して改善し、順調な回の所要時間を約4分から約1.4分に短縮。見積もりで約10分かかっていた全展開後のロールバックは、本番での計測で**約1分半〜3分**（[記事](https://zenn.dev/kubell/articles/24ee426fe76eca)）
- リリース中の異常を検知して自動停止・自動ロールバックする仕組みを導入。本番で検知のみの観測期間を置いて判定基準を調整し、自動停止、自動ロールバックの順に段階的に有効化

### FinOps

- AWS費用の予測モデルを、**300通り以上**の候補のバックテストで比べて作成し、運用中。過去19か月のバックテストでは**18〜19か月**で予実差**±10%以内**（[記事](https://zenn.dev/kubell/articles/95d72bb4606dfa)）
- 予算の項目ごとに計画額と実績を毎日自動で集計するダッシュボードを作成し、各項目の担当チームへ共有

### CI/CD

- マルチアーキテクチャのコンテナイメージのビルドを見直し、本番のビルド時間を8〜9分から約3分に短縮
- フロントエンドのE2Eテストを開発チームと分担して改善し、約9〜11分から約3分に短縮（Dockerイメージの取得の廃止と、ワークフローの不要な処理の削減）。診断と移行の手順をまとめ、ほかのチームが使えるよう共有

### AI活用と開発者体験

- Claude CodeをKubernetes上で動かす実行基盤を構築。スキルやプラグインをコンテナイメージに入れ、セットアップ用のプラグインを配布し、チームごとに同じ構成を再現できる仕組みを用意。SREの定期レポートがこの基盤上で稼働
- HTTPサービス向けの言語に依存しないHelmチャート、共通のGitHub Actions、Claude Codeのプラグインをまとめたスターターキットを作成し、開発チームへ紹介。社内の標準的な構成として定着しつつあり、既存のマニフェストリポジトリもこの構成への移行が進行中

### チーム運営

- グループの運営の形を作成。部長との週次の定例を始め、スプリントの進め方を手順にして当番で回せるようにし、目標の進み具合を毎月確認する場を設置
- グループの3年間の目標と戦略の叩き台を作成し、メンバーに試してもらって直したうえで、目標4つと戦略12本について部長とメンバーの合意を形成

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

職能横断型のチームで、要件定義から運用までを担当。Kubernetesのデプロイメント分割による認証の可用性向上、バリューストリームマッピングによる開発プロセスの可視化。

#### モバイル管理画面チーム（2022年10月 ~ 2023年5月）

職能横断型のチームで、要件定義から運用までを担当。ヘキサゴナルアーキテクチャの導入、エンドポイント単位の自動テスト基盤、OpenAPIからのコード生成による保守性と開発速度の向上（関連: [登壇](https://speakerdeck.com/kubell_hr/250508-yamashita)）。

#### PHP部（2019年12月 ~ 2022年9月）

PHP 7.3から8.0へのバージョンアップと、それに伴うCIの改善を担当。PHPStanの導入を主導し、リリースから11年経ったアプリケーションのコード品質を改善（関連: [登壇](https://speakerdeck.com/tasuku43/php-conference-japan-2022)、[記事](https://creators-note.chatwork.com/entry/2022/05/24/084828)）。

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
