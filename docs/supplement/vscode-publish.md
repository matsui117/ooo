# 補足資料：VSCodeからのリポジトリ作成と公開

[目次に戻る](../README.md#補足資料の目次) ｜ [VSCodeでの操作方法](vscode.md)

PC上のフォルダーから作業を始めるときは、VSCodeの標準機能でローカルリポジトリを作り、GitHubに公開できます。授業でチーム用リポジトリを用意するときは、[ブラウザでの作成手順](../01-repository.md)を基本とします。すでに共有リポジトリがある場合は、そのリポジトリを[clone](vscode.md#リポジトリをcloneする)します。

PCにGitとVSCodeを用意し、Gitの初期設定を済ませます。[GitHub-studyのインストールと初期設定](https://github.com/study-team-117/Github-study/blob/main/docs/00-install.md)

## ローカルリポジトリを作成する

**標準機能**

1. VSCodeの **ファイル → フォルダーを開く** で、プロジェクト用のフォルダーを開きます。
2. **ソース管理** を開き、**Initialize Repository** を押します。対象のフォルダー内にGitのリポジトリが作られます。
3. `README.md` など必要なファイルを作成し、[コミットの手順](vscode.md#コミットpushpull)に沿って最初のコミットを作ります。

すでにGitHubにチームのリポジトリがある場合は、[cloneの手順](vscode.md#リポジトリをcloneする)に進みます。

## Publish to GitHubで公開する

**標準機能**

1. GitHubにまだ共有先がないローカルリポジトリを開き、**ソース管理** の **Publish to GitHub** を押します。コマンドパレットからも **Publish to GitHub** を選べます。
2. 求められた場合はブラウザでGitHubにサインインし、VSCodeに戻ります。
3. リポジトリ名を入力し、**Publish to GitHub private repository** または **Publish to GitHub public repository** を選びます。授業やチーム内の練習ではPrivateを選びます。ファイルの選択が表示された場合は、共有するファイルを確認します。
4. 公開が完了したらGitHubでリポジトリを開き、所有者・名前・公開範囲・ファイルを確認します。

**Publish to GitHub** は新しいGitHubリポジトリを作る操作です。すでに共有先がある場合に作業ブランチだけを送る操作は **Publish Branch** です。[公開範囲と初期ファイルの説明](../01-repository.md)

[目次に戻る](../README.md#補足資料の目次) ｜ [VSCodeでの操作方法](vscode.md)
