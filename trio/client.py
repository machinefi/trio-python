"""Trio API client."""

from typing import Optional
import requests


class TrioError(Exception):
    """Base exception for Trio SDK."""
    pass


class TrioAPIError(TrioError):
    """API returned an error response."""
    def __init__(self, status_code: int, message: str):
        self.status_code = status_code
        self.message = message
        super().__init__(f"[{status_code}] {message}")


class Trio:
    """
    Trio API client for analyzing live video streams with AI.

    Example:
        >>> from trio import Trio
        >>> client = Trio("your_api_key")
        >>> result = client.check("https://youtube.com/watch?v=LIVE_ID", "Is it raining?")
        >>> print(result["triggered"], result["explanation"])
    """

    def __init__(
        self,
        api_key: str,
        base_url: str = "https://trio.machinefi.com/api"
    ):
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self._session = requests.Session()
        self._session.headers.update({
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        })

    def _request(self, method: str, endpoint: str, **kwargs) -> dict:
        """Make an API request."""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        response = self._session.request(method, url, **kwargs)

        if not response.ok:
            try:
                error = response.json().get("error", response.text)
            except Exception:
                error = response.text
            raise TrioAPIError(response.status_code, error)

        return response.json()

    def check(
        self,
        stream_url: str,
        condition: str,
        include_frame: bool = False
    ) -> dict:
        """
        Perform a one-shot condition check on a live stream.

        Args:
            stream_url: YouTube Live URL or RTSP stream
            condition: Yes/no question (e.g., "Is it raining?")
            include_frame: Include base64 frame in response

        Returns:
            dict with keys: triggered (bool), explanation (str), latency_ms (int)

        Example:
            >>> result = client.check(url, "Are there people visible?")
            >>> if result["triggered"]:
            ...     print(result["explanation"])
        """
        return self._request("POST", "/check-once", json={
            "stream_url": stream_url,
            "condition": condition,
            "include_frame": include_frame
        })

    def monitor(
        self,
        stream_url: str,
        condition: str,
        webhook_url: str,
        interval_seconds: int = 10
    ) -> dict:
        """
        Start continuous monitoring of a live stream.

        Checks the condition at regular intervals and sends webhooks when triggered.
        Jobs auto-stop after 10 minutes.

        Args:
            stream_url: YouTube Live URL or RTSP stream
            condition: Yes/no question to watch for
            webhook_url: URL to receive notifications
            interval_seconds: Check interval (5-300, default 10)

        Returns:
            dict with job_id and status

        Example:
            >>> job = client.monitor(url, "Is there a fire?", "https://my.webhook/alert")
            >>> print(f"Monitoring started: {job['job_id']}")
        """
        return self._request("POST", "/live-monitor", json={
            "stream_url": stream_url,
            "condition": condition,
            "webhook_url": webhook_url,
            "interval_seconds": interval_seconds
        })

    def digest(
        self,
        stream_url: str,
        webhook_url: str,
        window_minutes: int = 10,
        capture_interval_seconds: int = 60
    ) -> dict:
        """
        Start a stream summarization job.

        Captures frames at intervals and generates narrative summaries.

        Args:
            stream_url: YouTube Live URL or RTSP stream
            webhook_url: URL to receive summaries
            window_minutes: Summary window duration (1-60, default 10)
            capture_interval_seconds: Frame capture interval (10-300, default 60)

        Returns:
            dict with job_id and status

        Example:
            >>> job = client.digest(url, "https://my.webhook/summary", window_minutes=5)
            >>> print(f"Digest started: {job['job_id']}")
        """
        return self._request("POST", "/live-digest", json={
            "stream_url": stream_url,
            "webhook_url": webhook_url,
            "window_minutes": window_minutes,
            "capture_interval_seconds": capture_interval_seconds
        })

    def list_jobs(self) -> dict:
        """
        List all active and recent jobs.

        Returns:
            dict with jobs list
        """
        return self._request("GET", "/jobs")

    def get_job(self, job_id: str) -> dict:
        """
        Get status of a specific job.

        Args:
            job_id: Job ID from monitor() or digest()

        Returns:
            dict with job status and details
        """
        return self._request("GET", f"/jobs/{job_id}")

    def cancel_job(self, job_id: str) -> dict:
        """
        Cancel a running job.

        Args:
            job_id: Job ID to cancel

        Returns:
            dict with cancellation status
        """
        return self._request("DELETE", f"/jobs/{job_id}")
