---
title: 3D Worlds を使う・作る
description: 回路が動かすシーン、3D Worlds の始め方。完成したプロジェクトを開く、アシスタントに作成を依頼する、自分で作る、といった方法を紹介します。
sidebar:
  hidden: true
---

**World** は、3D または 2D のシーンにおける回路です。ファームウェアがシーン内のものを動かし、回路のセンサーがそれを計測します。

## 開く

- [3D Worlds](/docs/ja/worlds/overview/)：World とは何か、開き方、何と連携するかについて説明します。
- [身近なプロジェクト](/docs/ja/worlds/places/)：駐車場、温室、ドアロック、さらに 10 種類。それぞれに回路とファームウェアがあります。
- 2 台の完成ロボットを順を追って解説します。[Romeo ライントレーサー](/docs/ja/worlds/example-romeo-line-follower/) と [Devastator タンク](/docs/ja/worlds/example-devastator-tank/) です。

## 作成を依頼する

- [Velxio AI に作成を依頼する](/docs/ja/worlds/places/#ask-velxio-ai-for-one)：見たいものを伝え、_in 3D_ と追加します。
- [Claude Code または Codex から](/docs/ja/ai/connect-external-agent/#3d-worlds)：独自のエージェントで作業している場合は、こちらから作成できます。

## 自分で作る

- [マウスでシーンを作る](/docs/ja/worlds/scene-editor/)：ロボット、コース、障害物。
- [velxio/bench でシーンを作る](/docs/ja/worlds/bench/)：テーブルの上の回路と、それに連動して動くもの。少し JavaScript が必要です。
- [World を自分で書く](/docs/ja/worlds/write-your-own/)：最初の行から、自分だけのページを作成します。
- [モーターとセンサー](/docs/ja/worlds/motors-and-sensors/)：World が読み書きする内容を、それぞれのスケッチ付きで解説します。
