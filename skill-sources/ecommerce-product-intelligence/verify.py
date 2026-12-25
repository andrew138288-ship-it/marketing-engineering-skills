#!/usr/bin/env python3
import json, sys
from pathlib import Path

def validate(data):
    errors=[]
    for field in ("market","platform","category","currency","period","budget","target_contribution_profit","candidates"):
        if field not in data: errors.append(f"missing: {field}")
    for i,item in enumerate(data.get("candidates",[])):
        required=("net_price","procurement","packaging","shipping","duties","payment_fee","expected_service_loss","acquisition_cost","evidence")
        for field in required:
            if field not in item: errors.append(f"candidate[{i}] missing: {field}")
        if all(field in item for field in required[:-1]):
            contribution=item["net_price"]-sum(item[k] for k in required[1:-1])
            if contribution < 0: errors.append(f"candidate[{i}] negative contribution")
        if not item.get("evidence"): errors.append(f"candidate[{i}] has no evidence")
    experiment=data.get("experiment",{})
    for field in ("budget","minimum_sample","window_days","stop_loss","success_metric"):
        if field not in experiment: errors.append(f"experiment missing: {field}")
    return errors

if __name__=="__main__":
    path=Path(sys.argv[1] if len(sys.argv)>1 else "example.json")
    errors=validate(json.loads(path.read_text(encoding="utf-8")))
    print("\n".join(errors) if errors else "PASS: input structure and contribution checks")
    raise SystemExit(bool(errors))
