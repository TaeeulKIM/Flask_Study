from flask import Flask, render_template
import pandas as pd
from pathlib import Path

app = Flask(__name__)

DATA_DIR = Path(app.root_path) / "data"   # 데이터 폴더

@app.get("/")
def home():
    # 폴더에 있는 csv만 보여주기 (하드코딩 대신)
    files = sorted([p.name for p in DATA_DIR.glob("*.csv")])
    return render_template("index.html", files=files)

@app.get("/show/<name>")
def show(name):
    path = DATA_DIR / name
    if not path.exists():
        print("NOT FOUND:", path)  # 디버깅용
        return "파일이 없습니다."

    try:
        df = pd.read_csv(path, encoding="utf-8")
    except UnicodeDecodeError:
        df = pd.read_csv(path, encoding="cp949")

    html = df.to_html(index=False)
    return render_template("show.html", table_html=html, filename=name)

if __name__ == "__main__":
    app.run(debug=True)
