"""Synthetic event processing; no broker or network access."""
class Processor:
    def __init__(self):
        self.seen = set()
    def process(self, event):
        key = event.get("id")
        if not isinstance(key, str) or not key.strip() or event.get("action") not in {"START", "STOP"}:
            return "INVALID"
        if key in self.seen:
            return "DUPLICATE"
        self.seen.add(key)
        return "SIMULATED"

if __name__ == "__main__":
    p = Processor()
    event = {"id": "demo-1", "action": "START"}
    assert p.process(event) == "SIMULATED"
    assert p.process(event) == "DUPLICATE"
    assert p.process({"id": "", "action": "START"}) == "INVALID"
    assert p.process({"id": "demo-2", "action": "UNKNOWN"}) == "INVALID"
    print("Four synthetic event checks passed")
