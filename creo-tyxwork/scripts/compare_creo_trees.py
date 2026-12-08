"""Compare native Creo model-tree text exports for two versions of one PRT."""

import argparse
import re
import sys
from pathlib import Path


FEATURE_ROW = re.compile(r"^[ \t]{2,}(.+?)[ \t]{2,}(\d+)[ \t]+(\d+)[ \t]+(.+?)\s*$")
ROOT_ROW = re.compile(r"^ ?(.+\.(PRT|ASM))\s*$", re.IGNORECASE)
COLUMN_GAP = re.compile(r"[ \t]{2,}|\t")
ABNORMAL_STATUS = re.compile(
    r"\b(?:failed|suppressed|unregenerated|not regenerated)\b|失败|已阻止|已抑制|未再生",
    re.IGNORECASE,
)


def read_part_tree(path, encoding):
    lines = path.read_text(encoding=encoding).splitlines()
    models = [match for line in lines if (match := ROOT_ROW.fullmatch(line))]
    if not models or models[0].group(2).upper() != "PRT":
        raise ValueError(f"{path}: expected a single Creo PRT model tree")
    root = models[0].group(1)
    features = {}
    abnormal = []
    for line in lines:
        match = FEATURE_ROW.fullmatch(line)
        if not match:
            continue
        name, number, raw_id, descriptor = match.groups()
        feature_id = int(raw_id)
        columns = COLUMN_GAP.split(descriptor, maxsplit=1)
        feature_type = columns[0]
        if len(columns) == 2 and ABNORMAL_STATUS.search(columns[1]):
            abnormal.append((feature_id, name.strip(), columns[1]))
        # Creo can list a feature under its body and again in the full tree.
        features[feature_id] = (int(number), name.strip(), feature_type)

    if not features:
        raise ValueError(f"{path}: no feature rows with both feature number and ID")
    return root, features, sorted(set(abnormal))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("result", type=Path)
    parser.add_argument("--encoding", default="utf-8-sig")
    args = parser.parse_args()

    try:
        old_root, old, _ = read_part_tree(args.source, args.encoding)
        new_root, new, abnormal = read_part_tree(args.result, args.encoding)
    except (OSError, UnicodeError, LookupError, ValueError) as error:
        print(error, file=sys.stderr)
        return 2

    old_order = sorted(old, key=lambda feature_id: old[feature_id][0])
    new_order = sorted(new, key=lambda feature_id: new[feature_id][0])

    print(f"Source {old_root} ({len(old)} features)")
    print(f"Result {new_root} ({len(new)} features)")
    for feature_id in old_order:
        if feature_id not in new:
            print(f"Removed ID {feature_id}  {old[feature_id][1]}")
    for feature_id in new_order:
        if feature_id not in old:
            print(f"Added ID {feature_id}  {new[feature_id][1]}")
            continue
        if old[feature_id][1] != new[feature_id][1]:
            print(f"Name changed ID {feature_id}  {old[feature_id][1]} -> {new[feature_id][1]}")
        if old[feature_id][2] != new[feature_id][2]:
            print(f"Type changed ID {feature_id}  {old[feature_id][2]} -> {new[feature_id][2]}")

    common_order_matches = [i for i in old_order if i in new] == [i for i in new_order if i in old]
    print(f"Common IDs in same order: {'yes' if common_order_matches else 'no'}")
    for feature_id, name, status in abnormal:
        print(f"Result status ID {feature_id}  {name}  {status}")
    return 1 if abnormal else 0


if __name__ == "__main__":
    sys.exit(main())

