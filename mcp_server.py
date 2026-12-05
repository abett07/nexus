import json
import sys

from nexus import search, ask
from registry import pick


def handle(request):
    method = request.get("method")
    req_id = request.get("id")
    if method == "initialize":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"protocolVersion": "2024-11-05", "capabilities": {"tools": {}}, "serverInfo": {"name": "nexus", "version": "0.1.0"}}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": [{"name": "ask", "description": "Ask NEXUS a question using notebook evidence", "inputSchema": {"type": "object", "properties": {"question": {"type": "string"}, "keyword": {"type": "string"}}, "required": ["question"]}}]}}
    if method == "tools/call":
        params = request.get("params", {})
        args = params.get("arguments", {})
        if params.get("name") != "ask":
            return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32602, "message": "unknown tool"}}
        question = args.get("question", "")
        keyword = args.get("keyword", "frobnicate")
        model = pick()
        row = search(keyword)
        if row is None:
            answer, source = ask(model, question), None
        else:
            prompt = "Use only this evidence to answer.\nEvidence: " + row[0] + "\nQuestion: " + question
            answer, source = ask(model, prompt), row[1]
        text = answer + "\nSOURCE: " + str(source) + "\nMODEL: " + model
        return {"jsonrpc": "2.0", "id": req_id, "result": {"content": [{"type": "text", "text": text}]}}
    if (method or "").startswith("notifications/"):
        return None
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": "method not found"}}


def main():
    # shortcut: stdio JSON-RPC only, one request per line; upgrade to HTTP when a remote client needs it
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            request = json.loads(line)
        except json.JSONDecodeError:
            continue
        response = handle(request)
        if response is not None:
            sys.stdout.write(json.dumps(response) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()