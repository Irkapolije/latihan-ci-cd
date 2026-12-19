import pytest

from main import bagi, kali, kurang, tambah


def test_tambah_bilangan_positif():
    assert tambah(1, 2) == 3


def test_tambah_bilangan_negatif():
    assert tambah(-1, -2) == -3


def test_kurang():
    assert kurang(5, 3) == 2


def test_kali():
    assert kali(4, 3) == 12


def test_bagi():
    assert bagi(6, 3) == 2


def test_bagi_dengan_nol_menimbulkan_error():
    with pytest.raises(ValueError):
        bagi(1, 0)
