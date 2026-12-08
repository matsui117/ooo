# 演習で使用する参考資料

[演習の目次に戻る](../exercise/README.md) ｜ [12.2 補足資料の目次](README.md#補足資料の目次)

演習中に操作方法を調べるときは、下の表から作業に合う資料を選んでください。教材内のリポジトリ名・ブランチ名・ファイル名は、チームのリポジトリ・自分の作業ブランチ・担当ファイルに読み替えます。

## 操作別の参照先

| 操作 | GitHub（ブラウザ） | VSCode |
|---|---|---|
| リポジトリを作成する | [12.2 01 リポジトリの作成](01-repository.md#1-1-新規作成画面を開く) | 手元のフォルダーから始める場合は [ローカルリポジトリを作成](supplement/vscode-publish.md#ローカルリポジトリを作成する)し、[GitHubに公開](supplement/vscode-publish.md#publish-to-githubで公開する) |
| Collaborator・権限を設定する | [招待](02-collaborator.md#2-2-所有者がメンバーを招待する)・[承認](02-collaborator.md#2-3-招待を受けた人が承認する)・[権限の確認](03-permissions.md#3-1-個人アカウントのリポジトリ) | ブラウザで操作 |
| 共有リポジトリを開く | [招待先のアカウントでアクセスする](02-collaborator.md#2-3-招待を受けた人が承認する) | [事前準備](supplement/vscode.md#事前準備)・[clone](supplement/vscode.md#リポジトリをcloneする) |
| ブランチを作成・切り替えする | [12.2 04 PRを作ってレビューを依頼する（手順1〜2）](04-reviewer.md#4-2-prを作ってレビューを依頼する) | [ブランチを作成・切り替える](supplement/vscode.md#ブランチを作成切り替える) |
| ファイルを編集する | [GitHub-study 01 ブラウザからファイルを編集する](https://github.com/study-team-117/Github-study/blob/main/docs/01-basic.md#1-3-ブラウザからファイルを編集する) | [ファイルを編集する](supplement/vscode.md#ファイルを編集する) |
| コミット・push・pull | [GitHub-study 01 ブラウザで編集・コミットする](https://github.com/study-team-117/Github-study/blob/main/docs/01-basic.md#1-3-ブラウザからファイルを編集する)。コミットはGitHub上の作業ブランチに反映されます。 | [コミット・push・pull](supplement/vscode.md#コミットpushpull) |
| PRを作成し、Reviewerを設定する | [12.2 04 PRを作ってレビューを依頼する](04-reviewer.md#4-2-prを作ってレビューを依頼する) | [PRをVSCodeで扱う場合（任意）](supplement/vscode.md#prをvscodeで扱う場合任意) |
| レビュー・マージする | [レビューを送信する](04-reviewer.md#4-3-レビューを送信する)・[マージして結果を確認する](04-reviewer.md#4-4-マージして結果を確認する) | [PRをVSCodeで扱う場合（任意）](supplement/vscode.md#prをvscodeで扱う場合任意) |
| コンフリクトを解消する | [GitHub-study 04 GitHubのブラウザでPRの競合を解消する](https://github.com/study-team-117/Github-study/blob/main/docs/04-troubleshooting.md#githubのブラウザでprの競合を解消する) | [コンフリクトを解消する](supplement/vscode.md#コンフリクトを解消する) |
| Issuesで作業を管理する | [GitHub-study 06 Issueの作成・担当者の設定・PRとの紐付け](https://github.com/study-team-117/Github-study/blob/main/docs/06-features.md#6-2-github-issuesタスクバグを管理する)・[Issueに紐付くブランチを作る](#issueに紐付くブランチを作る) | ブラウザで操作 |

ブラウザでファイルを編集する例では `main` にコミットしています。演習では、編集前に自分の作業ブランチを選び、そのブランチにコミットします。

## 演習での動作確認

- **課題1**は、PRを作る前に担当関数を個別に実行し、戻り値を確認します。[課題1の確認用の入力と戻り値](../exercise/01-review/README.md#実行結果の例)
- **課題2**のPRをそろえてからマージする順番と、コンフリクト解消後の再実行は、[課題2の進め方](../exercise/README.md#3-課題2コンフリクト)を参照してください。解消後の作業ブランチで確認した結果はPRに記録します。
- **課題1・2のマージ後**は、[ローカルの `main` を更新](supplement/vscode.md#コミットpushpull)し、[統合後のプログラムを実行](../exercise/README.md#プログラムの実行環境)します。

ブラウザで編集・コンフリクト解消を行った場合は、[対象ブランチをローカルに取り込んで](supplement/vscode.md#ブラウザで作成更新したブランチをローカルで確認する)から実行します。ブラウザだけで作業する場合は、実行できるチームメンバーに動作確認を依頼し、結果をPRに記録します。

### コンフリクト解消後にPRの差分がなくなった場合

**Files changed** で `main` との差分がなくなったら、必要な変更がすでに `main` にあるか、消えたのがチームで採用しないと決めた変更だけかを確認します。取り込む変更が残っていなければ、理由をPRにコメントし、**Close pull request** で閉じます。残すべき変更が消えていた場合は、作業ブランチで修正し、動作を確認してから再レビューを依頼します。

## Issueに紐付くブランチを作る

課題3では、Issueの右側の **Development → Create a branch** を選び、作業するリポジトリとブランチ名を確認して、最新の `main` からブランチを作ります。作成したブランチはIssueの **Development** で確認できます。着手やレビュー待ちなどの進捗は、Issueのコメントで共有します。
