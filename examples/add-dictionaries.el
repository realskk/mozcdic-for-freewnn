;;; add-dictionaries.el --- Tamago 4 の ~/.eggrc 用の関数例 -*- lexical-binding: t; -*-
;; SPDX-License-Identifier: GPL-2.0-or-later

(defun my-mozcdic-add-dictionaries ()
  "現在定義中の FreeWnn 環境に追加する。導入しない行はコメントアウトする。"
  (dolist (entry '(
                   ("base-general"      -10)
                   ("base-person"       -25)
                   ("base-place"        -25)
                   ("base-proper"       -25)
                   ("ut-alt-cannadic"   -40)
                   ("ut-neologd"        -40)
                   ("ut-personal-names" -40)
                   ("ut-place-names"    -40)
                   ("ut-skk-jisyo"      -40)
                   ("ut-sudachidict"    -40)
                   ))
    (let ((name (car entry)))
      (wnn-add-dict (concat "mozcdic-20261219/" name ".dic")
                    (list (concat "mozcdic-20261219-" name ".h"))
                    (cadr entry) nil t))))
;; 正引き・逆引きのそれぞれで、既存の wnn-set-param の直前に
;; (my-mozcdic-add-dictionaries) を挿入する。詳細は INSTALL.md を参照。
