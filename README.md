# 逆に進んだ時計

エドワード・ペイジ・ミッチェル　作
kusanaginoturugi　訳

~~**本邦初訳!?**~~

**訂正（2026年12月）**：初訳ではなかった。カスガさんの訳[『逆回りした時計』](https://www.pixiv.net/novel/show.php?id=13175)が、2010年8月に pixiv で公開されている。

1881年、ニューヨークの新聞「サン」に、作者の名を伏せて一編の小説が載った。大叔母の家に、動かない古いオランダ時計がある。それが動くとき、針は逆に進む。H・G・ウェルズの『タイム・マシン』より14年早い、時間旅行の物語である。

## 読む

- [ブラウザで読む](https://kusanaginoturugi.github.io/clock-that-went-backward-ja/)
- [ePub（縦書き）](docs/clock-that-went-backward-ja.epub)

ルビと注、訳者あとがきのほか、付録に、物語の下敷きとみられるモトリー『オランダ共和国の勃興』（1856年）から「ライデンの救出」の抜粋の訳がつく。付録には、戦いと飢えのむごい描写がある。

## この訳について

- 英語の本文を1881年9月18日の紙面の写真と突き合わせ、のちの版で変わったり落ちたりしていた言葉を戻してから訳した。違いの一覧は [notes.md](notes.md) にある。
- 公開したときは既訳を見つけられず、「本邦初訳!?」と書いていた。先の訳は公開のあとで知ったもので、この訳の参考にはしていない。
- 下訳と注の下書きには AI（Claude）を使い、訳者が読んで直した。
- 誤訳や誤りは、段落番号をそえて Issue で知らせてほしい。
- 同じ作者の[『世界一有能な男』](https://github.com/kusanaginoturugi/ablest-man-in-the-world-ja)も訳した。

## 中身

| 場所 | 内容 |
|---|---|
| `text/` | 訳文、ルビ、注、あとがき、付録、奥付 |
| `source/` | 英語の原文（小説は紙面の読みに直したもの） |
| `images/` | 注の図版 |
| `docs/` | 読むためのページと ePub |
| `bin/` | `docs/` を作る道具 |

作り直すには `python3 bin/reader.py`、続けて `AOZORAEPUB3=<AozoraEpub3 のフォルダ> python3 bin/epub.py`。ePub には [AozoraEpub3](https://github.com/kyukyunyorituryo/AozoraEpub3)、Java、Chromium が要る。原文と並べて見るには `python3 bin/side-by-side.py`。

## ライセンス

| 対象 | 扱い |
|---|---|
| 訳文、注、あとがきなど | [CC BY 4.0](LICENSE)。「kusanaginoturugi 訳」と示せば、自由に使ってよい |
| 原文（ミッチェル、モトリー） | 著作権の保護期間が終わっている |
| 図版 | アムステルダム国立美術館が CC0 で公開（[images/README.md](images/README.md)） |
| `bin/` の道具 | [MIT](bin/LICENSE) |

表示の例：「エドワード・ペイジ・ミッチェル『逆に進んだ時計』kusanaginoturugi 訳、CC BY 4.0」
