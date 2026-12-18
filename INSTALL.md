# FreeWnn への追加と Tamago 4 の設定

## 1. 本体を追加する

日本語の FreeWnn が動作し、標準の辞書で変換できていることを前提とします。次の例は jserver のあるマシンで、空の作業ディレクトリから実行します。GitHub Releases の base だけを取得します。

```sh
set -e
url=https://github.com/realskk/mozcdic-for-freewnn/releases/download/v20261219
file=mozcdic-base-20261219.tar.gz
curl -fsSLO "$url/SHA256SUMS"
curl -fsSLO "$url/$file"
grep -F "  $file" SHA256SUMS | sha256sum -c -
tar xzf "$file"
```

FreeBSD で sha256sum がない場合は `sha256 "$file"` の値を SHA256SUMS と照合してください。辞書の置き場所は jserver の設定で確認します。FreeBSD の例では次のようにします。Ubuntu では root を `/usr/share/wnn/ja_JP/dic` などに変更してください。

```sh
root=/usr/local/lib/wnn/ja_JP/dic
dest="$root/mozcdic-20261219"
test -f "$root/pubdic/kihon.dic" && mkdir -m 755 "$dest" &&
  install -m 644 mozcdic-base-20261219/out/*.dic "$dest/"
```

配置には書込権限が必要です。既存のディレクトリがある場合は上書きせず、内容を確認してください。UT を追加する際は同じ版のアーカイブを同様に照合・展開し、各 out/ にある必要な .dic だけを同じディレクトリに新規配置します。辞書は jserver から読み取れるようにします。

## 2. ~/.eggrc に書き足す

Tamago 4 の Wnn4 用設定を使う場合です。まず現在の設定を退避します。~/.eggrc がなければ、使用中の Tamago の eggrc をコピーして編集します。以下の断片だけでファイル全体を置き換えないでください。

一般名詞だけなら、次の一行を **正引きと逆引きの両方** に足します。

```elisp
(wnn-add-dict "mozcdic-20261219/base-general.dic"
              '("mozcdic-20261219-base-general.h") -10 nil t)
```

複数使う場合は、この一行の代わりに [設定例](examples/add-dictionaries.el) の関数定義を ~/.eggrc の先頭付近にコピーし、配置していない辞書の行を削除します。既存の wnn4-jserver-setup の中で、次の位置に関数の呼出しを追加します。

```elisp
;; (wnn-define-environment nil) で始まる正引きの設定
;; ...既存の wnn-add-dict 群...
(my-mozcdic-add-dictionaries)
;; ...既存の wnn-set-param...

;; (wnn-define-environment t) で始まる逆引きの設定
;; ...既存の wnn-add-dict 群...
(my-mozcdic-add-dictionaries)
;; ...既存の wnn-set-param...
```

本体名は jserver の辞書ルートからの相対パスです。頻度名を一要素のリストで指定すると Tamago が wnn-usr-dic-dir（通常 usr/利用者名）を補います。末尾の nil と t で本体を読取専用、外部頻度を書込可能にします。初回は頻度ファイルの新規作成を求められたら対象の名前を確認してください。作成には jserver が利用者用ディレクトリに書き込める必要があります。

優先度は一般名詞 -10、人名・地名・固有名詞 -25、UT -40 を出発点にしています。標準辞書や学習との釣合いに応じて調整してください。

## 3. 確認と復旧

変換を確定し学習を保存してから、Emacs を再起動して日本語変換を試します。既存の環境を再利用する構成では環境の再設定も必要です。辞書一覧で本体と外部頻度の両方を確認してください。jserverrc の事前読込だけでは変換環境に追加されません。他の IME にはそれぞれの環境設定が必要です。

戻すには追加した設定を取り除き、元の環境で再接続します。学習を残すため、本体と対応する頻度ファイルはペアで保存してください。同名でも別の版や自分で生成した辞書の .h は流用できません。既存の学習の移行や同期はこの配布物の対象外です。
