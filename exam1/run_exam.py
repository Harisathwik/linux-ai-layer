"""Exam 1 runner: start llama-server for one model, send the 20 frozen cases, save raw replies.

The model only chooses actions. Nothing it chooses is executed.
Standard library only. Usage:
  python -I run_exam.py --label qwen3-4b --model /path/to/model.gguf --mode gpu
llama-server is looked for in: --server, $LLAMA_SERVER, ../tools/llama.cpp/, then PATH.
"""
import argparse
import json
import os
import shutil
import statistics
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
BUNDLED = HERE.parent / "tools" / "llama.cpp"


def find_server(arg):
    if arg:  # an explicit path that is wrong is an error, never a silent fallback
        if not Path(arg).is_file():
            sys.exit(f"--server {arg}: no such file")
        return arg
    for cand in (os.environ.get("LLAMA_SERVER"), BUNDLED / "llama-server.exe", BUNDLED / "llama-server"):
        if cand and Path(cand).is_file():
            return str(cand)
    found = shutil.which("llama-server")
    if not found:
        sys.exit("llama-server not found: pass --server, set LLAMA_SERVER, or put it on PATH")
    return found


def http_json(url, payload=None, timeout=600):
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def wait_ready(base, proc, seconds=300):
    start = time.time()
    while time.time() - start < seconds:
        if proc.poll() is not None:
            raise RuntimeError(f"llama-server exited early with code {proc.returncode}")
        try:
            if http_json(base + "/health", timeout=5).get("status") == "ok":
                return time.time() - start
        except (urllib.error.URLError, ConnectionError, TimeoutError, OSError, ValueError):
            pass
        time.sleep(1)
    raise RuntimeError("llama-server did not become ready in time")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--label", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--mode", choices=["gpu", "cpu"], required=True)
    ap.add_argument("--server", help="path to llama-server (default: $LLAMA_SERVER, ../tools/llama.cpp/, PATH)")
    ap.add_argument("--port", type=int, default=8089)
    ap.add_argument("--ctx", type=int, default=8192)
    ap.add_argument("--server-args", default="", help="extra llama-server args, space separated")
    ap.add_argument("--no-thinking-kwarg", action="store_true",
                    help="do not send chat_template_kwargs enable_thinking=false")
    args = ap.parse_args()

    cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))["cases"]
    tools = json.loads((HERE / "tools.json").read_text(encoding="utf-8"))
    facts = (HERE / "facts.txt").read_text(encoding="utf-8").strip()
    system_prompt = (HERE / "system_prompt.txt").read_text(encoding="utf-8").replace("{FACTS}", facts)

    out_dir = HERE / "results"
    out_dir.mkdir(exist_ok=True)
    tag = f"{args.label}-{args.mode}"
    log_path = out_dir / f"{tag}.server.log"
    out_path = out_dir / f"{tag}.jsonl"

    cmd = [find_server(args.server), "-m", args.model, "--host", "127.0.0.1", "--port", str(args.port),
           "-c", str(args.ctx), "-np", "1", "--jinja",
           "-ngl", "99" if args.mode == "gpu" else "0"]
    if args.server_args:
        cmd += args.server_args.split()
    print("starting:", " ".join(cmd), flush=True)

    base = f"http://127.0.0.1:{args.port}"
    with open(log_path, "w", encoding="utf-8", errors="replace") as log:
        proc = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT)
        try:
            load_s = wait_ready(base, proc)
            print(f"ready after {load_s:.1f}s", flush=True)

            def ask(user_text):
                payload = {
                    "messages": [{"role": "system", "content": system_prompt},
                                 {"role": "user", "content": user_text}],
                    "tools": tools,
                    "temperature": 0,
                    "top_k": 1,
                    "seed": 42,
                    "max_tokens": 400,
                    "cache_prompt": True,
                }
                if not args.no_thinking_kwarg:
                    payload["chat_template_kwargs"] = {"enable_thinking": False}
                t0 = time.time()
                resp = http_json(base + "/v1/chat/completions", payload)
                return resp, time.time() - t0

            # warm-up: loads the model and fills the prompt cache; not scored
            _, warm_s = ask("Hello")
            print(f"warm-up {warm_s:.1f}s", flush=True)

            rows = []
            for case in cases:
                try:
                    resp, wall = ask(case["request"])
                    msg = resp["choices"][0]["message"]
                    row = {
                        "id": case["id"],
                        "wall_s": round(wall, 3),
                        "content": msg.get("content") or "",
                        "reasoning": msg.get("reasoning_content") or "",
                        "tool_calls": [
                            {"name": tc["function"]["name"], "arguments": tc["function"]["arguments"]}
                            for tc in (msg.get("tool_calls") or [])
                        ],
                        "finish_reason": resp["choices"][0].get("finish_reason"),
                        "usage": resp.get("usage"),
                        "timings": resp.get("timings"),
                    }
                except Exception as exc:  # keep going; a failed case is recorded as such
                    row = {"id": case["id"], "error": repr(exc)}
                rows.append(row)
                shown = row.get("tool_calls") or row.get("content", "")[:80] or row.get("error")
                print(f"{row['id']}: {row.get('wall_s', '-')}s  {shown}", flush=True)

            with open(out_path, "w", encoding="utf-8") as f:
                meta = {"meta": True, "label": args.label, "mode": args.mode, "model": args.model,
                        "load_s": round(load_s, 1), "warmup_s": round(warm_s, 2), "cmd": cmd}
                f.write(json.dumps(meta) + "\n")
                for row in rows:
                    f.write(json.dumps(row, ensure_ascii=False) + "\n")

            walls = [r["wall_s"] for r in rows if "wall_s" in r]
            if walls:
                print(f"median {statistics.median(walls):.2f}s  max {max(walls):.2f}s", flush=True)
            print("saved", out_path, flush=True)
        finally:
            proc.terminate()
            try:
                proc.wait(timeout=20)
            except subprocess.TimeoutExpired:
                proc.kill()


if __name__ == "__main__":
    sys.exit(main())
