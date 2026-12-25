"""Offline example with synthetic campaign data."""
from tempfile import TemporaryDirectory
from pathlib import Path
from runtime.adapters import AdapterRegistry
from runtime.automation import Automation

if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        app = Automation(Path(folder) / "example.db", AdapterRegistry())
        try:
            inputs = {
                "research": {"evidence": ["Synthetic interview: reporting takes too long"]},
                "strategy": {"audience": "Shop owners", "angle": "Weekly reporting",
                             "proof": "Demo only", "offer": "Trial"},
                "content": {},
                "ads": {"target": 100, "spend": 300, "signups": 0, "window_complete": True},
                "search": {"connected": False},
                "outbound": {"opt_out": True},
                "retention": {"completed": True},
                "analytics": {"cost": 300, "margin": 450},
            }
            for kind, amount in [("cost", 300), ("revenue", 900)]:
                app.brain.event("demo", kind, "week1", kind, amount, "USD")
            run = app.run("demo", "week1", inputs, ["postiz"])
            for name, row in run["plan"]["agents"].items():
                print(name, row["state"], row["decision"])
            print("Postiz", run["calls"]["postiz"]["reason"])
            print("ROAS", run["metrics"]["roas"])
            assert run["metrics"]["roas"] == 3
            assert run["plan"]["agents"]["ads"]["state"] == "approval_required"
            assert not run["external_executed"]
        finally:
            app.brain.db.close()
            app.db.close()
