# 04 Reviewerの設定

[← 03 権限の設定](03-permissions.md) ｜ [目次に戻る](README.md#補足資料の目次)

> **この章の目標**　Pull Request（PR）でレビューを依頼し、確認・修正を経て変更を `main` に取り込む。

## 4-1. Reviewerとは

**Reviewer（レビュー担当者）** は、PRの変更内容を確認し、コメントや承認を行う人です。リポジトリへのアクセス権は02・03章で設定します。

| 操作 | 役割 |
|---|---|
| **Reviewers** で担当者を指定する | そのPRのレビューを特定の人に依頼する |
| **Rulesets** で承認を必須にする | 適用対象のブランチで、所定の承認数をマージの条件にする |

今回の演習ではRulesetsの設定は任意です。レビュー後にマージするルールはチームで決めて運用します。[03章のブランチ保護の説明](03-permissions.md#3-3-mainに取り込むルールを決める)

## 4-2. PRを作ってレビューを依頼する

画像をクリックすると拡大できます。

1. 招待されたメンバーはGitHubでリポジトリを開き、**Code** タブで `main` を選びます。
2. ブランチのメニューに `docs/note` と入力し、`main` から作業ブランチを作成します。
3. 作業ブランチを選んだ状態で **Add file → Create new file** を開き、`team-note.md` を作ります。「# チーム開発メモ」と、03章で決めたルールを1つ書きます。**Commit changes...** から作業ブランチにコミットします。

   <a href="../images/screenshots/04-reviewer-01-create-file.png"><img src="../images/screenshots/04-reviewer-01-create-file.png" alt="docs/noteでteam-note.mdを新規作成し、Commit changesボタンを押す画面" width="520"></a>

4. コミット後、ブランチが `docs/note` になっていて、`team-note.md` がファイル一覧に表示されることを確認します。

   <a href="../images/screenshots/04-reviewer-02-committed.png"><img src="../images/screenshots/04-reviewer-02-committed.png" alt="コミット後のdocs/noteでteam-note.mdが表示された画面" width="520"></a>

5. GitHubで **Compare & pull request** を押します。表示されない場合は **Pull requests → New pull request** を選びます。取り込み先の **base** を `main`、変更元の **compare** を `docs/note` にします。タイトルと説明に変更内容、確認したことを書き、**Create pull request** を押します。

   <a href="../images/screenshots/04-reviewer-03-open-pr.png"><img src="../images/screenshots/04-reviewer-03-open-pr.png" alt="PRの作成画面でbaseがmain、compareがdocs/noteに設定されている画面" width="520"></a>

6. PR画面の **Reviewers** の歯車を押します。**Find a user** にGitHubユーザー名を入力し、作成者以外のメンバーを選びます。選んだ名前が **Reviewers** に表示されたら、その人にPRのURLを共有します。

   <a href="../images/screenshots/04-reviewer-04-select-reviewer.png"><img src="../images/screenshots/04-reviewer-04-select-reviewer.png" alt="Reviewersの検索欄Find a userと、候補がないときのNothing to showの表示" width="520"></a>

   検索結果が **Nothing to show** の場合は、相手のユーザー名、Collaboratorの招待が承認済みか、対象リポジトリへのアクセス権限があるかを確認します。PRを操作しているアカウントも確認します。[02章の招待状況の確認](02-collaborator.md#2-4-招待状況を確認する)

[VSCodeでブランチを作成する手順](supplement/vscode.md#ブランチを作成切り替える) ｜ [VSCodeで編集する手順](supplement/vscode.md#ファイルを編集する) ｜ [VSCodeでコミット・pushする手順](supplement/vscode.md#コミットpushpull)

## 4-3. レビューを送信する

1. レビュー担当者はPRを開き、**Conversation** で目的と確認方法を読みます。
2. **Files changed** で、意図したファイルだけが変更されているか、記載内容がチームで決めたルールに沿っているかを確認します。気になる行には、行の横に表示される **+** からコメントできます。

   <a href="../images/screenshots/04-reviewer-05-files-changed.png"><img src="../images/screenshots/04-reviewer-05-files-changed.png" alt="Files changedタブでteam-note.mdの差分と右上のSubmit reviewボタンを示した画面" width="520"></a>

3. 差分の上にある **Review changes** を押してレビューの入力画面を開きます。GitHubの画面によっては、このボタンが **Submit review** と表示されます。入力画面（画像では **Finish your review**）でレビュー結果を選び、下部の **Submit review** を押して送信します。

   <a href="../images/screenshots/04-reviewer-06-submit-review.png"><img src="../images/screenshots/04-reviewer-06-submit-review.png" alt="Finish your review画面の3つの選択肢と下部のSubmit reviewボタン。作成者本人のためApproveとRequest changesは無効" width="520"></a>

| 選択肢 | 使う場面 |
|---|---|
| **Comment** | 質問や、承認・修正依頼を伴わない意見を伝える |
| **Approve** | 内容を確認し、取り込んでよいと伝える |
| **Request changes** | 取り込む前に直してほしい点を伝える |

自分が作成したPRで選べるのは **Comment** のみです。**Approve** と **Request changes** は別のメンバーがレビューするときに選べます。

修正が必要な場合、PRを作った人は同じ作業ブランチ `docs/note` で `team-note.md` を編集し、コミットします。既存のPRが更新されるので、コメントに対応内容を返信し、もう一度確認を依頼します。

## 4-4. マージして結果を確認する

権限を持つ担当者はレビュー結果とマージ条件を確認し、PR画面でチームが決めたマージ方法（例：**Merge pull request → Confirm merge**）を選びます。

- PRが **Merged** になり、**Conversation** にレビューが残っていることを確認します。
- リポジトリの **Code** タブで `main` を選び、`team-note.md` を開きます。

PCで作業しているメンバーは、[VSCodeでローカルの `main` を更新する手順](supplement/vscode.md#コミットpushpull)を参照してください。

[既存教材のチーム開発の基本](https://github.com/study-team-117/Github-study/blob/main/docs/03-team.md)

[← 03 権限の設定](03-permissions.md) ｜ [目次に戻る](README.md#補足資料の目次)
