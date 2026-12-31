"""Census kiem chung headline cua arXiv:2612.43640 (CriticHand) bang so hoc huu ti.

Abstract in: voi mot gio video egocentric khong nhan, CriticHand cai thien
cac model tai tao tay 3D off-the-shelf tot nhat hien nay, giam loi tay 3D
camera-space 33-74%, dong thoi cai thien tren mot domain chua thay khi
thich ung; huan luyen chung voi du lieu co nhan cai thien them tren domain
khong nhan va "largely preserving" do chinh xac tren domain co nhan.

Abstract KHONG in: loi tuyet doi hai phia (don vi gi) dung sau khoang
33-74%, dau nao cua khoang ung model/domain nao, ten cac model bi cai
thien va ten video diffusion critic, ten benchmark/domain (ke ca domain
unseen), n frame/video/nguoi trong mot gio va n mau test, muc cai thien
tren domain unseen, muc "largely preserving", seed/CI. Module nay chi suy
ra nhung gi cac con so da in ep duoc. Thu vien chuan thuan.
"""
from fractions import Fraction
import math

# --- Cac con so abstract da in ---
REDUCTION_LO = Fraction(33, 100)   # giam loi 33% (dau thap)
REDUCTION_HI = Fraction(74, 100)   # giam loi 74% (dau cao)
ADAPT_SECONDS = 3600               # mot gio video khong nhan


def remaining(reduction):
    """Phan loi con lai sau khi giam `reduction` (ti le cua baseline)."""
    return Fraction(1) - reduction


def improvement_factor(reduction):
    """Baseline gap may lan loi sau thich ung: 1 / (1 - reduction)."""
    return Fraction(1) / remaining(reduction)


def final_error(baseline_error, reduction):
    return baseline_error * remaining(reduction)


def saved_error(baseline_error, reduction):
    return baseline_error * reduction


def rounding_interval(pct_int):
    """Khoang gia tri that (%) lam tron thanh so nguyen pct_int: [x-0.5, x+0.5)."""
    return Fraction(2 * pct_int - 1, 2), Fraction(2 * pct_int + 1, 2)


def mean_bounds_with_extremes(k, lo=REDUCTION_LO, hi=REDUCTION_HI):
    """k gia tri trong [lo, hi], ca hai cuc tri deu dat duoc: chan cua mean.

    Mean thap nhat khi mot gia tri o hi va k-1 gia tri o lo; cao nhat nguoc lai.
    k (so model/domain) khong duoc in trong abstract.
    """
    if k < 2:
        raise ValueError("can it nhat 2 gia tri de co khoang")
    mean_min = (hi + lo * (k - 1)) / k
    mean_max = (lo + hi * (k - 1)) / k
    return mean_min, mean_max


def adapted_still_worse_ratio(reduction_weak, reduction_strong):
    """Ti le baseline yeu/manh toi thieu de model yeu da thich ung van thua
    model manh chua thich ung: baseline_yeu * (1-r_yeu) > baseline_manh
    khi ti le > 1/(1-r_yeu). reduction_strong chi de doi chieu muc dich.
    """
    return improvement_factor(reduction_weak)


def frames_in_hour(fps):
    return ADAPT_SECONDS * fps


def independent_samples(decorrelation_seconds):
    """So mau doc lap toi da trong mot gio neu can cach nhau tau giay."""
    return Fraction(ADAPT_SECONDS) / Fraction(decorrelation_seconds)


def min_bias_share_rms(reduction):
    """Neu loi RMS phan ra bias camera-space co dinh + phan con lai vuong goc,
    va chi bias bi sua: phan con lai a <= (1-r)E nen bias ban dau
    b = sqrt(E^2 - a^2) >= E*sqrt(1-(1-r)^2). Tra ti le b/E toi thieu.
    """
    rem = float(remaining(reduction))
    return math.sqrt(1.0 - rem * rem)


def paired_n_for_z(reduction, cv_diff, z=1.96):
    """n cap ghep de muc giam trung binh r*E dat z, khi SD chenh theo cap
    la cv_diff*E: n = (z*cv/r)^2. Abstract khong in n hay do phan tan.
    """
    return (z * cv_diff / float(reduction)) ** 2


def sign_test_p(k):
    """P ca k tuyen bo dinh tinh deu thuan loi neu doc lap va khong hieu ung."""
    return Fraction(1, 2 ** k)
