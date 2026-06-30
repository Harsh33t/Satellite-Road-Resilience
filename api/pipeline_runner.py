import json
import time
from pathlib import Path


_running: dict[str, bool] = {}


def start_pipeline(city_id: str, checkpoint: str, encoder_name: str = "mit_b4"):
    import sys
    sys.path.insert(0, ".")
    from src.pipeline import run_pipeline

    out_dir = Path("outputs") / city_id
    out_dir.mkdir(parents=True, exist_ok=True)
    running_flag = out_dir / ".running"
    running_flag.touch()

    try:
        for event in run_pipeline(city_id, checkpoint, encoder_name=encoder_name):
            yield f"data: {json.dumps(event)}\n\n"
    finally:
        if running_flag.exists():
            running_flag.unlink()


def stream_mock(city_id: str):
    log_path = Path("outputs") / city_id / "pipeline_log.jsonl"
    events = []
    if log_path.exists():
        with open(log_path) as f:
            events = [json.loads(line) for line in f if line.strip()]
    
    if not events:
        steps = [
            ("loading_model", 0),
            ("segmenting", 10),
            ("skeletonizing", 25),
            ("healing", 38),
            ("elevation", 48),
            ("criticality", 58),
            ("zones", 75),
            ("apls", 85),
            ("eval", 92),
            ("done", 100),
        ]
        events = [{"step": s, "pct": p, "ts": time.time(), "mock": True} for s, p in steps]
    else:
        steps_present = {ev["step"] for ev in events}
        if "eval" not in steps_present:
            events.append({"step": "eval", "pct": 92, "ts": time.time(), "mock": True})
        if "done" not in steps_present:
            events.append({"step": "done", "pct": 100, "ts": time.time(), "mock": True})

    for ev in events:
        time.sleep(0.8)
        yield f"data: {json.dumps(ev)}\n\n"


def get_status(city_id: str) -> str:
    running_flag = Path("outputs") / city_id / ".running"
    summary = Path("outputs") / city_id / "summary.json"
    if running_flag.exists():
        return "running"
    if summary.exists():
        return "ready"
    return "not_run"
