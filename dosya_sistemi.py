from pathlib import Path


def yol(yol: str | Path):
    return Path(yol).expanduser().resolve()


def ac(file: Path | str, mod, coding="utf-8"):
    return open(file, mod, encoding=coding)


def oku(file):
    return file.read()


def yaz(file):
    return file.write()


def oku_st(file):
    return file.readln()


def yaz_st(file):
    return file.writeln()


def var_mi(yol_bilgisi: str | Path) -> bool:
    return yol(yol_bilgisi).exists()


ekle = [
    ("ds_ac", ac),
    ("ds_aç", ac),
    ("ds_oku", oku),
    ("ds_yaz", yaz),
    ("ds_y", yol),
    ("ds_yol", yol),
    ("ds_var", var_mi),
    ("ds_kontrol", var_mi),
    ("ds_varmi", var_mi),
    ("ds_varmı", var_mi),
    ("ds_oku_st", oku_st),
    ("ds_yaz_st", yaz_st),
    ("ds_oku_satir", oku_st),
    ("ds_yaz_satir", yaz_st),
    ("ds_birlestir", Path.joinpath),
]
