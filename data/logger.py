import csv
import os
from datetime import datetime

DATA_DIR = os.path.join(os.path.dirname(__file__), "")
FUZZ_LOG = os.path.join(DATA_DIR, "fuzz_logs.csv")
MUTATION_LOG = os.path.join(DATA_DIR, "mutation_logs.csv")

def log_fuzz_event(event):
    """
    event = {"token": str, "status": int, "length": int, "entropy": float}
    """
    file_exists = os.path.isfile(FUZZ_LOG)
    with open(FUZZ_LOG, mode="a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["timestamp", "token", "status", "length", "entropy"])
        if not file_exists:
            writer.writeheader()
        writer.writerow({
            "timestamp": datetime.now().isoformat(),
            "token": event.get("token"),
            "status": event.get("status"),
            "length": event.get("length"),
            "entropy": event.get("entropy")
        })

def log_mutation(mutation):
    """
    mutation = {"Rule": str, "OldThreshold": float, "NewThreshold": float, "Timestamp": float}
    """
    file_exists = os.path.isfile(MUTATION_LOG)
    with open(MUTATION_LOG, mode="a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["timestamp", "Rule", "OldThreshold", "NewThreshold"])
        if not file_exists:
            writer.writeheader()
        writer.writerow({
            "timestamp": datetime.now().isoformat(),
            "Rule": mutation.get("Rule"),
            "OldThreshold": mutation.get("OldThreshold"),
            "NewThreshold": mutation.get("NewThreshold")
        })