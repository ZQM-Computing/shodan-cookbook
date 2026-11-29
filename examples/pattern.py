#!/usr/bin/env python3
"""Reduce a Shodan host banner to IP, ports, and organization.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"ip_str":"198.51.100.50","ports":[80,443],"org":"Example Org"}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    return {"ip": data.get("ip_str", ""), "ports": sorted(data.get("ports", [])), "org": data.get("org", "")}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
