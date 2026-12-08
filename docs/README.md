# 12.2 GitHubを使ったチーム開発

[お品書きに戻る](../README.md#お品書き)

> **この教材の目標**　チームで共有するリポジトリを用意し、各メンバーが作業ブランチで変更を作り、レビューを経て `main` に取り込めるようになる。

## リポジトリの概要

12月2日の学習で使う、GitHubを用いたチーム開発の補足教材です。

## 学習目標

- チームで使うリポジトリを作成し、公開範囲と初期ファイルを選べる。
- メンバーをCollaborator（共同作業者）として招待し、参加状況と権限を確認できる。
- 作業ブランチからPRを作成し、別のメンバーのレビューを経て `main` にマージできる。

## 補足資料の目次

| 章番号 | タイトル | 学習内容 |
|---|---|---|
| 01 | [リポジトリの作成](01-repository.md) | リポジトリ名、公開範囲、README・.gitignore・Licenseの設定 |
| 02 | [Collaboratorの設定](02-collaborator.md) | メンバーの招待、承認、参加状況の確認 |
| 03 | [権限の設定](03-permissions.md) | 所有者と共同作業者の権限、`main` に取り込むルール |
| 04 | [Reviewerの設定](04-reviewer.md) | PRの作成、レビュー依頼、修正、マージ |

- [補足資料：VSCodeでの操作方法](supplement/vscode.md)
- [補足資料：VSCodeからのリポジトリ作成と公開](supplement/vscode-publish.md)
- [補足資料：Organizationの作成と管理](supplement/organization.md)

## 操作方法の対応表

チームの設定はGitHubのブラウザ画面で行います。ブランチ操作、編集、変更の反映、コンフリクト解消は、ブラウザとVSCodeから選べます。PRの作成とレビューにはブラウザを使えます。VSCodeで行う場合は、任意でGitHub Pull Requests拡張機能を使えます。

## 演習

課題1・2は当日の演習です。Pythonの商品購入システムを題材に、PRと相互レビュー、コンフリクトの解消に取り組みます。

- [チーム開発演習と課題](../exercise/README.md)
- [演習で使用する参考資料](exercise-workflow.md)

## 参考資料

- [GitHub-study](https://github.com/study-team-117/Github-study)
- [GitHub-study 03 チーム開発の基本](https://github.com/study-team-117/Github-study/blob/main/docs/03-team.md)
- [GitHub Docs](https://docs.github.com/ja)
