# 画像からLPサイト化する再現マニュアル

このマニュアルは、1枚のLPデザイン画像から、HTML/CSSのLPサイトを再現するための手順です。
画像内のイラストは画像アセットとして使い、画像内の文字はHTMLテキストとして起こす方針にします。

## 1. 元画像を配置する

元になるLP画像をプロジェクト直下に置き、ファイル名を `source.png` にします。

配置例:

```text
lp/
  source.png
  index.html
  styles.css
  assets/
  tools/
```

## 2. ページ構成を分解する

元画像を上から順に見て、セクション単位に分けます。

このLPでは以下の構成に分解しています。

1. ヘッダー
2. ファーストビュー
3. 課題カード
4. 解決内容
5. サービスの流れ
6. 他社との違い
7. おすすめ対象
8. 料金・提供形態
9. 導入事例
10. CTA
11. フッター

## 3. 画像とテキストを分ける

LP化するときは、画像内の文字をそのまま画像として使わず、HTMLテキストにします。

画像として残すもの:

- 人物イラスト
- アイコン
- 図形
- ダッシュボードやグラフのビジュアル
- 背景装飾

HTMLテキストにするもの:

- 見出し
- 説明文
- ボタン文言
- カードタイトル
- 料金
- ラベル
- ナビゲーション

理由は、文字がぼやけにくくなり、検索・アクセシビリティ・レスポンシブ対応もしやすくなるためです。

## 4. アセットを書き出す

`tools/export_from_source.py` を使って、`source.png` から画像アセットを書き出します。

```sh
python3 tools/export_from_source.py source.png --out assets
```

書き出し先は `assets` 直下です。

ただし、最初の自動切り出しでは文字が混ざる場合があります。
その場合は、`tools/export_from_source.py` または一時的な切り出しスクリプトの座標を調整し、絵だけが入るように再書き出します。

座標指定の考え方:

```python
"asset-name.png": (left, top, right, bottom)
```

座標は元画像のピクセル位置です。
`left, top` が左上、`right, bottom` が右下を表します。

## 5. HTMLを作る

`index.html` では、セクションごとに意味のあるHTML構造にします。

基本方針:

- 見出しは `h1`, `h2`, `h3` を使う
- 説明文は `p` にする
- クリック要素は `a` または `button` にする
- 装飾画像は `alt=""` にする
- 内容を伝える画像には説明的な `alt` を入れる

例:

```html
<article class="card">
  <img src="./assets/problem-invisible.png" alt="" />
  <div>
    <h3>見えない</h3>
    <p>カルチャーは目に見えず、表面的な情報だけでは判断できない。</p>
  </div>
</article>
```

## 6. CSSで表示領域を調整する

画像の比率に合わせて、表示領域を固定します。
無理に同じサイズへ押し込むと、画像がぼやけたり切れたりします。

よく使う指定:

```css
img {
  display: block;
  max-width: 100%;
}

.sample-image {
  width: 100%;
  height: 90px;
  object-fit: contain;
}
```

使い分け:

- `object-fit: contain;`  
  画像全体を見せたいとき

- `object-fit: cover;`  
  領域いっぱいに見せたいとき。ただし端が切れる

- `aspect-ratio`  
  ヒーロー画像など、比率を保った表示領域を作りたいとき

## 7. 画像内テキストの置き換え方

文字入り画像を見つけたら、以下の流れで修正します。

1. 元画像から文字を含まない範囲で画像を切り直す
2. HTMLに見出し・説明文を追加する
3. CSSで画像とテキストの位置を整える
4. ブラウザでぼやけ・はみ出しを確認する

例:

```html
<article>
  <img src="./assets/recommend-ceo.png" alt="" />
  <h3>経営者・CEO</h3>
  <p>M&amp;Aの意思決定を高めたい</p>
</article>
```

## 8. 参照切れを確認する

HTMLで使っている画像が存在するか確認します。

```sh
for f in $(rg -o 'assets/[^"]+' index.html); do
  test -f "$f" || printf 'missing %s\n' "$f"
done
```

何も表示されなければ参照切れはありません。

## 9. 表示確認する

ブラウザで `index.html` を開き、以下を確認します。

- 画像が表示されている
- 画像が引き伸ばされていない
- 画像内に不要な文字が残っていない
- 文字がHTMLテキストとして表示されている
- スマホ幅で横にはみ出さない
- ボタンやナビゲーションが押せる
- セクション間の余白が元画像に近い

## 10. 仕上げチェック

納品前に以下を確認します。

- `source.png` は元画像として残す
- 使用中のアセットは `assets` に入っている
- `index.html` は `assets/*.png` を参照している
- 不要なSVG仮アセットを使っていない
- 画像内テキストが残っていない
- 見出し・説明文・CTA文言がHTML化されている
- CSSで画像の表示サイズが安定している

## 11. 今回のLPでの実装方針

今回のLPでは、以下のように整理しています。

- ヒーローの大きなイラスト: `hero-bridge.png`
- 課題カードのイラスト: `problem-*.png`
- 解決セクションのアイコン: `solution-*.png`
- 流れのイラスト: `flow-*.png`
- 比較図: `comparison-dd.png`, `comparison-prepmi.png`
- おすすめ人物: `recommend-*.png`
- 料金アイコン: `price-*.png`
- 事例イラスト: `case-*.png`
- CTAイラスト: `final-puzzle.png`

文字はすべて `index.html` 側で管理します。
