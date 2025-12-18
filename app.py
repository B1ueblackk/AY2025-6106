from flask import Flask, render_template, request, redirect, url_for, jsonify
import pymysql
import datetime

app = Flask(__name__)


db_config = {
    "host": "localhost",
    "user": "root",
    "password": "xxx",
    "database": "my_flask_db",
    "charset": "utf8mb4",
    "cursorclass": pymysql.cursors.DictCursor
}


def get_db():
    return pymysql.connect(**db_config)


@app.route("/", methods=["GET", "POST"])
def index():
    return render_template("index.html")


@app.route("/main", methods=["GET", "POST"])
def main():
    if request.method == "POST":
        q = request.form.get("q")
        if q:
            name = q
            timestamp = datetime.datetime.now()

            conn = get_db()
            try:
                with conn.cursor() as c:
                    c.execute("DELETE FROM user")  # 清空旧数据
                    c.execute("INSERT INTO user (name, timestamp) VALUES (%s, %s)", (name, timestamp))
                conn.commit()
            except Exception as e:
                print(f"数据库操作失败: {e}")
            finally:
                conn.close()

    return render_template("main.html")


@app.route("/paynow", methods=["GET", "POST"])
def paynow():
    # 确保 paynow.html 文件存在于 templates 文件夹
    return render_template("paynow.html")

@app.route("/withdraw", methods=["GET", "POST"])
def withdraw():
    return render_template("withdraw.html")

@app.route("/api/log", methods=["POST"])
def api_log():
    data = request.json  # 获取前端发来的 JSON 数据
    if not data:
        return jsonify({"error": "No data"}), 400

    user_address = data.get("user", "Unknown")  # 用户钱包地址
    action = data.get("action", "Unknown")  # 操作类型 (Transfer/Deposit)
    details = data.get("details", "")  # 详情
    timestamp = datetime.datetime.now()

    conn = get_db()
    try:
        with conn.cursor() as c:
            # 插入更详细的数据
            c.execute(
                "INSERT INTO user (name, action, details, timestamp) VALUES (%s, %s, %s, %s)",
                (user_address, action, details, timestamp)
            )
        conn.commit()
        return jsonify({"status": "success"})
    except Exception as e:
        print(f"Log Error: {e}")
        return jsonify({"error": str(e)}), 500
    finally:
        conn.close()


# 2. 修改：让日志页面显示更多细节
@app.route("/userlog", methods=["GET", "POST"])
def userlog():
    conn = get_db()
    r = ""
    try:
        with conn.cursor() as c:
            c.execute("SELECT * FROM user ORDER BY timestamp DESC")  # 按时间倒序
            rows = c.fetchall()
            # 拼装成更易读的格式
            for row in rows:
                # 格式：[时间] [操作] 用户: xxx | 详情: xxx
                r += f"[{row['timestamp']}] [{row['action']}] User: {row['name']} | Details: {row['details']}\n"
    finally:
        conn.close()
    return render_template("userlog.html", r=r)


@app.route("/delete-userlog", methods=["GET", "POST"])
def delteUserLog():
    conn = get_db()
    try:
        with conn.cursor() as c:
            c.execute("DELETE FROM user")
        conn.commit()
    finally:
        conn.close()
    return render_template("delete-userlog.html")


@app.route("/deposit", methods=["GET", "POST"])
def deposit():
    return render_template("deposit.html")


if __name__ == "__main__":
    # 开启 debug=True 可以在网页直接看到具体的报错信息
    app.run(debug=True)