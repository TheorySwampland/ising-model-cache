# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.5"]
# ///
"""Check the saved last state of each large chain against its last scalar records."""

import numpy as np

from estimate import ROOT, load


def main():
    for tag in ("a", "b"):
        for kind in ("warm", "quick", "full"):
            f = ROOT / "build" / f"{kind}-{tag}.bin"
            if not f.exists():
                raise FileNotFoundError("run this check before clearing build/ " + str(f))
            assert f.stat().st_size == 32 + 348**3
            s = np.memmap(f, mode="r", dtype=np.int8, offset=32, shape=(348, 348, 348))
            assert np.count_nonzero(s * s - 1) == 0
            m = float(s.mean())
            e = sum(np.mean(s * np.roll(s, 1, axis=d)) for d in range(3)) / 3
            rec = load(kind, tag)[-1]
            np.testing.assert_allclose([m, e], [rec["m"], rec["energy"]], rtol=0, atol=1.0e-11)
            print(
                f"{kind}-{tag}: spin count {s.size}; energy {e:.11f} and magnetization {m:.11f} agree."
            )


if __name__ == "__main__":
    main()
