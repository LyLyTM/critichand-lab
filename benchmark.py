"""6 bang census cho headline CriticHand (arXiv:2612.43640)."""
from fractions import Fraction

from critichand_lab import (
    REDUCTION_LO, REDUCTION_HI, remaining, improvement_factor, final_error,
    saved_error, mean_bounds_with_extremes, frames_in_hour,
    independent_samples, min_bias_share_rms, paired_n_for_z,
)


def pct(fr):
    return f"{float(fr) * 100:.2f}%"


print("Bang 1: khoang 33-74% doi ra phan con lai va he so cai thien")
for r in (REDUCTION_LO, REDUCTION_HI):
    print(f"  giam {pct(r)}: con lai {pct(remaining(r))}, "
          f"baseline gap {float(improvement_factor(r)):.4f}x loi sau")
print(f"  dau cao/dau thap = {float(REDUCTION_HI / REDUCTION_LO):.4f}x; "
      f"phan con lai chenh {float(remaining(REDUCTION_LO) / remaining(REDUCTION_HI)):.4f}x")

print("Bang 2: cung phan tram, loi tuyet doi khac han (don vi gia dinh mm)")
for base in (10, 30, 50, 100):
    print(f"  baseline {base}: giam 33% -> {float(final_error(Fraction(base), REDUCTION_LO)):.1f} "
          f"(tiet kiem {float(saved_error(Fraction(base), REDUCTION_LO)):.1f}); "
          f"giam 74% -> {float(final_error(Fraction(base), REDUCTION_HI)):.1f} "
          f"(tiet kiem {float(saved_error(Fraction(base), REDUCTION_HI)):.1f})")

print("Bang 3: mean cua k gia tri trong [33,74]% khi ca hai cuc tri deu dat")
for k in (2, 3, 5, 10):
    lo, hi = mean_bounds_with_extremes(k)
    print(f"  k={k}: mean trong [{pct(lo)}, {pct(hi)}]")

print("Bang 4: mot gio video = bao nhieu frame / mau doc lap toi da")
for fps in (24, 30, 60):
    print(f"  {fps} fps: {frames_in_hour(fps)} frame")
for tau in (1, 5, 30):
    print(f"  khu tuong quan {tau}s: toi da {independent_samples(tau)} mau doc lap")

print("Bang 5: neu chi sua bias camera-space co dinh (mo hinh RMS vuong goc)")
for r in (REDUCTION_LO, REDUCTION_HI):
    print(f"  giam {pct(r)}: bias ban dau >= {min_bias_share_rms(r) * 100:.2f}% loi RMS")

print("Bang 6: n cap ghep cho z=1,96 theo do phan tan chenh (CV = SD/E)")
for r in (REDUCTION_LO, REDUCTION_HI):
    row = ", ".join(f"CV={cv}: n={paired_n_for_z(r, cv):.1f}" for cv in (0.5, 1.0))
    print(f"  giam {pct(r)}: {row}")
