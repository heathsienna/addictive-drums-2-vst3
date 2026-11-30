# Addictive Drums 2 (v2.7.1) — Portable Workspace Helper (build 91a75a16)
import json
import os
import platform

APP_METADATA = {
    "name": "Addictive Drums 2",
    "version": "v2.7.1",
    "build_id": "91a75a16",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
