"""Summarize per-chain raw counts; use chain spread, not i.i.d. binomial bars."""
import csv
import itertools
import sys

FIELDS = ("double_entry", "selected_match", "odd_window", "odd_full", "complete_window", "complete_full")


def main(path):
    with open(path, newline="") as fh:
        rows = list(csv.DictReader(fh))
    print("| R | H | 端点候选数 | 样本 | 双进入 | 单点匹配 | 奇边（窗内） | 奇边（全盒） | 补全（窗内） | 补全（全盒） |")
    print("|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|")
    settings = ("geometry", "beta", "R", "box_half")
    for key, group in itertools.groupby(rows, key=lambda r: tuple(r[k] for k in settings)):
        run = list(group)
        _, _, r, h = key
        n = sum(int(row["samples"]) for row in run)
        def avg(field):
            return sum(int(row[field]) for row in run) / n
        print("|", " | ".join([r,h,run[0]["source_sites"],str(n)] + [f"{100*avg(f):.1f}%" for f in FIELDS]), "|")
        entry = avg("double_entry")
        print(f"R={r},H={h}: acceptance {n/sum(int(x['proposals_A']) for x in run):.3%},"
              f" {n/sum(int(x['proposals_B']) for x in run):.3%};"
              f" odd-window by chain {[(int(x['odd_window'])/int(x['samples'])) for x in run]};"
              f" selected conditional on both entry={avg('selected_match')/entry:.3%}" if entry else "no double entries",
              file=sys.stderr)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: summary.py pilot.csv")
    main(sys.argv[1])
