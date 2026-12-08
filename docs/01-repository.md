# 01 リポジトリの作成

[目次に戻る](README.md#補足資料の目次) ｜ [02 Collaboratorの設定 →](02-collaborator.md)

> **この章の目標**　チームで使うリポジトリを作り、所有者、公開範囲、初期ファイルを確認できるようになる。

PC上のフォルダーから始める場合は、[VSCodeからのリポジトリ作成と公開](supplement/vscode-publish.md)を参照してください。

## 1-1. 新規作成画面を開く

GitHubにログインし、右上の **+ → New repository** を選びます。直接開く場合は [New repository](https://github.com/new) にアクセスします。自分のプロフィールの **Repositories** タブにある緑色の **New** ボタンからも作成画面を開けます。画像をクリックすると拡大できます。

<a href="../images/screenshots/01-repository-new.png"><img src="../images/screenshots/01-repository-new.png" alt="GitHubのRepositoriesタブで、右側の緑色のNewボタンを赤枠で示した画面" width="520"></a>

1. **Owner** に、作成者の個人アカウントを選びます。Organization（組織）のリポジトリを作る場合は、所属先の方針を確認してから所有者を選びます。
2. **Repository name** に `team-practice` と入力します。名前は同じ所有者の中で重複しないものにします。チームで使う名前は、英小文字とハイフンでそろえると入力しやすくなります。
3. **Description** は任意です。例として「チーム開発練習用」と入力できます。

<a href="../images/screenshots/01-repository-general.png"><img src="../images/screenshots/01-repository-general.png" alt="新規リポジトリ作成画面のGeneral欄で、Owner、Repository name、Descriptionの入力箇所を赤枠で示した画面" width="520"></a>

## 1-2. 公開範囲を選ぶ

| 公開範囲 | 誰が閲覧できるか | 選ぶ場面 |
|---|---|---|
| **Public** | 誰でも閲覧できます。 | チームで公開に合意している成果物を共有するとき |
| **Private** | 所有者と、アクセス権を付与されたユーザーが閲覧できます。 | 授業やチーム内で練習するとき |

この練習では **Private** を選びます。Publicを選んでも、誰でも直接pushできるわけではありません。編集できる人は次章以降で確認します。公開範囲にかかわらず、パスワードやAPIキーはコミットしないでください。

下の **Configuration** の画像は、1-2の公開範囲と1-3の初期ファイルの設定箇所を示しています。画像では **Public**、**Add README** は **Off** です。今回の演習では、**Choose visibility** を **Private** に切り替え、**Add README** を **On** にしてください。

<a href="../images/screenshots/01-repository-configuration.png"><img src="../images/screenshots/01-repository-configuration.png" alt="Configuration欄で、公開範囲のPublic、Add READMEのOff、.gitignore、ライセンス、Create repositoryボタンを赤枠で示した画面" width="520"></a>

## 1-3. 初期ファイルを設定する

| 項目 | 役割 | 今回の選択 |
|---|---|---|
| **Start with a template** | テンプレートから、あらかじめ用意されたファイルやフォルダー構成を引き継いで作成します。 | **No template** を選びます。 |
| **Add README** | `README.md` にプロジェクトの目的や使い方を書きます。 | **On** にします。最初のコミットが作成され、すぐにcloneできます。 |
| **Add .gitignore** | Gitでまだ追跡していないファイルのうち、管理対象から外すものを指定します。 | READMEだけの練習では **No .gitignore** を選びます。開発する言語が決まっていれば、対応するテンプレート（例：Python）を選べます。 |
| **Add license** | コードの利用・改変・再配布に関する条件を示します。 | **No license** を選びます。公開する成果物では、授業やチームの方針を確認してから決めます。 |

※ すでにPCにGitの履歴があり、それを初めてpushする場合は、GitHub側でREADMEなどの初期ファイルを追加せず、空のリポジトリを作成すると履歴の衝突を避けられます。

## 1-4. 作成後の画面を確認する

**Create repository** を押し、**Code** タブで次を確認します。

- 画面上部に `所有者/team-practice` と **Private** が表示されている。
- ブランチの一覧で既定のブランチ（この教材では `main`）を選べる。
- ファイル一覧に `README.md` が表示され、下に本文が表示されている。追加を選んだ場合は `.gitignore` や `LICENSE` も確認する。
- 緑色の **Code** メニューからclone用のURLを確認できる。[VSCodeでcloneする手順](supplement/vscode.md#リポジトリをcloneする)

<a href="../images/screenshots/01-repository-created.png"><img src="../images/screenshots/01-repository-created.png" alt="作成後のteam-practiceのCodeタブで、Private、main、README.md、Codeボタンを赤枠で示した画面" width="520"></a>

[既存教材のリポジトリ作成手順](https://github.com/study-team-117/Github-study/blob/main/docs/01-basic.md#1-2-githubでリポジトリを作成する)

[目次に戻る](README.md#補足資料の目次) ｜ [02 Collaboratorの設定 →](02-collaborator.md)
