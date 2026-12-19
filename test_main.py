from main import tambah


def test_tambah_bilangan_positif():
    assert tambah(1, 2) == 3


def test_tambah_bilangan_negatif():
    assert tambah(-1, -2) == -3
