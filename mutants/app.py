from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime, timedelta
import re

app = Flask(__name__)
app.secret_key = "rahasia"  # untuk flash messages

# Simulasi penyimpanan sementara (list of dict)
targets = []
from typing import Annotated
from typing import Callable
from typing import ClassVar

MutantDict = Annotated[dict[str, Callable], "Mutant"] # type: ignore


def _mutmut_trampoline(orig, mutants, call_args, call_kwargs, self_arg = None): # type: ignore
    """Forward call to original or mutated function, depending on the environment"""
    import os # type: ignore
    mutant_under_test = os.environ['MUTANT_UNDER_TEST'] # type: ignore
    if mutant_under_test == 'fail': # type: ignore
        from mutmut.__main__ import MutmutProgrammaticFailException # type: ignore
        raise MutmutProgrammaticFailException('Failed programmatically')       # type: ignore
    elif mutant_under_test == 'stats': # type: ignore
        from mutmut.__main__ import record_trampoline_hit # type: ignore
        record_trampoline_hit(orig.__module__ + '.' + orig.__name__) # type: ignore
        # (for class methods, orig is bound and thus does not need the explicit self argument)
        result = orig(*call_args, **call_kwargs) # type: ignore
        return result # type: ignore
    prefix = orig.__module__ + '.' + orig.__name__ + '__mutmut_' # type: ignore
    if not mutant_under_test.startswith(prefix): # type: ignore
        result = orig(*call_args, **call_kwargs) # type: ignore
        return result # type: ignore
    mutant_name = mutant_under_test.rpartition('.')[-1] # type: ignore
    if self_arg is not None: # type: ignore
        # call to a class method where self is not bound
        result = mutants[mutant_name](self_arg, *call_args, **call_kwargs) # type: ignore
    else:
        result = mutants[mutant_name](*call_args, **call_kwargs) # type: ignore
    return result # type: ignore


def validate_nama(nama):
    args = [nama]# type: ignore
    kwargs = {}# type: ignore
    return _mutmut_trampoline(x_validate_nama__mutmut_orig, x_validate_nama__mutmut_mutants, args, kwargs, None)


def x_validate_nama__mutmut_orig(nama):
    """Validasi field Nama Target"""
    if not nama:
        return False, "Nama target wajib diisi."
    if len(nama) > 50:
        return False, "Nama target maksimal 50 karakter."
    if not re.match(r"^[a-zA-Z0-9\s]+$", nama):
        return False, "Nama target hanya boleh huruf, angka, dan spasi."
    return True, ""


def x_validate_nama__mutmut_1(nama):
    """Validasi field Nama Target"""
    if nama:
        return False, "Nama target wajib diisi."
    if len(nama) > 50:
        return False, "Nama target maksimal 50 karakter."
    if not re.match(r"^[a-zA-Z0-9\s]+$", nama):
        return False, "Nama target hanya boleh huruf, angka, dan spasi."
    return True, ""


def x_validate_nama__mutmut_2(nama):
    """Validasi field Nama Target"""
    if not nama:
        return True, "Nama target wajib diisi."
    if len(nama) > 50:
        return False, "Nama target maksimal 50 karakter."
    if not re.match(r"^[a-zA-Z0-9\s]+$", nama):
        return False, "Nama target hanya boleh huruf, angka, dan spasi."
    return True, ""


def x_validate_nama__mutmut_3(nama):
    """Validasi field Nama Target"""
    if not nama:
        return False, "XXNama target wajib diisi.XX"
    if len(nama) > 50:
        return False, "Nama target maksimal 50 karakter."
    if not re.match(r"^[a-zA-Z0-9\s]+$", nama):
        return False, "Nama target hanya boleh huruf, angka, dan spasi."
    return True, ""


def x_validate_nama__mutmut_4(nama):
    """Validasi field Nama Target"""
    if not nama:
        return False, "nama target wajib diisi."
    if len(nama) > 50:
        return False, "Nama target maksimal 50 karakter."
    if not re.match(r"^[a-zA-Z0-9\s]+$", nama):
        return False, "Nama target hanya boleh huruf, angka, dan spasi."
    return True, ""


def x_validate_nama__mutmut_5(nama):
    """Validasi field Nama Target"""
    if not nama:
        return False, "NAMA TARGET WAJIB DIISI."
    if len(nama) > 50:
        return False, "Nama target maksimal 50 karakter."
    if not re.match(r"^[a-zA-Z0-9\s]+$", nama):
        return False, "Nama target hanya boleh huruf, angka, dan spasi."
    return True, ""


def x_validate_nama__mutmut_6(nama):
    """Validasi field Nama Target"""
    if not nama:
        return False, "Nama target wajib diisi."
    if len(nama) >= 50:
        return False, "Nama target maksimal 50 karakter."
    if not re.match(r"^[a-zA-Z0-9\s]+$", nama):
        return False, "Nama target hanya boleh huruf, angka, dan spasi."
    return True, ""


def x_validate_nama__mutmut_7(nama):
    """Validasi field Nama Target"""
    if not nama:
        return False, "Nama target wajib diisi."
    if len(nama) > 51:
        return False, "Nama target maksimal 50 karakter."
    if not re.match(r"^[a-zA-Z0-9\s]+$", nama):
        return False, "Nama target hanya boleh huruf, angka, dan spasi."
    return True, ""


def x_validate_nama__mutmut_8(nama):
    """Validasi field Nama Target"""
    if not nama:
        return False, "Nama target wajib diisi."
    if len(nama) > 50:
        return True, "Nama target maksimal 50 karakter."
    if not re.match(r"^[a-zA-Z0-9\s]+$", nama):
        return False, "Nama target hanya boleh huruf, angka, dan spasi."
    return True, ""


def x_validate_nama__mutmut_9(nama):
    """Validasi field Nama Target"""
    if not nama:
        return False, "Nama target wajib diisi."
    if len(nama) > 50:
        return False, "XXNama target maksimal 50 karakter.XX"
    if not re.match(r"^[a-zA-Z0-9\s]+$", nama):
        return False, "Nama target hanya boleh huruf, angka, dan spasi."
    return True, ""


def x_validate_nama__mutmut_10(nama):
    """Validasi field Nama Target"""
    if not nama:
        return False, "Nama target wajib diisi."
    if len(nama) > 50:
        return False, "nama target maksimal 50 karakter."
    if not re.match(r"^[a-zA-Z0-9\s]+$", nama):
        return False, "Nama target hanya boleh huruf, angka, dan spasi."
    return True, ""


def x_validate_nama__mutmut_11(nama):
    """Validasi field Nama Target"""
    if not nama:
        return False, "Nama target wajib diisi."
    if len(nama) > 50:
        return False, "NAMA TARGET MAKSIMAL 50 KARAKTER."
    if not re.match(r"^[a-zA-Z0-9\s]+$", nama):
        return False, "Nama target hanya boleh huruf, angka, dan spasi."
    return True, ""


def x_validate_nama__mutmut_12(nama):
    """Validasi field Nama Target"""
    if not nama:
        return False, "Nama target wajib diisi."
    if len(nama) > 50:
        return False, "Nama target maksimal 50 karakter."
    if re.match(r"^[a-zA-Z0-9\s]+$", nama):
        return False, "Nama target hanya boleh huruf, angka, dan spasi."
    return True, ""


def x_validate_nama__mutmut_13(nama):
    """Validasi field Nama Target"""
    if not nama:
        return False, "Nama target wajib diisi."
    if len(nama) > 50:
        return False, "Nama target maksimal 50 karakter."
    if not re.match(None, nama):
        return False, "Nama target hanya boleh huruf, angka, dan spasi."
    return True, ""


def x_validate_nama__mutmut_14(nama):
    """Validasi field Nama Target"""
    if not nama:
        return False, "Nama target wajib diisi."
    if len(nama) > 50:
        return False, "Nama target maksimal 50 karakter."
    if not re.match(r"^[a-zA-Z0-9\s]+$", None):
        return False, "Nama target hanya boleh huruf, angka, dan spasi."
    return True, ""


def x_validate_nama__mutmut_15(nama):
    """Validasi field Nama Target"""
    if not nama:
        return False, "Nama target wajib diisi."
    if len(nama) > 50:
        return False, "Nama target maksimal 50 karakter."
    if not re.match(nama):
        return False, "Nama target hanya boleh huruf, angka, dan spasi."
    return True, ""


def x_validate_nama__mutmut_16(nama):
    """Validasi field Nama Target"""
    if not nama:
        return False, "Nama target wajib diisi."
    if len(nama) > 50:
        return False, "Nama target maksimal 50 karakter."
    if not re.match(r"^[a-zA-Z0-9\s]+$", ):
        return False, "Nama target hanya boleh huruf, angka, dan spasi."
    return True, ""


def x_validate_nama__mutmut_17(nama):
    """Validasi field Nama Target"""
    if not nama:
        return False, "Nama target wajib diisi."
    if len(nama) > 50:
        return False, "Nama target maksimal 50 karakter."
    if not re.match(r"XX^[a-zA-Z0-9\s]+$XX", nama):
        return False, "Nama target hanya boleh huruf, angka, dan spasi."
    return True, ""


def x_validate_nama__mutmut_18(nama):
    """Validasi field Nama Target"""
    if not nama:
        return False, "Nama target wajib diisi."
    if len(nama) > 50:
        return False, "Nama target maksimal 50 karakter."
    if not re.match(r"^[a-za-z0-9\s]+$", nama):
        return False, "Nama target hanya boleh huruf, angka, dan spasi."
    return True, ""


def x_validate_nama__mutmut_19(nama):
    """Validasi field Nama Target"""
    if not nama:
        return False, "Nama target wajib diisi."
    if len(nama) > 50:
        return False, "Nama target maksimal 50 karakter."
    if not re.match(r"^[A-ZA-Z0-9\s]+$", nama):
        return False, "Nama target hanya boleh huruf, angka, dan spasi."
    return True, ""


def x_validate_nama__mutmut_20(nama):
    """Validasi field Nama Target"""
    if not nama:
        return False, "Nama target wajib diisi."
    if len(nama) > 50:
        return False, "Nama target maksimal 50 karakter."
    if not re.match(r"^[a-zA-Z0-9\s]+$", nama):
        return True, "Nama target hanya boleh huruf, angka, dan spasi."
    return True, ""


def x_validate_nama__mutmut_21(nama):
    """Validasi field Nama Target"""
    if not nama:
        return False, "Nama target wajib diisi."
    if len(nama) > 50:
        return False, "Nama target maksimal 50 karakter."
    if not re.match(r"^[a-zA-Z0-9\s]+$", nama):
        return False, "XXNama target hanya boleh huruf, angka, dan spasi.XX"
    return True, ""


def x_validate_nama__mutmut_22(nama):
    """Validasi field Nama Target"""
    if not nama:
        return False, "Nama target wajib diisi."
    if len(nama) > 50:
        return False, "Nama target maksimal 50 karakter."
    if not re.match(r"^[a-zA-Z0-9\s]+$", nama):
        return False, "nama target hanya boleh huruf, angka, dan spasi."
    return True, ""


def x_validate_nama__mutmut_23(nama):
    """Validasi field Nama Target"""
    if not nama:
        return False, "Nama target wajib diisi."
    if len(nama) > 50:
        return False, "Nama target maksimal 50 karakter."
    if not re.match(r"^[a-zA-Z0-9\s]+$", nama):
        return False, "NAMA TARGET HANYA BOLEH HURUF, ANGKA, DAN SPASI."
    return True, ""


def x_validate_nama__mutmut_24(nama):
    """Validasi field Nama Target"""
    if not nama:
        return False, "Nama target wajib diisi."
    if len(nama) > 50:
        return False, "Nama target maksimal 50 karakter."
    if not re.match(r"^[a-zA-Z0-9\s]+$", nama):
        return False, "Nama target hanya boleh huruf, angka, dan spasi."
    return False, ""


def x_validate_nama__mutmut_25(nama):
    """Validasi field Nama Target"""
    if not nama:
        return False, "Nama target wajib diisi."
    if len(nama) > 50:
        return False, "Nama target maksimal 50 karakter."
    if not re.match(r"^[a-zA-Z0-9\s]+$", nama):
        return False, "Nama target hanya boleh huruf, angka, dan spasi."
    return True, "XXXX"

x_validate_nama__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
'x_validate_nama__mutmut_1': x_validate_nama__mutmut_1, 
    'x_validate_nama__mutmut_2': x_validate_nama__mutmut_2, 
    'x_validate_nama__mutmut_3': x_validate_nama__mutmut_3, 
    'x_validate_nama__mutmut_4': x_validate_nama__mutmut_4, 
    'x_validate_nama__mutmut_5': x_validate_nama__mutmut_5, 
    'x_validate_nama__mutmut_6': x_validate_nama__mutmut_6, 
    'x_validate_nama__mutmut_7': x_validate_nama__mutmut_7, 
    'x_validate_nama__mutmut_8': x_validate_nama__mutmut_8, 
    'x_validate_nama__mutmut_9': x_validate_nama__mutmut_9, 
    'x_validate_nama__mutmut_10': x_validate_nama__mutmut_10, 
    'x_validate_nama__mutmut_11': x_validate_nama__mutmut_11, 
    'x_validate_nama__mutmut_12': x_validate_nama__mutmut_12, 
    'x_validate_nama__mutmut_13': x_validate_nama__mutmut_13, 
    'x_validate_nama__mutmut_14': x_validate_nama__mutmut_14, 
    'x_validate_nama__mutmut_15': x_validate_nama__mutmut_15, 
    'x_validate_nama__mutmut_16': x_validate_nama__mutmut_16, 
    'x_validate_nama__mutmut_17': x_validate_nama__mutmut_17, 
    'x_validate_nama__mutmut_18': x_validate_nama__mutmut_18, 
    'x_validate_nama__mutmut_19': x_validate_nama__mutmut_19, 
    'x_validate_nama__mutmut_20': x_validate_nama__mutmut_20, 
    'x_validate_nama__mutmut_21': x_validate_nama__mutmut_21, 
    'x_validate_nama__mutmut_22': x_validate_nama__mutmut_22, 
    'x_validate_nama__mutmut_23': x_validate_nama__mutmut_23, 
    'x_validate_nama__mutmut_24': x_validate_nama__mutmut_24, 
    'x_validate_nama__mutmut_25': x_validate_nama__mutmut_25
}
x_validate_nama__mutmut_orig.__name__ = 'x_validate_nama'


def validate_nominal(nominal_str):
    args = [nominal_str]# type: ignore
    kwargs = {}# type: ignore
    return _mutmut_trampoline(x_validate_nominal__mutmut_orig, x_validate_nominal__mutmut_mutants, args, kwargs, None)


def x_validate_nominal__mutmut_orig(nominal_str):
    """Validasi field Target Nominal"""
    try:
        nominal = int(nominal_str)
    except ValueError:
        return False, "Target nominal harus berupa angka."
    if nominal < 100000:
        return False, "Target nominal minimal Rp 100.000."
    if nominal > 100000000:
        return False, "Target nominal maksimal Rp 100.000.000."
    return True, nominal


def x_validate_nominal__mutmut_1(nominal_str):
    """Validasi field Target Nominal"""
    try:
        nominal = None
    except ValueError:
        return False, "Target nominal harus berupa angka."
    if nominal < 100000:
        return False, "Target nominal minimal Rp 100.000."
    if nominal > 100000000:
        return False, "Target nominal maksimal Rp 100.000.000."
    return True, nominal


def x_validate_nominal__mutmut_2(nominal_str):
    """Validasi field Target Nominal"""
    try:
        nominal = int(None)
    except ValueError:
        return False, "Target nominal harus berupa angka."
    if nominal < 100000:
        return False, "Target nominal minimal Rp 100.000."
    if nominal > 100000000:
        return False, "Target nominal maksimal Rp 100.000.000."
    return True, nominal


def x_validate_nominal__mutmut_3(nominal_str):
    """Validasi field Target Nominal"""
    try:
        nominal = int(nominal_str)
    except ValueError:
        return True, "Target nominal harus berupa angka."
    if nominal < 100000:
        return False, "Target nominal minimal Rp 100.000."
    if nominal > 100000000:
        return False, "Target nominal maksimal Rp 100.000.000."
    return True, nominal


def x_validate_nominal__mutmut_4(nominal_str):
    """Validasi field Target Nominal"""
    try:
        nominal = int(nominal_str)
    except ValueError:
        return False, "XXTarget nominal harus berupa angka.XX"
    if nominal < 100000:
        return False, "Target nominal minimal Rp 100.000."
    if nominal > 100000000:
        return False, "Target nominal maksimal Rp 100.000.000."
    return True, nominal


def x_validate_nominal__mutmut_5(nominal_str):
    """Validasi field Target Nominal"""
    try:
        nominal = int(nominal_str)
    except ValueError:
        return False, "target nominal harus berupa angka."
    if nominal < 100000:
        return False, "Target nominal minimal Rp 100.000."
    if nominal > 100000000:
        return False, "Target nominal maksimal Rp 100.000.000."
    return True, nominal


def x_validate_nominal__mutmut_6(nominal_str):
    """Validasi field Target Nominal"""
    try:
        nominal = int(nominal_str)
    except ValueError:
        return False, "TARGET NOMINAL HARUS BERUPA ANGKA."
    if nominal < 100000:
        return False, "Target nominal minimal Rp 100.000."
    if nominal > 100000000:
        return False, "Target nominal maksimal Rp 100.000.000."
    return True, nominal


def x_validate_nominal__mutmut_7(nominal_str):
    """Validasi field Target Nominal"""
    try:
        nominal = int(nominal_str)
    except ValueError:
        return False, "Target nominal harus berupa angka."
    if nominal <= 100000:
        return False, "Target nominal minimal Rp 100.000."
    if nominal > 100000000:
        return False, "Target nominal maksimal Rp 100.000.000."
    return True, nominal


def x_validate_nominal__mutmut_8(nominal_str):
    """Validasi field Target Nominal"""
    try:
        nominal = int(nominal_str)
    except ValueError:
        return False, "Target nominal harus berupa angka."
    if nominal < 100001:
        return False, "Target nominal minimal Rp 100.000."
    if nominal > 100000000:
        return False, "Target nominal maksimal Rp 100.000.000."
    return True, nominal


def x_validate_nominal__mutmut_9(nominal_str):
    """Validasi field Target Nominal"""
    try:
        nominal = int(nominal_str)
    except ValueError:
        return False, "Target nominal harus berupa angka."
    if nominal < 100000:
        return True, "Target nominal minimal Rp 100.000."
    if nominal > 100000000:
        return False, "Target nominal maksimal Rp 100.000.000."
    return True, nominal


def x_validate_nominal__mutmut_10(nominal_str):
    """Validasi field Target Nominal"""
    try:
        nominal = int(nominal_str)
    except ValueError:
        return False, "Target nominal harus berupa angka."
    if nominal < 100000:
        return False, "XXTarget nominal minimal Rp 100.000.XX"
    if nominal > 100000000:
        return False, "Target nominal maksimal Rp 100.000.000."
    return True, nominal


def x_validate_nominal__mutmut_11(nominal_str):
    """Validasi field Target Nominal"""
    try:
        nominal = int(nominal_str)
    except ValueError:
        return False, "Target nominal harus berupa angka."
    if nominal < 100000:
        return False, "target nominal minimal rp 100.000."
    if nominal > 100000000:
        return False, "Target nominal maksimal Rp 100.000.000."
    return True, nominal


def x_validate_nominal__mutmut_12(nominal_str):
    """Validasi field Target Nominal"""
    try:
        nominal = int(nominal_str)
    except ValueError:
        return False, "Target nominal harus berupa angka."
    if nominal < 100000:
        return False, "TARGET NOMINAL MINIMAL RP 100.000."
    if nominal > 100000000:
        return False, "Target nominal maksimal Rp 100.000.000."
    return True, nominal


def x_validate_nominal__mutmut_13(nominal_str):
    """Validasi field Target Nominal"""
    try:
        nominal = int(nominal_str)
    except ValueError:
        return False, "Target nominal harus berupa angka."
    if nominal < 100000:
        return False, "Target nominal minimal Rp 100.000."
    if nominal >= 100000000:
        return False, "Target nominal maksimal Rp 100.000.000."
    return True, nominal


def x_validate_nominal__mutmut_14(nominal_str):
    """Validasi field Target Nominal"""
    try:
        nominal = int(nominal_str)
    except ValueError:
        return False, "Target nominal harus berupa angka."
    if nominal < 100000:
        return False, "Target nominal minimal Rp 100.000."
    if nominal > 100000001:
        return False, "Target nominal maksimal Rp 100.000.000."
    return True, nominal


def x_validate_nominal__mutmut_15(nominal_str):
    """Validasi field Target Nominal"""
    try:
        nominal = int(nominal_str)
    except ValueError:
        return False, "Target nominal harus berupa angka."
    if nominal < 100000:
        return False, "Target nominal minimal Rp 100.000."
    if nominal > 100000000:
        return True, "Target nominal maksimal Rp 100.000.000."
    return True, nominal


def x_validate_nominal__mutmut_16(nominal_str):
    """Validasi field Target Nominal"""
    try:
        nominal = int(nominal_str)
    except ValueError:
        return False, "Target nominal harus berupa angka."
    if nominal < 100000:
        return False, "Target nominal minimal Rp 100.000."
    if nominal > 100000000:
        return False, "XXTarget nominal maksimal Rp 100.000.000.XX"
    return True, nominal


def x_validate_nominal__mutmut_17(nominal_str):
    """Validasi field Target Nominal"""
    try:
        nominal = int(nominal_str)
    except ValueError:
        return False, "Target nominal harus berupa angka."
    if nominal < 100000:
        return False, "Target nominal minimal Rp 100.000."
    if nominal > 100000000:
        return False, "target nominal maksimal rp 100.000.000."
    return True, nominal


def x_validate_nominal__mutmut_18(nominal_str):
    """Validasi field Target Nominal"""
    try:
        nominal = int(nominal_str)
    except ValueError:
        return False, "Target nominal harus berupa angka."
    if nominal < 100000:
        return False, "Target nominal minimal Rp 100.000."
    if nominal > 100000000:
        return False, "TARGET NOMINAL MAKSIMAL RP 100.000.000."
    return True, nominal


def x_validate_nominal__mutmut_19(nominal_str):
    """Validasi field Target Nominal"""
    try:
        nominal = int(nominal_str)
    except ValueError:
        return False, "Target nominal harus berupa angka."
    if nominal < 100000:
        return False, "Target nominal minimal Rp 100.000."
    if nominal > 100000000:
        return False, "Target nominal maksimal Rp 100.000.000."
    return False, nominal

x_validate_nominal__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
'x_validate_nominal__mutmut_1': x_validate_nominal__mutmut_1, 
    'x_validate_nominal__mutmut_2': x_validate_nominal__mutmut_2, 
    'x_validate_nominal__mutmut_3': x_validate_nominal__mutmut_3, 
    'x_validate_nominal__mutmut_4': x_validate_nominal__mutmut_4, 
    'x_validate_nominal__mutmut_5': x_validate_nominal__mutmut_5, 
    'x_validate_nominal__mutmut_6': x_validate_nominal__mutmut_6, 
    'x_validate_nominal__mutmut_7': x_validate_nominal__mutmut_7, 
    'x_validate_nominal__mutmut_8': x_validate_nominal__mutmut_8, 
    'x_validate_nominal__mutmut_9': x_validate_nominal__mutmut_9, 
    'x_validate_nominal__mutmut_10': x_validate_nominal__mutmut_10, 
    'x_validate_nominal__mutmut_11': x_validate_nominal__mutmut_11, 
    'x_validate_nominal__mutmut_12': x_validate_nominal__mutmut_12, 
    'x_validate_nominal__mutmut_13': x_validate_nominal__mutmut_13, 
    'x_validate_nominal__mutmut_14': x_validate_nominal__mutmut_14, 
    'x_validate_nominal__mutmut_15': x_validate_nominal__mutmut_15, 
    'x_validate_nominal__mutmut_16': x_validate_nominal__mutmut_16, 
    'x_validate_nominal__mutmut_17': x_validate_nominal__mutmut_17, 
    'x_validate_nominal__mutmut_18': x_validate_nominal__mutmut_18, 
    'x_validate_nominal__mutmut_19': x_validate_nominal__mutmut_19
}
x_validate_nominal__mutmut_orig.__name__ = 'x_validate_nominal'


def validate_tanggal(tanggal_str):
    args = [tanggal_str]# type: ignore
    kwargs = {}# type: ignore
    return _mutmut_trampoline(x_validate_tanggal__mutmut_orig, x_validate_tanggal__mutmut_mutants, args, kwargs, None)


def x_validate_tanggal__mutmut_orig(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, "%Y-%m-%d").date()
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal < hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_1(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = None
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal < hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_2(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(None, "%Y-%m-%d").date()
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal < hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_3(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, None).date()
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal < hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_4(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime("%Y-%m-%d").date()
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal < hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_5(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, ).date()
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal < hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_6(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, "XX%Y-%m-%dXX").date()
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal < hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_7(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, "%y-%m-%d").date()
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal < hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_8(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, "%Y-%M-%D").date()
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal < hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_9(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, "%Y-%m-%d").date()
    except ValueError:
        return True, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal < hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_10(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, "%Y-%m-%d").date()
    except ValueError:
        return False, "XXFormat tanggal tidak valid.XX"

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal < hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_11(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, "%Y-%m-%d").date()
    except ValueError:
        return False, "format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal < hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_12(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, "%Y-%m-%d").date()
    except ValueError:
        return False, "FORMAT TANGGAL TIDAK VALID."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal < hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_13(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, "%Y-%m-%d").date()
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = None
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal < hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_14(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, "%Y-%m-%d").date()
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = None

    if tanggal < hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_15(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, "%Y-%m-%d").date()
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini - timedelta(days=365)

    if tanggal < hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_16(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, "%Y-%m-%d").date()
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=None)

    if tanggal < hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_17(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, "%Y-%m-%d").date()
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=366)

    if tanggal < hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_18(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, "%Y-%m-%d").date()
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal <= hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_19(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, "%Y-%m-%d").date()
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal < hari_ini:
        return True, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_20(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, "%Y-%m-%d").date()
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal < hari_ini:
        return False, "XXTanggal mulai tidak boleh kurang dari hari ini.XX"
    if tanggal > max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_21(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, "%Y-%m-%d").date()
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal < hari_ini:
        return False, "tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_22(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, "%Y-%m-%d").date()
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal < hari_ini:
        return False, "TANGGAL MULAI TIDAK BOLEH KURANG DARI HARI INI."
    if tanggal > max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_23(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, "%Y-%m-%d").date()
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal < hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal >= max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_24(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, "%Y-%m-%d").date()
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal < hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return True, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_25(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, "%Y-%m-%d").date()
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal < hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "XXTanggal mulai tidak boleh lebih dari 1 tahun ke depan.XX"

    return True, tanggal


def x_validate_tanggal__mutmut_26(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, "%Y-%m-%d").date()
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal < hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return True, tanggal


def x_validate_tanggal__mutmut_27(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, "%Y-%m-%d").date()
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal < hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "TANGGAL MULAI TIDAK BOLEH LEBIH DARI 1 TAHUN KE DEPAN."

    return True, tanggal


def x_validate_tanggal__mutmut_28(tanggal_str):
    """Validasi field Tanggal Mulai (format YYYY-MM-DD dari input date)"""
    try:
        tanggal = datetime.strptime(tanggal_str, "%Y-%m-%d").date()
    except ValueError:
        return False, "Format tanggal tidak valid."

    hari_ini = datetime.now().date()
    max_tanggal = hari_ini + timedelta(days=365)

    if tanggal < hari_ini:
        return False, "Tanggal mulai tidak boleh kurang dari hari ini."
    if tanggal > max_tanggal:
        return False, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan."

    return False, tanggal

x_validate_tanggal__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
'x_validate_tanggal__mutmut_1': x_validate_tanggal__mutmut_1, 
    'x_validate_tanggal__mutmut_2': x_validate_tanggal__mutmut_2, 
    'x_validate_tanggal__mutmut_3': x_validate_tanggal__mutmut_3, 
    'x_validate_tanggal__mutmut_4': x_validate_tanggal__mutmut_4, 
    'x_validate_tanggal__mutmut_5': x_validate_tanggal__mutmut_5, 
    'x_validate_tanggal__mutmut_6': x_validate_tanggal__mutmut_6, 
    'x_validate_tanggal__mutmut_7': x_validate_tanggal__mutmut_7, 
    'x_validate_tanggal__mutmut_8': x_validate_tanggal__mutmut_8, 
    'x_validate_tanggal__mutmut_9': x_validate_tanggal__mutmut_9, 
    'x_validate_tanggal__mutmut_10': x_validate_tanggal__mutmut_10, 
    'x_validate_tanggal__mutmut_11': x_validate_tanggal__mutmut_11, 
    'x_validate_tanggal__mutmut_12': x_validate_tanggal__mutmut_12, 
    'x_validate_tanggal__mutmut_13': x_validate_tanggal__mutmut_13, 
    'x_validate_tanggal__mutmut_14': x_validate_tanggal__mutmut_14, 
    'x_validate_tanggal__mutmut_15': x_validate_tanggal__mutmut_15, 
    'x_validate_tanggal__mutmut_16': x_validate_tanggal__mutmut_16, 
    'x_validate_tanggal__mutmut_17': x_validate_tanggal__mutmut_17, 
    'x_validate_tanggal__mutmut_18': x_validate_tanggal__mutmut_18, 
    'x_validate_tanggal__mutmut_19': x_validate_tanggal__mutmut_19, 
    'x_validate_tanggal__mutmut_20': x_validate_tanggal__mutmut_20, 
    'x_validate_tanggal__mutmut_21': x_validate_tanggal__mutmut_21, 
    'x_validate_tanggal__mutmut_22': x_validate_tanggal__mutmut_22, 
    'x_validate_tanggal__mutmut_23': x_validate_tanggal__mutmut_23, 
    'x_validate_tanggal__mutmut_24': x_validate_tanggal__mutmut_24, 
    'x_validate_tanggal__mutmut_25': x_validate_tanggal__mutmut_25, 
    'x_validate_tanggal__mutmut_26': x_validate_tanggal__mutmut_26, 
    'x_validate_tanggal__mutmut_27': x_validate_tanggal__mutmut_27, 
    'x_validate_tanggal__mutmut_28': x_validate_tanggal__mutmut_28
}
x_validate_tanggal__mutmut_orig.__name__ = 'x_validate_tanggal'


def hitung_total(nominal, jangka_waktu, status, asuransi, kategori):
    args = [nominal, jangka_waktu, status, asuransi, kategori]# type: ignore
    kwargs = {}# type: ignore
    return _mutmut_trampoline(x_hitung_total__mutmut_orig, x_hitung_total__mutmut_mutants, args, kwargs, None)


def x_hitung_total__mutmut_orig(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_1(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = None  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_2(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal / jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_3(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = None

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_4(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal * jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_5(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = None
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_6(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 1
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_7(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = None
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_8(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 1
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_9(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = None

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_10(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = True

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_11(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi or kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_12(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori != "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_13(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "XXDana DaruratXX":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_14(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "dana darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_15(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "DANA DARURAT":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_16(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = None
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_17(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = False
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_18(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" or jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_19(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status != "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_20(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "XXPremiumXX" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_21(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_22(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "PREMIUM" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_23(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu != 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_24(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 13:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_25(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = None

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_26(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10001

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_27(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi or kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_28(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori == "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_29(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "XXDana DaruratXX":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_30(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "dana darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_31(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "DANA DARURAT":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_32(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = None

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_33(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(None)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_34(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal / 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_35(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 1.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_36(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = None

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_37(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi + diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_38(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal - biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_39(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "XXsetoran_bulanan_intXX": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_40(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "SETORAN_BULANAN_INT": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_41(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "XXsetoran_bulanan_floatXX": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_42(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "SETORAN_BULANAN_FLOAT": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_43(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(None, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_44(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, None),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_45(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_46(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, ),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_47(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 3),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_48(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "XXdiskonXX": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_49(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "DISKON": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_50(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "XXbiaya_asuransiXX": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_51(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "BIAYA_ASURANSI": biaya_asuransi,
        "total": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_52(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "XXtotalXX": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_53(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "TOTAL": total,
        "error_asuransi": error_asuransi,
    }


def x_hitung_total__mutmut_54(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "XXerror_asuransiXX": error_asuransi,
    }


def x_hitung_total__mutmut_55(nominal, jangka_waktu, status, asuransi, kategori):
    """
    Menghitung setoran bulanan, diskon, biaya asuransi, dan total komitmen.
    Prioritas: Jika ada error maka tidak ada diskon/biaya.
    """
    setoran_bulanan_int = nominal // jangka_waktu  # pembulatan ke bawah
    setoran_bulanan_float = nominal / jangka_waktu

    diskon = 0
    biaya_asuransi = 0
    error_asuransi = False

    # Cek error asuransi terlebih dahulu
    if asuransi and kategori == "Dana Darurat":
        error_asuransi = True
    else:
        # Hitung diskon jika status == 'Premium' dan jangka_waktu == 12
        if status == "Premium" and jangka_waktu == 12:
            diskon = 10000

        # Hitung biaya asuransi jika kategori bukan Dana Darurat
        if asuransi and kategori != "Dana Darurat":
            biaya_asuransi = int(nominal * 0.05)

    total = nominal + biaya_asuransi - diskon

    return {
        "setoran_bulanan_int": setoran_bulanan_int,
        "setoran_bulanan_float": round(setoran_bulanan_float, 2),
        "diskon": diskon,
        "biaya_asuransi": biaya_asuransi,
        "total": total,
        "ERROR_ASURANSI": error_asuransi,
    }

x_hitung_total__mutmut_mutants : ClassVar[MutantDict] = { # type: ignore
'x_hitung_total__mutmut_1': x_hitung_total__mutmut_1, 
    'x_hitung_total__mutmut_2': x_hitung_total__mutmut_2, 
    'x_hitung_total__mutmut_3': x_hitung_total__mutmut_3, 
    'x_hitung_total__mutmut_4': x_hitung_total__mutmut_4, 
    'x_hitung_total__mutmut_5': x_hitung_total__mutmut_5, 
    'x_hitung_total__mutmut_6': x_hitung_total__mutmut_6, 
    'x_hitung_total__mutmut_7': x_hitung_total__mutmut_7, 
    'x_hitung_total__mutmut_8': x_hitung_total__mutmut_8, 
    'x_hitung_total__mutmut_9': x_hitung_total__mutmut_9, 
    'x_hitung_total__mutmut_10': x_hitung_total__mutmut_10, 
    'x_hitung_total__mutmut_11': x_hitung_total__mutmut_11, 
    'x_hitung_total__mutmut_12': x_hitung_total__mutmut_12, 
    'x_hitung_total__mutmut_13': x_hitung_total__mutmut_13, 
    'x_hitung_total__mutmut_14': x_hitung_total__mutmut_14, 
    'x_hitung_total__mutmut_15': x_hitung_total__mutmut_15, 
    'x_hitung_total__mutmut_16': x_hitung_total__mutmut_16, 
    'x_hitung_total__mutmut_17': x_hitung_total__mutmut_17, 
    'x_hitung_total__mutmut_18': x_hitung_total__mutmut_18, 
    'x_hitung_total__mutmut_19': x_hitung_total__mutmut_19, 
    'x_hitung_total__mutmut_20': x_hitung_total__mutmut_20, 
    'x_hitung_total__mutmut_21': x_hitung_total__mutmut_21, 
    'x_hitung_total__mutmut_22': x_hitung_total__mutmut_22, 
    'x_hitung_total__mutmut_23': x_hitung_total__mutmut_23, 
    'x_hitung_total__mutmut_24': x_hitung_total__mutmut_24, 
    'x_hitung_total__mutmut_25': x_hitung_total__mutmut_25, 
    'x_hitung_total__mutmut_26': x_hitung_total__mutmut_26, 
    'x_hitung_total__mutmut_27': x_hitung_total__mutmut_27, 
    'x_hitung_total__mutmut_28': x_hitung_total__mutmut_28, 
    'x_hitung_total__mutmut_29': x_hitung_total__mutmut_29, 
    'x_hitung_total__mutmut_30': x_hitung_total__mutmut_30, 
    'x_hitung_total__mutmut_31': x_hitung_total__mutmut_31, 
    'x_hitung_total__mutmut_32': x_hitung_total__mutmut_32, 
    'x_hitung_total__mutmut_33': x_hitung_total__mutmut_33, 
    'x_hitung_total__mutmut_34': x_hitung_total__mutmut_34, 
    'x_hitung_total__mutmut_35': x_hitung_total__mutmut_35, 
    'x_hitung_total__mutmut_36': x_hitung_total__mutmut_36, 
    'x_hitung_total__mutmut_37': x_hitung_total__mutmut_37, 
    'x_hitung_total__mutmut_38': x_hitung_total__mutmut_38, 
    'x_hitung_total__mutmut_39': x_hitung_total__mutmut_39, 
    'x_hitung_total__mutmut_40': x_hitung_total__mutmut_40, 
    'x_hitung_total__mutmut_41': x_hitung_total__mutmut_41, 
    'x_hitung_total__mutmut_42': x_hitung_total__mutmut_42, 
    'x_hitung_total__mutmut_43': x_hitung_total__mutmut_43, 
    'x_hitung_total__mutmut_44': x_hitung_total__mutmut_44, 
    'x_hitung_total__mutmut_45': x_hitung_total__mutmut_45, 
    'x_hitung_total__mutmut_46': x_hitung_total__mutmut_46, 
    'x_hitung_total__mutmut_47': x_hitung_total__mutmut_47, 
    'x_hitung_total__mutmut_48': x_hitung_total__mutmut_48, 
    'x_hitung_total__mutmut_49': x_hitung_total__mutmut_49, 
    'x_hitung_total__mutmut_50': x_hitung_total__mutmut_50, 
    'x_hitung_total__mutmut_51': x_hitung_total__mutmut_51, 
    'x_hitung_total__mutmut_52': x_hitung_total__mutmut_52, 
    'x_hitung_total__mutmut_53': x_hitung_total__mutmut_53, 
    'x_hitung_total__mutmut_54': x_hitung_total__mutmut_54, 
    'x_hitung_total__mutmut_55': x_hitung_total__mutmut_55
}
x_hitung_total__mutmut_orig.__name__ = 'x_hitung_total'


@app.route("/")
def index():
    """Halaman form pembuatan target"""
    return render_template("index.html")


@app.route("/create", methods=["POST"])
def create():
    """Memproses form dan membuat target baru"""
    nama = request.form.get("nama", "").strip()
    kategori = request.form.get("kategori", "").strip()
    nominal_str = request.form.get("nominal", "").strip()
    jangka_waktu = request.form.get("jangka_waktu", "").strip()
    tanggal_str = request.form.get("tanggal_mulai", "").strip()
    status = request.form.get("status", "Reguler")
    asuransi = request.form.get("asuransi", "")

    # Validasi nama
    valid_nama, msg_nama = validate_nama(nama)
    if not valid_nama:
        flash(msg_nama, "error")
        return redirect(url_for("index"))

    # Validasi nominal
    valid_nominal, result_nominal = validate_nominal(nominal_str)
    if not valid_nominal:
        flash(result_nominal, "error")
        return redirect(url_for("index"))
    nominal = result_nominal

    # Validasi jangka waktu
    if jangka_waktu not in ["3", "6", "12"]:
        flash("Jangka waktu tidak valid.", "error")
        return redirect(url_for("index"))
    jangka_waktu = int(jangka_waktu)

    # Validasi tanggal
    valid_tanggal, result_tanggal = validate_tanggal(tanggal_str)
    if not valid_tanggal:
        flash(result_tanggal, "error")
        return redirect(url_for("index"))
    tanggal_mulai = result_tanggal

    # Hitung total dan cek error asuransi
    hasil = hitung_total(nominal, jangka_waktu, status, asuransi, kategori)

    if hasil["error_asuransi"]:
        flash("Asuransi tidak tersedia untuk kategori Dana Darurat.", "error")
        return redirect(url_for("index"))

    # Simpan target ke daftar (simulasi database)
    target_baru = {
        "nama": nama,
        "kategori": kategori,
        "nominal": nominal,
        "jangka_waktu": jangka_waktu,
        "tanggal_mulai": tanggal_mulai.strftime("%d/%m/%Y"),
        "status": status,
        "asuransi": asuransi,
        "setoran": hasil["setoran_bulanan_int"],
        "diskon": hasil["diskon"],
        "biaya_asuransi": hasil["biaya_asuransi"],
        "total": hasil["total"],
    }

    targets.append(target_baru)

    return render_template("result.html", target=target_baru)


@app.route("/list")
def list_targets():
    """Halaman daftar semua target yang telah dibuat"""
    return render_template("list.html", targets=targets)


if __name__ == "__main__":
    app.run(debug=True)
