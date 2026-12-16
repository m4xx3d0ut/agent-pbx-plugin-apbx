"""Apbx coordinator package metadata."""


def run(request: dict) -> dict:
    """Return a readiness summary through the generic author contract."""
    if request["api_version"] != "agent-pbx.agent-plugin-request/v1":
        raise ValueError("unsupported request contract")
    return {"api_version": "agent-pbx.agent-plugin-result/v1", "level": "info",
            "summary": "Apbx uses its owner-enrolled native Agent seat."}
