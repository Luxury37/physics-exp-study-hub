import json
import os
import sys
import time

HUB_DIR = os.path.dirname(os.path.abspath(__file__))
SUB_DIR = os.path.join(HUB_DIR, "submissions")
os.makedirs(SUB_DIR, exist_ok=True)


def find_pending():
    for fn in sorted(os.listdir(SUB_DIR)):
        if (fn.startswith("sub_") or fn.startswith("sup_") or fn.startswith("ask_")) and fn.endswith(".json"):
            p = os.path.join(SUB_DIR, fn)
            try:
                with open(p, "r", encoding="utf-8") as f:
                    data = json.load(f)
                if data.get("status") == "pending":
                    return p, data
            except Exception:
                pass
    return None, None


def main():
    while True:
        p, data = find_pending()
        if p:
            t = data.get("type", "grading")
            kind = (
                "NEW_QA_ASK" if t == "qa_ask"
                else "NEW_NOTE_SUPPLEMENT" if t == "note_supplement"
                else "NEW_PENDING_SUBMISSION"
            )
            print(kind, flush=True)
            print(json.dumps({
                "path": p,
                "qa_path": data.get("qa_path", ""),
                "type": t,
                "sub_id": data.get("sub_id"),
                "qid": data.get("qid"),
                "module": data.get("module"),
                "q_idx": data.get("q_idx"),
                "qtype": data.get("qtype", ""),
                "source": data.get("source"),
                "number": data.get("number"),
                "note_file": data.get("note_file"),
                "note_section": data.get("note_section"),
                "keywords": data.get("keywords", []),
                "user_question": data.get("user_question", ""),
                "user_text": data.get("user_text", ""),
                "image_path": data.get("image_path", ""),
            }, ensure_ascii=False, indent=2), flush=True)
            sys.exit(0)
        time.sleep(1.0)


if __name__ == "__main__":
    main()
