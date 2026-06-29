import os
from flask import Flask
app = Flask(__name__)

@app.route("/")
def hello():
    return "<h1>Hello World! 這是Benny的第一個雲端網頁</h1>"

if __name__ == "__main__":
    # 這裡很關鍵：port 必須讀取雲端環境變數，若本機測試則預設為 8080
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
