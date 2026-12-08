# 課題1：PR・相互レビュー

[演習の目次に戻る](../README.md)

3人程度で商品購入システムを完成させます。1人1ファイルを担当し、自分の作業ブランチで、`# ===== ここから編集 =====` と `# ===== ここまで編集 =====` の間に処理を書きます。実装するときは、範囲内の `raise NotImplementedError(...)` の行を削除します。関数名と引数はそのまま使います。配布済みの [main_1.py](main_1.py) は全員の実装を呼び出します。

| 担当ファイル | 関数 | 仕様 |
|---|---|---|
| [subtotal.py](subtotal.py) | `calculate_subtotal(unit_price, quantity)` | 商品の単価と数量を掛けて、小計を円で返す。 |
| [discount.py](discount.py) | `calculate_discount(subtotal, is_member)` | 会員で小計が3,000円以上なら10%の割引額を返す。1円未満は切り捨てる。それ以外は0円を返す。 |
| [shipping.py](shipping.py) | `calculate_shipping(amount, region)` | 割引後の商品代金が5,000円以上なら0円を返す。5,000円未満の場合、地域が `通常` なら500円、`遠方` なら1,000円を返す。 |

単価・数量・金額は0以上の整数です。会員情報は `True` または `False`、配送地域は `通常` または `遠方` が渡されます。これらの範囲外の入力は演習の対象外です。合計は「小計 − 割引額 ＋ 送料」です。

各自がPRを作成し、別のメンバーのPRをレビューします。必要な修正後に `main` へマージし、統合結果を確認します。[演習で使用する参考資料（操作別の参照先）](../../docs/exercise-workflow.md#操作別の参照先)

## 実行結果の例

3つの担当機能を実装したら、VSCodeのターミナルで `exercise/01-review` に移動し、`python main_1.py` を実行します。環境によっては `python3 main_1.py` を使います。

単価1,250円の商品を4個、会員が遠方への配送で購入する例です。

```text
小計: 5,000 円
割引額: 500 円
割引後の商品代金: 4,500 円
送料: 1,000 円
合計: 5,500 円
```

担当関数を個別に確認する場合は、次の入力と戻り値を使えます。

| 関数の呼び出し | 戻り値（円） |
|---|---:|
| `calculate_subtotal(1_250, 4)` | 5,000 |
| `calculate_subtotal(1_250, 0)` | 0 |
| `calculate_discount(2_999, True)` | 0 |
| `calculate_discount(3_000, True)` | 300 |
| `calculate_discount(3_019, True)` | 301 |
| `calculate_discount(5_000, False)` | 0 |
| `calculate_shipping(4_999, "通常")` | 500 |
| `calculate_shipping(4_999, "遠方")` | 1,000 |
| `calculate_shipping(5_000, "遠方")` | 0 |
