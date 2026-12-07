from flask import Flask, render_template, request, redirect, url_for

from database_connector import (
    create_db_table,
    insert_item,
    get_all_items,
    get_item_by_id,
    update_item,
    delete_item
)

app = Flask(__name__)

# Ініціалізація бази даних
create_db_table()


# READ — головна сторінка
@app.route('/')
def index():
    items = get_all_items()
    return render_template('index.html', items=items)


# CREATE — додавання запису
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        data = (
            request.form['title'],
            request.form['description'],
            request.form['status'],
            request.form['priority']
        )

        insert_item(data)
        return redirect(url_for('index'))

    return render_template('add.html')


# UPDATE — редагування запису
@app.route('/edit/<int:item_id>', methods=['GET', 'POST'])
def edit(item_id):
    item = get_item_by_id(item_id)

    if item is None:
        return redirect(url_for('index'))

    if request.method == 'POST':
        new_data = (
            request.form['title'],
            request.form['description'],
            request.form['status'],
            request.form['priority']
        )

        update_item(item_id, new_data)
        return redirect(url_for('index'))

    return render_template('edit.html', item=item)


# DELETE — видалення запису
@app.route('/delete/<int:item_id>', methods=['POST'])
def delete(item_id):
    delete_item(item_id)
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)