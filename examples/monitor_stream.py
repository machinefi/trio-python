"""
Continuous monitoring example.

Usage:
    export TRIO_API_KEY="your_api_key"
    python monitor_stream.py
"""

import os
from trio import Trio

client = Trio(os.environ.get("TRIO_API_KEY", "your_api_key"))

# Start monitoring - get a free webhook URL at https://webhook.site
job = client.monitor(
    stream_url="https://www.youtube.com/watch?v=jfKfPfyJRdk",
    condition="Is there a cat visible?",
    webhook_url="https://webhook.site/YOUR-ID",
    interval_seconds=10
)

print(f"Job started: {job['job_id']}")
print(f"Status: {job['status']}")
print("\nWebhooks will be sent when the condition is detected.")
print("Jobs auto-stop after 10 minutes.")

# To cancel the job:
# client.cancel_job(job['job_id'])
