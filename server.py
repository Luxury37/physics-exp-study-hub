import base64
import json
import mimetypes
import os
import re
import time
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HUB_DIR = os.path.dirname(os.path.abspath(__file__))
NOTES_DIR = os.path.join(HUB_DIR, "notes")
SUB_DIR = os.path.join(HUB_DIR, "submissions")
IMG_DIR = os.path.join(SUB_DIR, "images")
PROG_PATH = os.path.join(SUB_DIR, "progress.json")

os.makedirs(IMG_DIR, exist_ok=True)
os.makedirs(NOTES_DIR, exist_ok=True)

NOTE_CATALOG = [
    {"file": "大学物理实验理论一天速通复习计划.md", "title": "📅 1天速通复习计划 & 阅卷红线"},
    {"file": "__mindmap__", "title": "🧠 知识体系总览交互思维导图"},
    {"file": "01-测量误差与有效数字速查.md", "title": "📏 01 · 测量误差、仪器误差表与有效数字"},
    {"file": "02-不确定度框架与传递公式.md", "title": "📐 02 · 不确定度框架、传递表与大题模板"},
    {"file": "03-最小二乘法与作图规范红线.md", "title": "📈 03 · 最小二乘法、逐差法与作图 6 要素"},
    {"file": "04-大物实验错题与批阅笔记.md", "title": "📕 04 · 错题与 Agent 批阅笔记（实时同步）"},
]


class PhysicsExpStudyHubHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def _send_json(self, obj, code=200):
        data = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def _send_file(self, path):
        if not os.path.isfile(path):
            self.send_error(404, "File not found")
            return
        ctype, _ = mimetypes.guess_type(path)
        if not ctype:
            ctype = "application/octet-stream"
        if ctype.startswith("text/") or ctype == "application/json":
            ctype += "; charset=utf-8"
        with open(path, "rb") as f:
            data = f.read()
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = urllib.parse.unquote(parsed.path)
        qs = urllib.parse.parse_qs(parsed.query)

        if path in ("/", "/index.html"):
            return self._send_file(os.path.join(HUB_DIR, "index.html"))

        if path == "/mindmap.html":
            return self._send_file(os.path.join(HUB_DIR, "mindmap.html"))

        if path == "/data/questions.json":
            return self._send_file(os.path.join(HUB_DIR, "data", "questions.json"))

        if path.startswith("/assets/"):
            rel = path[len("/assets/"):].replace("/", os.sep)
            target = os.path.normpath(os.path.join(HUB_DIR, "assets", rel))
            if target.startswith(os.path.join(HUB_DIR, "assets")):
                return self._send_file(target)
            return self.send_error(403)

        if path.startswith("/sub_img/"):
            rel = os.path.basename(path[len("/sub_img/"):])
            return self._send_file(os.path.join(IMG_DIR, rel))

        if path == "/api/notes":
            return self._send_json(NOTE_CATALOG)

        if path == "/api/note":
            fname = qs.get("file", [""])[0]
            safe_name = os.path.basename(fname)
            target = os.path.join(NOTES_DIR, safe_name)
            if not os.path.isfile(target):
                return self._send_json({"error": "Note not found"}, 404)
            with open(target, "r", encoding="utf-8") as f:
                content = f.read()
            mtime = os.path.getmtime(target)
            return self._send_json({"file": fname, "content": content, "mtime": mtime})

        if path == "/api/progress":
            if os.path.isfile(PROG_PATH):
                with open(PROG_PATH, "r", encoding="utf-8") as f:
                    return self._send_json(json.load(f))
            return self._send_json({"done": {}, "wrong": []})

        if path == "/api/submissions":
            subs = []
            for fn in sorted(os.listdir(SUB_DIR), reverse=True):
                if fn.startswith("sub_") and fn.endswith(".json"):
                    try:
                        with open(os.path.join(SUB_DIR, fn), "r", encoding="utf-8") as f:
                            subs.append(json.load(f))
                    except Exception:
                        pass
            return self._send_json(subs[:50])

        if path.startswith("/api/qa/"):
            qid = re.sub(r"[^\w\u4e00-\u9fff-]", "_", os.path.basename(path[len("/api/qa/"):]))
            qa_path = os.path.join(SUB_DIR, f"qa_{qid}.json")
            if not os.path.isfile(qa_path):
                return self._send_json({"qid": qid, "turns": []})
            with open(qa_path, "r", encoding="utf-8") as f:
                return self._send_json(json.load(f))

        if path.startswith("/api/submission/"):
            sub_id = os.path.basename(path[len("/api/submission/"):])
            sub_path = os.path.join(SUB_DIR, f"{sub_id}.json")
            if not os.path.isfile(sub_path):
                return self._send_json({"error": "Submission not found"}, 404)
            with open(sub_path, "r", encoding="utf-8") as f:
                return self._send_json(json.load(f))

        return self.send_error(404)

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        path = urllib.parse.unquote(parsed.path)
        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length) if length > 0 else b"{}"
        try:
            payload = json.loads(body.decode("utf-8"))
        except Exception:
            return self._send_json({"error": "Invalid JSON"}, 400)

        if path == "/api/progress":
            with open(PROG_PATH, "w", encoding="utf-8") as f:
                json.dump(payload, f, ensure_ascii=False, indent=2)
            return self._send_json({"ok": True})

        if path == "/api/note":
            fname = payload.get("file", "")
            content = payload.get("content", "")
            safe_name = os.path.basename(fname)
            if not safe_name.endswith(".md"):
                return self._send_json({"error": "Only .md files can be edited"}, 400)
            target = os.path.join(NOTES_DIR, safe_name)
            if not os.path.isfile(target):
                return self._send_json({"error": "Target note does not exist"}, 404)
            with open(target, "w", encoding="utf-8") as f:
                f.write(content)
            return self._send_json({"ok": True, "file": fname, "mtime": os.path.getmtime(target)})

        if path == "/api/ask":
            ts = int(time.time() * 1000)
            qid = re.sub(r"[^\w\u4e00-\u9fff-]", "_", str(payload.get("qid", "q")))
            ask_id = f"ask_{ts}_{qid}"
            turn = {
                "ask_id": ask_id,
                "timestamp": ts,
                "status": "pending",
                "user_question": payload.get("user_question", "").strip(),
                "agent_reply": "",
                "note_updated": False,
                "update_summary": "",
                "inserted_anchor": "",
            }
            qa_path = os.path.join(SUB_DIR, f"qa_{qid}.json")
            qa_data = {"qid": qid, "turns": []}
            if os.path.isfile(qa_path):
                try:
                    with open(qa_path, "r", encoding="utf-8") as f:
                        qa_data = json.load(f)
                except Exception:
                    pass
            qa_data["turns"].append(turn)
            with open(qa_path, "w", encoding="utf-8") as f:
                json.dump(qa_data, f, ensure_ascii=False, indent=2)

            trigger = {
                "sub_id": ask_id,
                "type": "qa_ask",
                "timestamp": ts,
                "status": "pending",
                "qa_path": qa_path,
                "qid": payload.get("qid", ""),
                "module": payload.get("module", ""),
                "q_idx": payload.get("q_idx", 0),
                "source": payload.get("source", ""),
                "number": payload.get("number", ""),
                "question_text": payload.get("question_text", ""),
                "ref_answer": payload.get("ref_answer", ""),
                "note_file": payload.get("note_file", ""),
                "note_section": payload.get("note_section", ""),
                "user_question": turn["user_question"],
            }
            with open(os.path.join(SUB_DIR, f"{ask_id}.json"), "w", encoding="utf-8") as f:
                json.dump(trigger, f, ensure_ascii=False, indent=2)
            return self._send_json(turn, 200)

        if path == "/api/supplement_note":
            ts = int(time.time() * 1000)
            qid = re.sub(r"[^\w\u4e00-\u9fff-]", "_", str(payload.get("qid", "q")))
            for fn in os.listdir(SUB_DIR):
                if fn.startswith("sup_") and fn.endswith(f"_{qid}.json"):
                    ep = os.path.join(SUB_DIR, fn)
                    try:
                        with open(ep, "r", encoding="utf-8") as f:
                            existing = json.load(f)
                        if existing.get("status") in ("pending", "done"):
                            return self._send_json(existing, 200)
                    except Exception:
                        pass
            sup_id = f"sup_{ts}_{qid}"
            record = {
                "sub_id": sup_id,
                "type": "note_supplement",
                "timestamp": ts,
                "status": "pending",
                "qid": payload.get("qid", ""),
                "module": payload.get("module", ""),
                "q_idx": payload.get("q_idx", 0),
                "source": payload.get("source", ""),
                "number": payload.get("number", ""),
                "question_text": payload.get("question_text", ""),
                "ref_answer": payload.get("ref_answer", ""),
                "note_file": payload.get("note_file", ""),
                "note_section": payload.get("note_section", ""),
                "keywords": payload.get("keywords", []),
                "inserted_anchor": "",
                "summary": "",
            }
            with open(os.path.join(SUB_DIR, f"{sup_id}.json"), "w", encoding="utf-8") as f:
                json.dump(record, f, ensure_ascii=False, indent=2)
            return self._send_json(record, 200)

        if path == "/api/submit":
            ts = int(time.time() * 1000)
            qid = re.sub(r"[^\w\u4e00-\u9fff-]", "_", str(payload.get("qid", "q")))
            sub_id = f"sub_{ts}_{qid}"
            image_path = ""
            image_url = ""
            img_data = payload.get("image_data_url", "")
            if img_data and "," in img_data:
                header, b64 = img_data.split(",", 1)
                ext = "png"
                if "jpeg" in header or "jpg" in header:
                    ext = "jpg"
                elif "webp" in header:
                    ext = "webp"
                img_fname = f"{sub_id}.{ext}"
                image_path = os.path.join(IMG_DIR, img_fname)
                with open(image_path, "wb") as f:
                    f.write(base64.b64decode(b64))
                image_url = f"/sub_img/{img_fname}"

            record = {
                "sub_id": sub_id,
                "timestamp": ts,
                "status": "pending",
                "qid": payload.get("qid", ""),
                "module": payload.get("module", ""),
                "q_idx": payload.get("q_idx", 0),
                "qtype": payload.get("qtype", ""),
                "source": payload.get("source", ""),
                "number": payload.get("number", ""),
                "question_text": payload.get("question_text", ""),
                "ref_answer": payload.get("ref_answer", ""),
                "note_file": payload.get("note_file", ""),
                "note_section": payload.get("note_section", ""),
                "user_text": payload.get("user_text", ""),
                "image_path": image_path,
                "image_url": image_url,
                "score": None,
                "feedback": "",
                "note_updated": False,
                "note_update_summary": "",
            }
            with open(os.path.join(SUB_DIR, f"{sub_id}.json"), "w", encoding="utf-8") as f:
                json.dump(record, f, ensure_ascii=False, indent=2)
            return self._send_json(record, 200)

        return self.send_error(404)


def main():
    port = 8766
    server = ThreadingHTTPServer(("127.0.0.1", port), PhysicsExpStudyHubHandler)
    print(f"Physics Experiment Study Hub running at http://127.0.0.1:{port}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
