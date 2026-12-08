# 補足資料：Organizationの作成と管理

[目次に戻る](../README.md#補足資料の目次) ｜ [03 権限の設定](../03-permissions.md)

当日の演習ではOrganizationの作成は任意です。[01 リポジトリの作成](../01-repository.md)と[02 Collaboratorの設定](../02-collaborator.md)に沿って、個人アカウントのPrivateリポジトリで進められます。

## Organizationとは

Organization（組織）は、グループでリポジトリやアクセス権を管理するためのGitHubアカウントです。メンバーは自分の個人アカウントでログインします。複数のリポジトリを組織名で管理でき、担当が変わったときもOrganizationがリポジトリの所有者です。Teamを使うと、複数人へのアクセス権の割り当てをまとめて管理できます。[GitHub Docs：Organizationについて](https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/about-organizations)

| 比較項目 | 個人アカウントのリポジトリ | Organizationのリポジトリ |
|---|---|---|
| リポジトリの所有者 | 個人アカウント | Organization |
| 共同作業者の追加 | リポジトリごとにCollaboratorを招待する | Organizationへの参加とリポジトリへのアクセスを管理できる |
| Privateリポジトリの権限 | Collaboratorには書き込み権限が付く | 個人やTeamにRead、Writeなどの役割を割り当てられる |

## Organizationを作成する

1. ブラウザでGitHubにログインし、右上のプロフィール画像から **Settings** を開きます。
2. 左側の **Access** 欄で **Organizations** を選び、**New organization** を押します。
3. プランを選びます。無料で試す場合は **GitHub Free** を選びます。
4. 画面の案内に従い、Organization名などの必要事項を入力して作成します。Organization名は `github.com/組織名` のURLに使われます。作成後はプロフィール画像から **Organizations** を開き、作成したOrganizationを選べることを確認します。

[GitHub Docs：Organizationの新規作成](https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/creating-a-new-organization-from-scratch)

## メンバーを招待し、参加を確認する

1. Organizationの **Owner** が、右上のプロフィール画像から **Organizations** を開き、対象のOrganizationを選びます。
2. Organizationの **People** タブで **Invite member** を押します。相手のGitHubユーザー名またはメールアドレスで検索し、本人であることを確認して **Invite** を押します。
3. **Role in the organization** で通常は **Member** を選び、**Send invitation** を押します。**Owner** はメンバーやOrganization全体の設定を管理する役割です。
4. 招待された人は、招待先の個人アカウントでGitHubにログインし、招待メールのリンクを開いて承認します。メールアドレスで招待された場合は、そのアドレスがログイン先のアカウントで確認済みである必要があります。
5. Ownerは **People** に相手がメンバーとして表示されることを確認します。招待は7日で期限切れになります。期限切れの場合は **People → Failed invitations** から再送できます。

[GitHub Docs：Organizationへの招待](https://docs.github.com/en/organizations/managing-membership-in-your-organization/inviting-users-to-join-your-organization)

## Organization内にリポジトリを作成する

1. GitHub右上の **+ → New repository** を開きます。
2. **Owner** で対象のOrganizationを選びます。選べない場合は、Organizationへの参加状況と、リポジトリの作成を許可されているかをOwnerに確認します。
3. **Repository name** に名前を入力します。練習用の例は `team-practice` です。作成画面で公開範囲を **Private** にし、新規の練習用リポジトリなら **Add README** を **On** にします。
4. **Create repository** を押し、作成後の画面に `組織名/team-practice` と **Private** が表示されることを確認します。

[GitHub Docs：リポジトリの新規作成](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository)

## メンバーにリポジトリの権限を割り当てる

Organization内の **Member** や **Owner** は組織での役割です。個別のリポジトリでできる操作は、[03章の権限表](../03-permissions.md#3-2-organizationのリポジトリ)にある **Read**、**Triage**、**Write**、**Maintain**、**Admin** などの役割で決まります。

1. リポジトリの **Admin** 権限を持つ人が、対象のリポジトリで **Settings → Collaborators & teams** を開きます。
2. **Manage access** の **Add people** を押し、対象のメンバーを選びます。
3. **Choose a role** で、閲覧だけなら **Read**、作業ブランチをpushするメンバーなら **Write** を選び、追加します。
4. **Manage access** で対象と役割を確認します。直接付与した権限は、対象の行にある **Role** から変更でき、**Remove** で削除できます。

メンバーのアクセスには、個人に直接付けた権限、Team経由の権限、Organization全員に共通の **Base permissions** が影響します。たとえば、個人を **Read** に変更しても、所属するTeamに **Write** があればpushできます。全員共通の権限はOrganizationの **Settings → Member privileges → Base permissions** で確認できます。[GitHub Docs：リポジトリのアクセス管理](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/managing-teams-and-people-with-access-to-your-repository) ｜ [GitHub Docs：Base permissionsの設定](https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/setting-base-permissions-for-an-organization)

## Teamを作成して権限をまとめて管理する

Teamは、Organization内のメンバーをまとめたグループです。たとえば `developers` に **Write** を割り当てると、そのTeamのメンバーが対象リポジトリの作業ブランチにpushできます。

1. Organizationの **Teams** タブで **New team** を押します。OwnerはTeamを作成できます。一般メンバーが作成できるかはOrganizationの設定によります。
2. `developers` などの名前を入力し、**Team visibility** と **Team notifications** を確認して **Create team** を押します。
3. 作成したTeamの **Members → Add a member** を開きます。Organizationに参加済みのメンバーを検索し、付与されるアクセスを確認して追加します。
4. 対象リポジトリで **Settings → Collaborators & teams → Add teams** を開き、Teamを選びます。必要な **Role** を選択して追加します。別のリポジトリにもアクセスが必要な場合は、そのリポジトリでも設定します。
5. 役割を変更するときは、リポジトリの **Manage access** でTeamの **Role** を変更します。担当者が変わったときはTeamのメンバー一覧を見直し、対象リポジトリへのアクセスが個人や別のTeam経由で残っていないか確認します。

[GitHub Docs：Teamの作成](https://docs.github.com/en/organizations/organizing-members-into-teams/creating-a-team) ｜ [GitHub Docs：Teamへのメンバー追加](https://docs.github.com/en/organizations/organizing-members-into-teams/adding-organization-members-to-a-team) ｜ [GitHub Docs：Teamのリポジトリアクセスの管理](https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/managing-team-access-to-an-organization-repository)

## GitHub FreeとGitHub Teamの違い

**GitHub Team** はOrganization向けの有料プランです。メンバーをグループ化する **Team** はGitHub Freeでも使えます。

| 機能 | GitHub Free（Organization） | GitHub Team |
|---|---|---|
| Public・Privateリポジトリの作成 | 利用可 | 利用可 |
| メンバーの招待・Teamによる権限管理 | 利用可 | 利用可 |
| PRの作成・レビュー | Public・Privateともに利用可 | Public・Privateともに利用可 |
| ブランチ保護・ブランチRulesetsによるPR承認の必須化 | Publicで利用可。Privateには強制適用されない | Public・Privateともに利用可 |
| サポート | コミュニティサポート | メールでのGitHubサポートも利用可 |

GitHub Teamの料金は対象ユーザーのシート数に応じてかかります。プラン変更前に、必要な機能と料金を確認してください。[GitHub Docs：GitHubのプラン](https://docs.github.com/en/get-started/learning-about-github/githubs-plans) ｜ [GitHub Docs：Rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets) ｜ [GitHub Pricing](https://github.com/pricing)

## Organizationを利用する際の注意点

- **所有者を確認する**　作成画面の **Owner** と、作成後の `組織名/リポジトリ名` を確認します。継続して使うOrganizationでは、管理を引き継げる人を決めておきます。
- **公開範囲を確認する**　Publicリポジトリは誰でも閲覧できます。練習用は **Private** を選び、パスワードやアクセストークンはコミットしません。
- **必要な権限だけを渡す**　招待先を確認し、作業内容に合わせて役割を割り当てます。離任時は **People** と **Teams** のメンバー一覧に加え、リポジトリの **Manage access** も確認します。
- **2要素認証（2FA）の要件を確認する**　Organizationで2FAが必須の場合、招待された人は承認前に自分のGitHubアカウントで2FAを設定します。[GitHub Docs：Organizationへの招待](https://docs.github.com/en/organizations/managing-membership-in-your-organization/inviting-users-to-join-your-organization)

[目次に戻る](../README.md#補足資料の目次) ｜ [03 権限の設定](../03-permissions.md)
