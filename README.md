# Flask実習 第1回（180分）— 学生用

**題材：** 3ページのFlaskミニサイトを作ろう（教材『Python 2年生 Webアプリ開発のしくみ』第1章 p.18〜41、第2章 p.46〜62）

## 今日のゴール
1. CodespacesのターミナルでFlaskを起動できる。
2. `@app.route()`と関数を使い、3つのURLを表示できる。
3. URLが存在しないときの404を確認できる。

## 使い方（GitHub）
1. 配布されたリポジトリをGitHubで開く。ZIP配布の場合は、ZIPを解凍し、中身を自分のGitHubリポジトリにアップロードする。**ZIPファイルをそのままCodespacesにアップロードするだけでは自動で起動されません。**
2. GitHubの **Code → Codespaces → Create codespace on main** を選ぶ。
3. 準備ができたらターミナルで次を実行する。

```bash
python -m flask --app app run --host 0.0.0.0 --port 8080
```

4. **Ports（ポート）**タブの8080番を開き、転送URLのルート`/`を確認する。ポートの可視性は **Private** のままにする。
5. 必要に応じて別ターミナルで`python -m pytest -q`を実行する。
6. 実行中のFlaskを停止するときはターミナルで **Ctrl+C**。

> CodespacesのアプリURLは`127.0.0.1:8080`ではなく、Portsタブに表示される転送URLを使います。教科書のローカルPCの説明とは異なる点です。

## STEP 1（教科書 p.46〜53）
`app.py`を開いて、`/` のコードを確認し、ブラウザでトップページを表示する。`return`の文字列を一度変え、画面を再読み込みする。

## STEP 2（教科書 p.54〜59）
`about()`のTODOを完成させる。`/about`へアクセスすると **このサイトについて** と表示する。

## STEP 3（教科書 p.56〜62）
`school()`のTODOを完成させる。`/school`へアクセスすると **学校紹介** と表示する。

## STEP 4（教科書 p.55、59〜62）
存在しない`/hello`にアクセスし、**404 Not Found**を確認する。`@app.route()`のURL文字列とブラウザのパスの関係を説明できるようにする。

## 自動テストと提出

```bash
python -m pytest -q
```

**4 passed** になれば基本要件は完成。学生用の初期コードではSTEP 2と3が未完成のため **2 failed / 2 passed** になるのが正常です。

GitHubに`app.py`・README・設定ファイルをコミットして、授業で指定された方法でリポジトリURLを提出してください。

## 発展課題（任意）
`/menu`を追加して「学祭カフェ メニュー」と表示する。余裕があれば `return` に見出しタグ`<h1>`を使ってみよう（次回のHTML学習の予習）。

## よくあるエラー
- `ModuleNotFoundError: No module named flask` → `python -m pip install -r requirements.txt`
- Flaskが起動しない → ターミナルにエラーがないか確認。使用中の8080番ポートがないか確認。
- 画面が表示されない → `--host 0.0.0.0` と Ports タブの転送URLを確認。
- 404 → `@app.route()`のパスとアクセス先URLを比較。
- 変更が反映されない → この教材はデバッグ自動再読み込みを使わないため、`Ctrl+C`で停止し、再度起動する。

**注意：** デバッグモードは外部に公開しないでください。Portsタブの可視性はPrivateを維持しましょう。
