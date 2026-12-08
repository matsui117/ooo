# 補足資料：VSCodeでの操作方法

[目次に戻る](../README.md#補足資料の目次) ｜ [演習で使用する参考資料](../exercise-workflow.md)

> **この資料の目標**　VSCodeのソース管理とエディターを使い、作業ブランチを作成して変更をGitHubに送れるようになる。

## 事前準備

PCにGitとVSCodeをインストールし、Gitのユーザー名・メールアドレスを設定します。GitHubへのサインインを求められたら、演習に使うアカウントで認証します。[GitHub-studyのインストールと初期設定](https://github.com/study-team-117/Github-study/blob/main/docs/00-install.md)

この資料では、VSCodeに組み込まれているソース管理、エディター、ターミナルを使います。拡張機能の追加は不要です。

作業ブランチをpushしたらブラウザでGitHubを開き、[PR作成・Reviewerの設定・レビュー・マージ](../04-reviewer.md)を行います。Collaboratorの招待と権限設定もブラウザで行います。[Collaboratorの設定](../02-collaborator.md) ｜ [権限の設定](../03-permissions.md)

PC上のフォルダーから新しく始める場合は、[VSCodeからのリポジトリ作成と公開](vscode-publish.md)を参照してください。

## リポジトリをcloneする

### VSCodeの標準機能を使う

1. GitHubで対象のリポジトリを開き、**Code → HTTPS** からURLをコピーします。
2. VSCodeの **表示 → コマンド パレット** で **Git: Clone** を選び、URLを貼り付けます。
3. 保存先の親フォルダーを選び、クローン完了後に **Open** を押します。エクスプローラーにファイルが表示され、左下でブランチ名を確認できれば準備完了です。

### ターミナルを使う

上の手順1でコピーしたHTTPSのURLを使います。PCのターミナル（VSCodeでは **ターミナル → 新しいターミナル**）で、保存先の親フォルダーに移動してから次を実行します。`コピーしたURL` と `リポジトリ名` は実際のURLとフォルダー名に置き換えます。

```sh
git clone コピーしたURL
cd リポジトリ名
code .
```

`git clone` でリポジトリのフォルダーが作成されます。`cd リポジトリ名` でそのフォルダーに移動し、`code .` で現在のフォルダーをVSCodeで開きます。`code` コマンドが使えない場合は、VSCodeの **ファイル → フォルダーを開く** から同じフォルダーを選びます。

| コマンド | 用途 |
|---|---|
| `ls` | 現在のフォルダーにあるファイルやフォルダーを一覧表示する |
| `pwd` | 現在のフォルダーのパスを表示する |
| `cd ..` | 1つ上の親フォルダーに移動する |

[GitHub-studyのGit・GitHubの基本操作](https://github.com/study-team-117/Github-study/blob/main/docs/01-basic.md#1-4-リポジトリをpcにcloneする)

## ブランチを作成・切り替える

**標準機能**

1. ソース管理で未コミットの変更がないことを確認します。左下のブランチ名から `main` に切り替え、ソース管理の **… → Pull** で更新します。
2. 左下のブランチ名をクリックし、**Create new branch...** を選んで `exercise/member-a` と入力します。
3. 左下の表示で、作業ブランチに切り替わったことを確認します。この時点ではブランチはPC上にあり、「コミット・push・pull」の手順でGitHubに送ります。
4. 別のブランチへ移るときは、左下のブランチ名をクリックして一覧から選びます。切り替え後は左下の表示を確認します。

### ブラウザで作成・更新したブランチをローカルで確認する

クローン済みのリポジトリのフォルダーで、未コミットの変更がないことを確認してから実行します。`exercise/member-a` は確認したいブランチ名に置き換えます。

```sh
git fetch origin
git switch exercise/member-a
git pull --ff-only
```

- `git fetch origin` はGitHub上のブランチの最新情報を取得します。作業中のファイルは切り替わりません。
- `git switch` で確認したいブランチに切り替えます。ローカルにまだブランチがなく、`origin` に同名のブランチがある場合は、それを追跡するローカルブランチが作成されます。
- `git pull --ff-only` で、切り替えたブランチにGitHub上の更新を取り込みます。ローカルとGitHubの履歴が分かれている場合は停止するので、チームで取り込み方を確認します。

## ファイルを編集する

**標準機能**

1. エクスプローラーから担当ファイルを開き、編集して保存します。
2. **ソース管理** の **Changes** でファイルを選び、差分を確認します。実行できる環境がある場合は、対象のプログラムも実行して確認します。

## コミット・push・pull

**標準機能**

1. **ソース管理** で対象ファイルの **+** を押してステージし、**Staged Changes** に対象ファイルがあることを確認します。
2. メッセージを入力し、**Commit** を押します。ここでPC上に変更が記録されます。
3. 初回は **Publish Branch** を押して、共有先の `origin` にブランチを公開します。2回目以降は **… → Push** でコミットを送ります。
4. GitHubで同じ作業ブランチを開き、変更が届いたことを確認します。

マージ後にローカルの `main` を更新するには、作業中の変更がないことを確認して `main` に切り替え、ソース管理の **… → Pull** を選びます。

## コンフリクトを解消する

**標準機能**

1. ソース管理で作業中の変更がないことを確認します。`main` に切り替え、**… → Pull** で最新の変更を取り込みます。
2. PRの作業ブランチに戻ります。共有ブランチなら先に **Pull** で更新します。
3. コマンドパレットで **Git: Merge Branch...** を選び、`main` を指定します。競合があればマージが途中で止まります。
4. ソース管理の **Merge Changes** に表示されたファイルを開き、**Resolve in Merge Editor** を選びます。**Current** が作業ブランチ側、**Incoming** が `main` 側です。両方の変更の意図を確認し、**Result** に残す内容を整えます。
5. **Complete Merge** を押し、競合したすべてのファイルで繰り返します。ステージされた内容を確認してマージコミットを作成し、**Push** します。
6. GitHubのPRを開き、コンフリクトが解消され、差分が意図した内容になっていることを確認します。差分が変わった場合は再レビューを依頼します。

## PRをVSCodeで扱う場合（任意）

GitHubが提供する **GitHub Pull Requests** 拡張機能を追加すると、VSCodeからもPRの作成とレビューができます。演習ではブラウザの手順で進められるため、拡張機能の導入は任意です。[VSCode公式資料のPR操作手順](https://code.visualstudio.com/docs/sourcecontrol/github)

## 参考資料

- [GitHub-study 02 ブランチの操作](https://github.com/study-team-117/Github-study/blob/main/docs/02-branch.md)
- [GitHub-study 03 チーム開発の基本](https://github.com/study-team-117/Github-study/blob/main/docs/03-team.md)
- [GitHub-study 04 トラブルシューティング](https://github.com/study-team-117/Github-study/blob/main/docs/04-troubleshooting.md)
- [VSCodeのソース管理](https://code.visualstudio.com/docs/sourcecontrol/overview)
- [VSCodeでGitHubを使う](https://code.visualstudio.com/docs/sourcecontrol/github)

[目次に戻る](../README.md#補足資料の目次) ｜ [演習で使用する参考資料](../exercise-workflow.md)
