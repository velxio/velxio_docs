---
title: Claude Code または Codex に接続
description: 独自の AI エージェント（Claude Code または Codex）が、保存済みの Velxio プロジェクト内で MCP 経由で構築できるようにします。部品を配置して配線し、ファームウェアを書き、コンパイルし、3D ワールドを作成します。
sidebar:
  order: 6
  badge:
    text: Pro
    variant: tip
---

Velxio 独自のアシスタントは [Auto](/docs/ja/ai/agent-mode/) にあり、アプリの_内部_で構築を行います。独自のエージェントに任せることもできます。ターミナルで動く **Claude Code** または **OpenAI Codex** が、保存したプロジェクトに接続してその中で作業します。部品、配線、コードが数秒以内にキャンバスに表示されます。

[MCP](https://modelcontextprotocol.io)（Model Context Protocol）経由で動作します。Velxio は回路を構築するためのツールを備えたサーバーであり、エージェントがそれらを呼び出します。

![Claude Code と Codex のタブ、セットアップコマンド、アクティブな接続を表示する Connect AI agent ウィンドウ](../../../../assets/docs/ai/connect-agent.png)

:::note
外部エージェントの接続は **Pro** 機能です。アプリ内では、Maker に構築を行うアシスタント（[Auto](/docs/ja/ai/agent-mode/)）と教えるアシスタント（[Tutor](/docs/ja/ai/tutor-mode/)）があり、Free には [Ask](/docs/ja/ai/chat/) と [Plan](/docs/ja/ai/plan-mode/) があります。[プラン](/docs/ja/getting-started/plans/)をご覧ください。
:::

## 開始する前に

**Save the project**（プロジェクトを保存）: 名前を付け、Velxio のタブで開いたままにします。エージェントは保存されたプロジェクトで作業し、タブは結果を確認して **Run**（実行）を押す場所です。

## プラグインをインストール

プラグインは接続とノウハウを一度に提供します。同じプラグインが Claude Code と Codex の両方で動作します。

### Claude Code の場合

```
/plugin marketplace add velxio/velxio-plugin
/plugin install velxio@velxio
/reload-plugins
```

次に `/mcp` と入力し、velxio サーバーを選択してサインインします。ブラウザーが開き、誰が接続しようとしているかを表示して、**Allow access**（アクセスを許可）を求めます。

次のコマンドが使えるようになります:

| コマンド | 実行内容 |
| --- | --- |
| `/velxio:build an HC-SR04 that prints the distance` | 回路とそのファームウェアを構築し、確認してコンパイルします |
| `/velxio:world a smart bin` | プロジェクトの [3D ワールド](#3d-worlds) を作成します |
| `/velxio:check` | プロジェクトにあるものを確認してコンパイルします |
| `/velxio:connect` | 接続が機能しないときに支援します |

これらを使う必要はありません。自分の言葉で希望を伝えれば、Claude がツールを見つけます。

### Codex の場合

ターミナルで:

```bash
codex plugin marketplace add velxio/velxio-plugin
codex plugin add velxio@velxio
codex mcp login velxio
```

最後のコマンドでブラウザーが開き、サインインします。次に `codex` を起動し、希望を伝えます。プラグインが知っている内容を確実に使わせるには、`$` と入力してスキルを1つ選びます。回路なら `velxio:velxio-circuits`、3D ワールドなら `velxio:velxio-worlds` です。

### どのプロジェクトで動作するか

サインインすると、エージェントは最後に変更されたプロジェクトで動作します。複数のプロジェクトを開いている場合は、対象を明示してください。その id は、ウィンドウ **Connect AI agent**（AI エージェントに接続）に表示されるコマンドに含まれています。

```bash
VELXIO_PROJECT=your-project-id claude     # or codex
```

## プラグインなしで接続する

プラグインのコマンドとスキルは使えませんが、同じツールを利用できます。

1. **ウィンドウを開く。** チャットのメッセージボックスで **Claude / Codex** を押すか、エディターで **File → Connect AI agent (Claude/Codex)** に移動します。
2. **表示された内容をコピー**し、ターミナルに貼り付けます。

Claude Code の場合はコマンド1つです。プロジェクトを指定し、初回は `/mcp` でサインインします:

```bash
claude mcp add --transport http velxio https://velxio.dev/api/pro/mcp \
  --header "X-Velxio-Project: your-project-id"
```

Codex の場合や、ブラウザーでサインインできない環境では、ウィンドウで **トークン**を生成します。トークンはそのプロジェクト専用で、有効期間は90日です。`~/.codex/config.toml` に次のように記述します:

```toml
[mcp_servers.velxio]
url = "https://velxio.dev/api/pro/mcp"
http_headers = { "Authorization" = "Bearer vlxmcp_your_token_here" }
tool_timeout_sec = 480
```

Claude Code の場合:

```bash
claude mcp add --transport http velxio https://velxio.dev/api/pro/mcp \
  --header "Authorization: Bearer vlxmcp_your_token_here"
```

**コンパイルには時間をかけてください。** 大きなライブラリを使う初回ビルドは数分かかることがありますが、どちらのエージェントも待つのは1分だけです。プラグインはより長い制限を設定します。プラグインなしでは、Codex で `tool_timeout_sec = 480` がその役割を果たし、Claude Code では `MCP_TIMEOUT=480000 claude` で起動します。

エージェントが最初の呼び出しを行うと、ウィンドウに **Connected**（接続済み）と表示されます。

## エージェントができること

エージェントは、アプリ内のアシスタントが持つほぼすべてのツールを利用できます。次のことができます。

- プロジェクトを読む: ボード、部品、配線、ファイル
- 部品とボードを配置する、部品をブレッドボードに配置する、配線する
- コードを書き、変更する
- ギャラリーの完成済み例から始める
- 回路を確認し、**コンパイル**する: `compile_sketch` は Velxio サーバー上でファームウェアをビルドし、コンパイラーが返した内容をエージェントに渡すため、エージェントは自分の間違いを修正できます
- 依頼した場合は [3D ワールド](#3d-worlds) を作成する

Velxio の **スキル**も読めます。各パーツの正確なピン名、配線方法、シミュレーターで注意すべき点などです。そのため、SSD1306 や DHT22 がどのように接続されているかを推測する必要はありません。

**エージェントはシミュレーションを実行できません。** それはタブで行います。ビルドが成功したら、そこで **Run** を押し、見える内容をエージェントに伝えます。何か問題があれば、シリアルモニターの内容を貼り付けてください。MicroPython または Linux を実行するボードにはコンパイルするものがありません。**Run** を押すとプログラムが開始します。

## 3D Worlds

[World](/docs/ja/worlds/overview/) は、3D シーン内のあなたの回路です。ファームウェアがシーン内のものを動かし、センサーがそれを計測します。エージェントは依頼したときにだけ作成します:

> _「Arduino Uno でスマートビンを作り、3D で表示して。」_

> _「この回路を 3D のテーブルの上に置き、サーボにバリアを取り付けて。」_

- **動作するものから始めます。** [完成済みプロジェクト](/docs/ja/worlds/places/) の1つ、または実際のボード、部品、配線を備えたテーブル上の自分の回路から始めます。書き込まれるのは新しい部分だけで、小さなファイルに分かれています。
- **一度に1つずつ依頼します。** まずテーブル上の回路、次に動くもの、次にセンサーが見るものを依頼します。
- **あなたがその目です。** エージェントはシーンを見られません。Velxio のタブで **3D** と **Run** を押して確認し、何がおかしいかを伝えるか、スクリーンショットを渡します。

書き込まれるのは、手動でも変更できる1つのページと数個のファイルです: [velxio/bench でシーンを構築する](/docs/ja/worlds/bench/)をご覧ください。

## セキュリティ

**サインイン**すると、ブラウザーにどのプログラムが接続を求めているか、どのアカウントへの接続かが表示されます。そのプログラムはプロジェクトを読み書きできますが、アカウント、プラン、パスワードにはアクセスできません。30日後に再びサインインします。30日より前にコンピューターから接続を忘れさせるには、エージェントでサインアウトします。Claude Code では `/mcp` の **Clear authentication**（認証をクリア）、Codex では `codex mcp logout velxio` です。Velxio 自体は、30日が経過する前にサインインを終了させることはできません。自分のものではないコンピューターでは、代わりにトークンで接続します。トークンはいつでも取り消せます。

**トークン**はできることが少なく、別のプログラムに貼り付けるために作られています:

- **1つのプロジェクト専用です。** ほかのプロジェクトやアカウントを開くことはありません。
- **表示されるのは1回だけです。** Velxio はハッシュのみを保存します。
- **いつでも取り消せます。** ウィンドウには各接続が **Revoke**（取り消し）付きで一覧表示され、**Revoke all**（すべて取り消し）ですべてを終了できます。反映は即時です。
- **90日後に期限切れになります。** 続けるには新しいトークンを生成してください。

トークンを誤ってどこかに貼り付けた場合は、ウィンドウを開いて **Revoke** を押してください。

## 注意事項と制限

- エージェントによる変更は、自分で行った変更と同じようにプロジェクトに保存されます。
- プロジェクトが [GitHub Sync](/docs/ja/getting-started/github-sync/) にリンクされている場合、その変更もリポジトリに送られます。複数の変更が1つのコミットにまとめられることもあります。
- 自分とエージェントが同時にプロジェクトを変更すると、エージェントにはプロジェクトが変更されたことが通知され、再度読み込みます。
- エージェントはプロジェクトにライブラリを追加できません。追加が必要になることはほとんどありません。Velxio に用意されているライブラリなら、`#include` で十分です。別のライブラリは、ツールバーの [**Libraries**（ライブラリ）](/docs/ja/programming/libraries/) から自分で追加します。
