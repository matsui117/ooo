# 02 Collaboratorの設定

[← 01 リポジトリの作成](01-repository.md) ｜ [目次に戻る](README.md#補足資料の目次) ｜ [03 権限の設定 →](03-permissions.md)

> **この章の目標**　メンバーを招待し、相手が招待を承認してリポジトリにアクセスできることを確認する。

## 2-1. Collaboratorとは

**Collaborator（共同作業者）** は、リポジトリで一緒に作業するためにアクセス権を付与されたユーザーです。個人アカウントが所有するPrivateリポジトリでは、招待を承認したCollaboratorはリポジトリを閲覧・cloneし、作業ブランチをpushできます。

## 2-2. 所有者がメンバーを招待する

画像をクリックすると拡大できます。

1. `team-practice` を開き、**Settings** タブを選びます。

   <a href="../images/screenshots/02-collaborator-01-settings.png"><img src="../images/screenshots/02-collaborator-01-settings.png" alt="team-practiceのCode画面でSettingsタブを示した画像" width="520"></a>

2. 左側の **Access** 欄で **Collaborators** を選びます。画面によっては **Collaborators and teams** などと表示されます。

   <a href="../images/screenshots/02-collaborator-02-collaborators.png"><img src="../images/screenshots/02-collaborator-02-collaborators.png" alt="SettingsのAccess欄でCollaboratorsを示した画像" width="520"></a>

3. **Manage access** 欄で **Add people** を押します。

   <a href="../images/screenshots/02-collaborator-03-add-people.png"><img src="../images/screenshots/02-collaborator-03-add-people.png" alt="Manage access欄のAdd peopleボタンを赤枠で示した画面" width="520"></a>

4. **Find people** 欄に相手のGitHubユーザー名を入力し、検索結果が本人のものと一致することを確認して選びます。

   <a href="../images/screenshots/02-collaborator-04-search.png"><img src="../images/screenshots/02-collaborator-04-search.png" alt="Add peopleダイアログのFind people検索欄を赤枠で示した画面" width="520"></a>

5. 選んだ相手を確認して、緑色の **Add** ボタンを押します。アクセス一覧に招待中の相手が表示されます。

   <a href="../images/screenshots/02-collaborator-05-selected.png"><img src="../images/screenshots/02-collaborator-05-selected.png" alt="選択したユーザーと緑色のAddボタンを赤枠で示した画面" width="520"></a>

## 2-3. 招待を受けた人が承認する

1. 招待先のGitHubアカウントでログインします。
2. GitHubから届いた招待メールを開き、**View invitation** などのリンクを押します。メールが見つからない場合は迷惑メール欄を確認し、所有者に招待リンクを共有してもらいます。
3. 招待元とリポジトリ名を確認し、**Accept invitation** を押します。
4. リポジトリの **Code** タブを開き、`README.md` が見えることを確認します。

## 2-4. 招待状況を確認する

所有者は **Settings → Collaborators** に戻り、メンバーがアクセス一覧に表示され、招待中の **Pending Invite** 表示が消えたことを確認します。

**Pending Invite** は、招待がまだ承認されていない状態です。表示の隣にあるコピーアイコンを押すと、招待リンクを取得できます。行の右端にあるゴミ箱アイコンから、保留中の招待を取り消せます。

<a href="../images/screenshots/02-collaborator-06-pending.png"><img src="../images/screenshots/02-collaborator-06-pending.png" alt="Manage access欄でPending Inviteと隣のコピーアイコン、右端のゴミ箱アイコンを赤枠で示した画面" width="520"></a>

| 状況 | 確認すること |
|---|---|
| **Pending Invite** のまま | 相手が招待先のアカウントでログインして承認したか確認します。 |
| 招待が見つからない、または期限切れ | ユーザー名を照合します。必要に応じて保留中の招待を取り消し、招待し直します。 |
| Privateリポジトリが404になる | アカウント、招待の承認状況、リポジトリのURLを確認します。 |
| メンバーがチームを離れた | 所有者がアクセス一覧から対象ユーザーを確認し、必要に応じて **Remove** で権限を外します。 |

[GitHub Docsの招待手順](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/inviting-collaborators-to-a-personal-repository)

[← 01 リポジトリの作成](01-repository.md) ｜ [目次に戻る](README.md#補足資料の目次) ｜ [03 権限の設定 →](03-permissions.md)
