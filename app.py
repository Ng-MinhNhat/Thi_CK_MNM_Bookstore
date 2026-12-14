import os
from flask import Flask, Response
from markupsafe import escape

app = Flask(__name__)


@app.route("/", methods=["GET"])
def index():
    title = escape("Cuối kỳ Mã nguồn mở - Đề 02")
    student_info = escape("Nguyễn Minh Nhật - MSSV: DH52301417 - Lớp: D23_TH02")
    cicd_status = escape("CI/CD GitHub Actions -> Render hoạt động thành công")

    html = f"""<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{title}</title>
    <style>
        body {{
            font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
            background: #0f172a;
            color: #e2e8f0;
            margin: 0;
            padding: 32px 16px;
        }}
        .card {{
            max-width: 680px;
            margin: 0 auto;
            background: #1e293b;
            border: 1px solid #334155;
            border-radius: 12px;
            padding: 28px;
        }}
        h1 {{
            margin-top: 0;
            color: #38bdf8;
            font-size: 24px;
        }}
        .info {{
            margin: 16px 0;
            padding: 14px;
            background: #0f172a;
            border: 1px solid #334155;
            border-radius: 8px;
            font-size: 16px;
        }}
        .badge {{
            display: inline-block;
            padding: 6px 12px;
            border-radius: 999px;
            background: #064e3b;
            color: #6ee7b7;
            font-weight: 600;
            font-size: 14px;
        }}
    </style>
</head>
<body>
    <main class="card">
        <h1>{title}</h1>
        <div class="info">
            <strong>Sinh viên:</strong> {student_info}
        </div>
        <div>
            <span class="badge">&#10003; {cicd_status}</span>
        </div>
    </main>
</body>
</html>
"""
    return Response(html, mimetype="text/html; charset=utf-8")


if __name__ == "__main__":
    port = int(os.getenv("PORT", "10000"))
    app.run(host="0.0.0.0", port=port)
