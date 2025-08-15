from flask import Flask, render_template, redirect, request, url_for, jsonify, abort, make_response, request

app = Flask(__name__)

tasks = [
    {
        'id':1,
        'title':'buy another food',
        'description':'milk, cheese, ice cream, faluda',
        'done':False
    },
    {
        'id':2,
        'title':'help poors',
        'description':'pay, low rent, provide help',
        'done':True
    }
]

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/user/<username>")
def user(username):
    return render_template("user-home.html", username = username)

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/login/verifying", methods=["POST"])
def verify():
    if request.method == "POST":
        uname = request.form["username"]
        passwd = request.form["password"]
        query = 'select * from {} where id = {}'.format('table')
        if uname=="sagar" and passwd=="sagar":
            return redirect(url_for("user", username=uname))

@app.route("/todo/api/v1.0/tasks", methods=["GET"])
def get_tasks():
    return jsonify({'tasks':tasks})

@app.route("/todo/api/v1.0/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    task = [task for task in tasks if task['id']==task_id]
    if len(task)==0:
        abort(404)
    return jsonify({'task':task[0]})

@app.errorhandler(404)
def not_found(error):
    return make_response(jsonify({'error':'Not Found'}), 404)

@app.route("/todo/api/v1.0/tasks", methods=["POST"])
def create_task():
    if not request.json or not 'title' in request.json:
        abort(400)
    task = {
        'id':tasks[-1]['id']+1,
        'title':request.json['title'],
        'description':request.json['description'],
        'done':request.json['done']
    }
    tasks.append(task)
    return jsonify({'task':task}), 201

@app.route("/todo/api/v1.0/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    task = [task for task in tasks if task['id']==task_id]
    if len(task)==0:
        abort(404)
    if not request.json:
        abort(400)
    if 'title' in request.json and type(request.json['title'])!=unicode:
        abort(400)
    if 'description' in request.json and type(request.json['description'])!=unicode:
        abort(400)
    if 'done' in request.json and type(request.json['done']) is not bool:
        abort(400)

    task[0]['title'] = request.json.get('title', task[0]['title'])
    task[0]['description'] = request.json.get('description', task[0]['description'])
    task[0]['done'] = request.json.get('done', task[0]['done'])
    return jsonify({'task':task[0]})

@app.route("/todo/api/v1.0/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    task = [task for task in tasks if task['id']==task_id]
    if len(task)==0:
        abort(400)
    tasks.remove(task[0])
    return jsonify({"result":True})

if __name__ == '__main__':
    app.run(debug = True)