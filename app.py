from flask import Flask, render_template, request, redirect, url_for, flash, session
from datetime import timedelta

app = Flask(__name__)
app.secret_key = 'your-secret-key'

# Keep session even after browser restart (30 days)
app.permanent_session_lifetime = timedelta(days=30)


@app.before_request
def make_session_permanent():
    session.permanent = True


@app.route('/', methods=['GET', 'POST'])
def index():
    if 'notes' not in session:
        session['notes'] = []

    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()

        if content:
            session['notes'].append({
                'title': title,
                'content': content
            })
            session.modified = True
            flash('Note added successfully!', 'success')
        else:
            flash('Cannot add an empty note.', 'danger')

        return redirect(url_for('index'))

    return render_template('index.html', notes=session['notes'])


@app.route('/delete/<int:index>', methods=['POST'])
def delete_note(index):
    if 'notes' in session and 0 <= index < len(session['notes']):
        session['notes'].pop(index)
        session.modified = True
        flash('Note deleted.', 'info')
    else:
        flash('Invalid note index.', 'danger')

    return redirect(url_for('index'))


@app.route('/clear')
def clear_notes():
    session.pop('notes', None)
    flash('All notes cleared.', 'warning')
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)
