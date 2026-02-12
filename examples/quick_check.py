"""
Quick one-shot check example.

Usage:
    export TRIO_API_KEY="your_api_key"
    python quick_check.py
"""

import os
from trio import Trio

client = Trio(os.environ.get("TRIO_API_KEY", "your_api_key"))

# Check a condition on a live stream
result = client.check(
    stream_url="https://www.youtube.com/watch?v=jfKfPfyJRdk",
    condition="Is there an animated character visible?"
)

print(f"Triggered: {result['triggered']}")
print(f"Explanation: {result['explanation']}")
print(f"Latency: {result['latency_ms']}ms")
