"""第1回 Flask 実習：3つのURLを作ってみよう。

STEP1は完成済みです。STEP2, STEP3を自分で編集しましょう。
"""
from flask import Flask

app = Flask(__name__)


# STEP1: トップページ（教科書 p.46〜53）
@app.route("/")
def index():
    return "こんにちは！Flaskの学習を始めよう"


# STEP2: /about ページ（教科書 p.54〜59）
@app.route("/about")
def about():
    # TODO: 「このサイトについて」と表示するように変更する
    return "未完成：自己紹介ページ"


# STEP3: /school ページ（教科書 p.56〜62）
@app.route("/school")
def school():
    # TODO: 「学校紹介」と表示するように変更する
    return "未完成：学校紹介ページ"


# Flaskの実行はターミナルから次のコマンドを使います。
# python -m flask --app app run --host 0.0.0.0 --port 8080
# 教室演習ではdebugモードを有効にしません。
