from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

# In-memory list storing items as dictionaries with unique IDs
items = [
    {"id": 1, "text": "First item"},
    {"id": 2, "text": "Second item"},
]
next_id = 3


@app.route("/", methods=["GET", "POST"])
def index():
    global next_id

    if request.method == "POST":
        text = request.form.get("text", "").strip()
        if text:
            items.append({"id": next_id, "text": text})
            next_id += 1
        return redirect(url_for("index"))

    return render_template('melly.html', items=items)


@app.route("/delete/<int:item_id>", methods=["POST"])
def delete_item(item_id: int):
    global items
    items = [item for item in items if item["id"] != item_id]
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)