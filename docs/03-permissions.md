# 03 権限の設定

[← 02 Collaboratorの設定](02-collaborator.md) ｜ [目次に戻る](README.md#補足資料の目次) ｜ [04 Reviewerの設定 →](04-reviewer.md)

> **この章の目標**　リポジトリの所有者と共同作業者ができる操作を確認し、チームの作業ルールを決める。

## 3-1. 個人アカウントのリポジトリ

この教材の `team-practice` では、**所有者** と **Collaborator** の権限を確認します。

| 操作 | 所有者 | Collaborator |
|---|---|---|
| 閲覧・clone | できる | 招待承認後にできる |
| 作業ブランチのpush・PRの作成 | できる | できる |
| PRのマージ | リポジトリのルールを満たせばできる | リポジトリのルールを満たせばできる |
| 招待、アクセス権の削除、リポジトリ設定の変更 | できる | 所有者に依頼する |

個人アカウントが所有するPrivateリポジトリでは、Collaboratorに読み取り専用の権限を割り当てることはできません。招待前に、作業ブランチへpushできる権限を渡してよい相手か確認します。

## 3-2. Organizationのリポジトリ

Organization（組織）では、個人またはチームにリポジトリの役割を割り当てられます。以下は標準の役割です。

| 役割 | 主な用途 |
|---|---|
| **Read** | 内容を閲覧・cloneする |
| **Triage** | 書き込み権限を持たずにIssueやPRを整理する |
| **Write** | 作業ブランチをpushし、条件を満たしたPRをマージする |
| **Maintain** | リポジトリを日常的に管理する |
| **Admin** | アクセス権やリポジトリ設定を管理する |

共同開発で作業ブランチをpushする人には通常 **Write** が必要です。Organizationで練習する場合は、管理できる人が **Settings → Collaborators and teams** などのアクセス管理画面で役割を確認します。チーム経由でも権限が付くため、表示されるアクセス元も確認します。

Organizationの作成、メンバーの招待、Teamへの権限の割り当ては、[補足資料：Organizationの作成と管理](supplement/organization.md)を参照してください。

## 3-3. mainに取り込むルールを決める

1. 各自が作業ブランチで変更を作り、`main` に取り込むときはPRを使います。
2. PRを作った人が別のメンバーにレビューを依頼します。
3. 誰がマージするかをチームで決めます。この練習では、レビューと修正が完了したら所有者がマージします。

この演習ではRulesetsの設定は任意です。上記のルールをチームで決めて運用します。GitHub Freeの個人Privateリポジトリでは、Rulesetsを作成してもルールは強制適用されません。

### Rulesetsでブランチを保護する設定例

Rulesetsを適用できる環境では、リポジトリの管理者が以下の手順で、デフォルトブランチへの取り込みにPRと1件の承認を必須にできます。画像をクリックすると拡大できます。

1. リポジトリの **Settings** タブを開き、左側の **Code, planning, and automation** 欄で **Rulesets** を展開します。展開された **Rulesets** を選びます。

   <a href="../images/screenshots/03-permissions-01-rulesets-menu.png"><img src="../images/screenshots/03-permissions-01-rulesets-menu.png" alt="Settingsの左側メニューでRulesetsを赤枠で示した画面" width="520"></a>

2. **Rulesets** 画面で、緑色の **New ruleset** を選びます。

   <a href="../images/screenshots/03-permissions-02-new-ruleset.png"><img src="../images/screenshots/03-permissions-02-new-ruleset.png" alt="Rulesets画面でプラン制限の警告とNew rulesetボタンを赤枠で示した画面" width="520"></a>

3. メニューから **New branch ruleset** を選びます。

   <a href="../images/screenshots/03-permissions-03-branch-ruleset.png"><img src="../images/screenshots/03-permissions-03-branch-ruleset.png" alt="New rulesetのメニューでNew branch rulesetを示した画面" width="520"></a>

4. **Ruleset Name** に `protect-main` と入力します。利用中のプランでルールを適用できる場合は、**Enforcement status** を **Active** にします。**Bypass list** は空欄のままにします。

   <a href="../images/screenshots/03-permissions-04-basic-settings.png"><img src="../images/screenshots/03-permissions-04-basic-settings.png" alt="Ruleset NameとEnforcement statusの入力箇所、プラン制限の警告、空のBypass listが表示された画面" width="520"></a>

5. **Target branches** 欄で **Add target** を選びます。

   <a href="../images/screenshots/03-permissions-05-add-target.png"><img src="../images/screenshots/03-permissions-05-add-target.png" alt="Target branches欄のAdd targetボタンを示した画面" width="520"></a>

6. **Include default branch** を選びます。`team-practice` のデフォルトブランチである `main` が対象になります。

   <a href="../images/screenshots/03-permissions-06-default-branch.png"><img src="../images/screenshots/03-permissions-06-default-branch.png" alt="Add targetのメニューでInclude default branchを示した画面" width="520"></a>

7. **Branch rules** 欄で **Require a pull request before merging** を有効にします。対象ブランチに変更を取り込むにはPRが必要になります。**Block force pushes** は、push権限があるメンバーによる強制pushを禁止し、対象ブランチの履歴の書き換えを防ぎます。

   <a href="../images/screenshots/03-permissions-07-branch-rules.png"><img src="../images/screenshots/03-permissions-07-branch-rules.png" alt="Branch rules欄でRequire a pull request before mergingとBlock force pushesを赤枠で示した画面" width="520"></a>

8. PRの追加設定で **Required approvals** を **1** にします。マージには承認レビューが1件必要になります。

   <a href="../images/screenshots/03-permissions-08-required-approvals.png"><img src="../images/screenshots/03-permissions-08-required-approvals.png" alt="PRの必須設定が有効で、Required approvalsを1に設定した画面" width="520"></a>

9. 設定内容を確認し、ページ最下部の **Create** を押してRulesetを作成します。

[Organizationの役割](https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization) ｜ [保護されたブランチ](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)

[← 02 Collaboratorの設定](02-collaborator.md) ｜ [目次に戻る](README.md#補足資料の目次) ｜ [04 Reviewerの設定 →](04-reviewer.md)
