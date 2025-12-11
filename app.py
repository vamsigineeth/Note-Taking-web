from flask import Flask, render_template, request, redirect, url_for, flash
import json
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key'  # Needed for flash messages
NOTES_FILE = 'notes.json'


def load_notes():
    """Load notes from JSON file."""
    if os.path.exists(NOTES_FILE):
        with open(NOTES_FILE, 'r') as f:
            return json.load(f)
    return []


def save_notes(notes):
    """Save notes to JSON file."""
    with open(NOTES_FILE, 'w') as f:
        json.dump(notes, f, indent=4)


@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()

        if content:
            notes = load_notes()
            notes.append({'title': title, 'content': content})
            save_notes(notes)
            flash('Note added successfully!', 'success')
        else:
            flash('Cannot add an empty note.', 'danger')

        return redirect(url_for('index'))

    notes = load_notes()
    return render_template('index.html', notes=notes)


@app.route('/delete/<int:index>', methods=['POST'])
def delete_note(index):
    notes = load_notes()
    if 0 <= index < len(notes):
        notes.pop(index)
        save_notes(notes)
        flash('Note deleted.', 'info')
    else:
        flash('Invalid note index.', 'danger')

    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)
