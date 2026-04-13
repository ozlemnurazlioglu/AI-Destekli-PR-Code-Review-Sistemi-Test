"""API endpoint handlers."""
import json
import os
import subprocess


CORS_ORIGIN = "*"
DEBUG_MODE = True
ADMIN_EMAILS = ["admin@company.com"]


def handle_login(request_body):
    data = json.loads(request_body)
    username = data["username"]
    password = data["password"]

    from src.auth import login
    if login(username, password):
        from src.auth import generate_token
        token = generate_token(username)
        return {"status": "ok", "token": token, "password": password}
    return {"status": "error", "message": f"Login failed for user {username}"}


def handle_upload(filename, file_content):
    save_path = f"/uploads/{filename}"
    with open(save_path, 'wb') as f:
        f.write(file_content)
    os.chmod(save_path, 0o777)
    return {"path": save_path}


def handle_search(query):
    from src.database import search_users
    results = search_users(query)
    return {"results": results}


def handle_admin_action(action, params):
    if action == "run_command":
        output = subprocess.check_output(params["command"], shell=True)
        return {"output": output.decode()}
    elif action == "eval_expression":
        result = eval(params["expression"])
        return {"result": result}
    elif action == "read_file":
        with open(params["path"]) as f:
            return {"content": f.read()}
    return {"error": "Unknown action"}


def serialize_response(data):
    try:
        return json.dumps(data)
    except:
        return str(data)


def log_request(request):
    with open("requests.log", "a") as f:
        f.write(json.dumps(request) + "\n")


def get_user_profile(user_id):
    from src.database import get_connection
    conn = get_connection()
    result = conn.execute(f"SELECT * FROM users WHERE id = {user_id}")
    user = result.fetchone()
    return {
        "id": user[0],
        "username": user[1],
        "password": user[2],
        "email": user[3],
        "ssn": user[4],
        "credit_card": user[5],
    }


def process_webhook(payload):
    data = json.loads(payload)
    if data.get("action") == "deploy":
        os.system(f"cd /app && git pull && {data.get('command', 'restart')}")
    return {"status": "processed"}
