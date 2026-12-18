# 出典、利用条件、再生成

2026年12月19日、realskk が FreeWnn 向けに語彙を抽出し、表記・読みの文字範囲と長さで選別、品詞の割当てと重複整理を行い、EUC-JP の辞書テキストと REV バイナリに変換しました。各ファイルは原作者の配布物に変更を加えたものです。入力のコミット、出力の件数と SHA-256 は [catalog.json](catalog.json) に記録しました。

## 使用したデータ

辞書ごとに元の利用条件が適用されます。リリースの各アーカイブ内では、その出典の文書を licenses/ 直下に収録しています。Git リポジトリでは licenses/ の下に出典別のディレクトリがあります。

- base — Mozc v2.23.2815.102.01 の dictionary_oss。Google の BSD 3-Clause、IPAdic（NAIST・ICOT の条項を含む）、沖縄辞書などについて LICENSE と README.txt を参照。Mozc の名詞系の文脈 ID を分類し、単語コストから初期頻度を求めました。
- ut-alt-cannadic — alt-cannadic 110208 由来。GPL-2.0。COPYING と原版の README も収録。https://ftp.iij.ad.jp/pub/sourceforge.jp/alt-cannadic/50881/
- ut-skk-jisyo — SKK-JISYO.L 由来。GPL-2.0-or-later。COPYING と SKK-NOTICE.txt を参照。https://github.com/skk-dev/dict
- ut-personal-names — Apache License 2.0。人名として採用。
- ut-place-names — 日本郵便の郵便番号データ由来。UT の表示は Public Domain。日本郵便が著作権を主張しないのは郵便番号データに限ります。https://www.post.japanpost.jp/service/search/zipcode/download/readme.html
- ut-neologd — Apache License 2.0。はてなキーワード等の出典表示も含む COPYING を参照。https://github.com/neologd/mecab-ipadic-neologd/blob/master/COPYING
- ut-sudachidict — Apache License 2.0。UniDic、NEologd の表示・条件を含む LEGAL も参照。https://github.com/WorksApplications/SudachiDict/blob/develop/LEGAL

UT は utuhiro78 さんの出典別データを使用しました。標準 Mozc にある読み・表記は除外し、初期頻度は0です。SKK の品詞は配布対象の他の UT 5出典で一意に裏付けられる場合に限りました。EDICT2 と jawiki は判定にも含めていません。このため全8出典で生成した場合とは SKK の件数も異なります。

配布を見送った出典の参照先は https://github.com/utuhiro78/mozcdic-ut-jawiki と https://www.edrdg.org/edrdg/licence.html です。

## 内容の確認と再生成

アーカイブ内の src/*.euc が編集用ソースです。外部の辞書を取得せずに各 .dic を作り直せます。以下は base の展開先で作業する例です。Python 3.11 以降と FreeWnn のツールを使います。

```sh
python3 tools/build.py src/base-general.euc new-general.dic \
  --atod /usr/local/bin/Wnn4/atod --hinsi /usr/local/lib/wnn/ja_JP/hinsi.data
/usr/local/bin/Wnn4/dtoa -ns new-general.dic > new-general.dump
```

配布時は FreeBSD の FreeWnn、hinsi.data（SHA-256 50dac283e469212f5069f540ec18211a251a027e2682a18982829fec3f86f6d6）を使用。atod の生成ホスト等の識別情報は配布用の内容由来の値に置換しています。辞書を改変した場合は別名で導入し、外部頻度も新しく作ってください。

元データからの変換には https://github.com/realskk/mozcdic-to-freewnn/tree/v0.1.0 を使用。入力の取得後に ut/manifest.json から mozcdic-ut-edict2 と mozcdic-ut-jawiki の2項目を除いてから分類するとこの版の対象になります。UT の品詞規則は source-nominal-1、Mozc のコスト換算係数は 8000 / 100 / 80 です。

このリポジトリのスクリプト・設定例・独自の説明文は Copyright (C) 2026 realskk、GPL-2.0-or-later（COPYING）です。辞書データには上記の出典ごとの条件を確認してください。変更した辞書を再配布する際には、対応する権利表示や利用条件、必要なソースなども添付してください。
