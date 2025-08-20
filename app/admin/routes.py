from flask import request, redirect, url_for, render_template, current_app
from . import admin
from ..persistence import append_post

@admin.route('/', methods=['GET', 'POST'])
def admin_page():
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()
        if not title or not content:
            return render_template('admin.html')
        current_app.posts.append({'title': title, 'content': content})
        append_post(title, content)
        return redirect(url_for('main.index'))
    return render_template('admin.html')
