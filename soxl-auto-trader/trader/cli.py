"""python -m trader.cli {cycle|learn|review|news}"""
import json
import sys


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "cycle"
    force = "--force" in sys.argv
    if cmd == "cycle":
        from .engine import run_cycle
        run_cycle(force=force)
    elif cmd == "learn":
        from .learner import run_learning
        r = run_learning()
        print(json.dumps({"full": r["full"], "oos": r["oos"], "params": r["brain"]["params"],
                          "weights": r["brain"]["weights"], "blocks": r["brain"]["blocks"]}, indent=1, default=str))
    elif cmd == "review":
        from .review import run_review
        print(run_review())
    elif cmd == "postmortem":
        from .review import run_postmortem
        print(run_postmortem())
    elif cmd == "budget":
        from .core import llm_budget
        print(json.dumps(llm_budget(), indent=1))
    elif cmd == "news":
        from .core import load_config
        from .news import maybe_update_news
        print(maybe_update_news(load_config(), force=True))
    else:
        sys.exit(f"unknown command {cmd}")


if __name__ == "__main__":
    main()
