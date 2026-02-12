# Trio Python SDK

[![PyPI version](https://badge.fury.io/py/trio-python.svg)](https://badge.fury.io/py/trio-python)
[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

Turn any YouTube Live stream into an AI-powered data source. Monitor live video for conditions, get real-time alerts, and generate stream summaries.

## Installation

```bash
pip install trio-python
```

Or install from source:

```bash
pip install git+https://github.com/machinefi/trio-python.git
```

## Quick Start

```python
from trio import Trio

client = Trio("your_api_key")

# One-shot check
result = client.check(
    "https://youtube.com/watch?v=jfKfPfyJRdk",
    "Is there an animated character visible?"
)
print(result["triggered"])  # True
print(result["explanation"])  # "Yes, there is an animated girl..."
```

## Features

### Check Once
Instant condition check on a live stream:

```python
result = client.check(stream_url, "Is it raining?")
if result["triggered"]:
    print(f"Rain detected: {result['explanation']}")
```

### Live Monitor
Continuous monitoring with webhook alerts:

```python
job = client.monitor(
    stream_url="https://youtube.com/watch?v=LIVE_ID",
    condition="Is there a person in frame?",
    webhook_url="https://your-server.com/webhook",
    interval_seconds=10
)
print(f"Monitoring: {job['job_id']}")
```

### Stream Digest
Generate AI summaries of stream activity:

```python
job = client.digest(
    stream_url="https://youtube.com/watch?v=LIVE_ID",
    webhook_url="https://your-server.com/summary",
    window_minutes=5
)
```

### Job Management

```python
# List all jobs
jobs = client.list_jobs()

# Check job status
status = client.get_job("job_id")

# Cancel a job
client.cancel_job("job_id")
```

## API Reference

| Method | Description |
|--------|-------------|
| `check(stream_url, condition)` | One-shot condition check |
| `monitor(stream_url, condition, webhook_url)` | Start continuous monitoring |
| `digest(stream_url, webhook_url)` | Start stream summarization |
| `list_jobs()` | List all jobs |
| `get_job(job_id)` | Get job status |
| `cancel_job(job_id)` | Cancel a job |

## Get Your API Key

Sign up at [console.machinefi.com](https://console.machinefi.com) to get your API key.

## Documentation

Full documentation: [docs.machinefi.com](https://docs.machinefi.com)

## License

Apache 2.0
