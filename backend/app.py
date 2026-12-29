from flask import Flask, jsonify, request
from datetime import datetime, timezone

app = Flask(__name__)

# Простое хранилище в памяти (для практики контейнеризации этого хватит)
tasks = [
    {"id": 1, "title": "Написать Dockerfile для бэкенда", "done": False},
    {"id": 2, "title": "Собрать Nginx с фронтендом", "done": False},
]
next_id = 3

@app.get("/health")
def health():
    return jsonify({
        "status": "ok",
        "timestamp": datetime.now(timezone.utc).isoformat()
    })

@app.get("/api/tasks")
def get_tasks():
    return jsonify(tasks)

"/api/tasks"
def create_task():
    global next_id
    data = request.get_json(silent=True) or {}
    title = (data.get("title") or "").strip()

    if not title:
        return jsonify({"error": "Поле title обязательно"}), 400

    task = {"id": next_id, "title": title, "done": False}
    tasks.append(task)
    next_id += 1
    return jsonify(task), 201

@app.patch("/api/tasks/<int:task_id>")
def toggle_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = not task["done"]
            return jsonify(task)
    return jsonify({"error": "Задача не найдена"}), 404

@app.delete("/api/tasks/<int:task_id>")
def delete_task(task_id):
    global tasks
    before = len(tasks)
    tasks = [t for t in tasks if t["id"] != task_id]
    if len(tasks) == before:
        return jsonify({"error": "Задача не найдена"}), 404
    return "", 204

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
