from flask import Flask, render_template, request, redirect
import os
from datetime import datetime

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/')
def index():
    return render_template('submit.html')

@app.route('/do_submit', methods=['POST'])
def do_submit():
    title = request.form.get('title')
    author = request.form.get('author')
    contact = request.form.get('contact')
    content = request.form.get('content')
    file = request.files.get('file')

    filename = None
    if file and file.filename:
        filename = f"{datetime.now().strftime('%Y%m%d%H%M%S')}_{file.filename}"
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

    with open('submissions.txt', 'a', encoding='utf-8') as f:
        f.write(f"【标题】{title}\n【作者】{author}\n【联系方式】{contact}\n【内容】{content}\n【文件】{filename}\n\n")

    return "投稿成功！<br><a href='/'>返回投稿页</a>"

@app.route('/admin')
def admin():
    try:
        with open('submissions.txt', 'r', encoding='utf-8') as f:
            submissions = f.read().split('\n\n')  # 按投稿分割
            submissions = [s for s in submissions if s.strip()]  # 过滤空项
    except FileNotFoundError:
        submissions = []

    return render_template('admin.html', submissions=submissions)


if __name__ == '__main__':
    app.run(debug=True)
