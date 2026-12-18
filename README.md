# mozcdic-for-freewnn

Mozc と Mozc UT の語彙を FreeWnn で使えるように変換した、名詞系の追加辞書です。すでに FreeWnn を使っていれば、元データのダウンロードや変換作業を省いて試せます。

[変換済み辞書をダウンロード](https://github.com/realskk/mozcdic-for-freewnn/releases/latest)（https://github.com/realskk/mozcdic-for-freewnn/releases/latest ）

まずは **mozcdic-base-20261219.tar.gz** だけを試してみてください。標準の pubdic とユーザー辞書を残したまま追加できます。GitHub が自動生成する Source code には辞書が入っていません。

[導入手順と .eggrc の記述例](INSTALL.md) · [10本分の設定例](examples/add-dictionaries.el) · [出典と利用条件](SOURCES.md)

## どのファイルを選ぶか

2026年12月19日版。ファイル名は `mozcdic-〈下記の名前〉-20261219.tar.gz` です。

- **base**　一般名詞、人名、地名、その他の固有名詞の4本。496,395件
- **ut-neologd**　新語や固有名詞など。1,141,359件
- **ut-sudachidict**　SudachiDict 由来の語彙。867,451件
- **ut-place-names**　日本郵便の郵便番号データに由来する地名。183,155件。郵便番号を住所に変換する辞書とは異なります。
- **ut-personal-names**　人名。76,345件
- **ut-alt-cannadic**　alt-cannadic 由来の語彙。52,842件
- **ut-skk-jisyo**　SKK-JISYO.L 由来の語彙。23,905件

計10本、延べ2,841,452件。出典間の重複を含みます。Mozc 本体の単語コストから初期頻度を求め、UT は初期頻度を0にしました。学習は利用者ごとの外部頻度ファイルに保存します。個人の学習データ、ユーザー辞書、付属語辞書は含みません。

## 手元で変換するには

変換方法や自分で辞書を作る手順は [mozcdic-to-freewnn](https://github.com/realskk/mozcdic-to-freewnn)（https://github.com/realskk/mozcdic-to-freewnn ）にあります。

**jawiki と EDICT2 は今回の配布対象から外しました。** Wikipedia 由来の見出しの出典表示と、EDRDG が求める更新手順を、版を固定した配布でどう満たすか確認が残っているためです。再配布禁止と判断したわけではありません。利用したい方は各出典の利用条件を確認し、上記ツールの `--with-ut` と `--ut-policy source-nominal-1` を使って手元で変換してください。

FreeWnn、Mozc、各辞書の作者の皆さん、出典別に UT 辞書を整備・公開してくださっている utuhiro78 さんに感謝します。
