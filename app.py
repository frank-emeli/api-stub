import json
import os
from datetime import datetime, timezone
from flask import Flask, request, jsonify, make_response

app = Flask(__name__)

# Load JSON config
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
json_path = os.path.join(BASE_DIR, "stubs.json")

with open(json_path, "r") as f:
    config = json.load(f)

def convert_path(path):
    # Convert {param} → <param> for Flask
    return path.replace("{", "<").replace("}", ">")


def collect_debug_info():
    method = request.method
    full_path = request.path
    qs = request.query_string.decode() if request.query_string else ""
    args = request.args.to_dict(flat=False)
    headers = {k: v for k, v in request.headers.items()}
    client_ip = request.remote_addr

    try:
        json_body = request.get_json(silent=True)
    except Exception:
        json_body = None

    form = request.form.to_dict(flat=False)
    files = {k: v.filename for k, v in request.files.items()}
    raw = request.get_data(as_text=True)

    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "method": method,
        "path": full_path,
        "raw_query_string": qs,
        "query_params": args,
        "headers": headers,
        "client_ip": client_ip,
        "json": json_body,
        "form": form,
        "files": files,
        "raw_body": raw,
    }

for route in config.get("routes", []):
    req = route["request"]
    res = route["response"]

    raw_path = req["path"]
    flask_path = convert_path(raw_path)
    methods = [m.upper() for m in req.get("method", ["GET"])]

    status_code = res.get("status_code", 200)
    headers = res.get("headers", {})
    body = res.get("body", {})

    def make_handler(body, status_code, headers):
        def handler(**kwargs):
            debug = collect_debug_info()

            # Print to stdout
            print(json.dumps(debug, indent=2))

            # Build response
            response = make_response(jsonify(body), status_code)

            # Apply headers
            for key, value in headers.items():
                if isinstance(value, list):
                    for v in value:
                        response.headers.add(key, v)
                else:
                    response.headers[key] = value

            return response

        return handler

    app.add_url_rule(
        flask_path,
        endpoint=raw_path,
        view_func=make_handler(body, status_code, headers),
        methods=methods
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
