# latihan-ci-cd

![CI](https://github.com/Irkapolije/latihan-ci-cd/actions/workflows/ci.yml/badge.svg)

Project latihan automasi CI/CD (Pertemuan 12, Standarisasi Coding): pre-commit hook,
pipeline GitHub Actions, branch protection, dan coverage gate minimal 80%.

## Author
- Nama: Muhammad Irsyad Fawwaz Karim
- NIM: E41252735

## Teknologi
- Python 3.11+
- Ruff (linter), Black (formatter)
- pytest + pytest-cov (test dan coverage)
- pre-commit (hook lokal)
- GitHub Actions (CI)

## Cara Menjalankan Lint dan Test Secara Lokal

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pre-commit install

ruff check .
black --check .
pytest --cov=. --cov-fail-under=80
```

## Ringkasan Pipeline CI

Workflow `.github/workflows/ci.yml` berjalan pada setiap push ke `main` dan setiap
Pull Request ke `main`, dengan satu job bernama `quality`:

| Langkah | Perintah | Gagal jika |
|---------|----------|------------|
| Lint | `ruff check .` | Ada pelanggaran aturan lint |
| Format check | `black --check .` | Kode belum sesuai format Black |
| Test + coverage gate | `pytest --cov=. --cov-fail-under=80` | Ada test gagal atau coverage < 80% |
| Upload coverage (opsional) | Codecov | Hanya berjalan jika secret `CODECOV_TOKEN` ada |

## Threshold Coverage
- Minimal **80%** (`--cov-fail-under=80`), pipeline gagal jika di bawahnya.
- Coverage saat ini: **100%**

## Branch Protection
Branch `main` dilindungi: perubahan wajib lewat Pull Request, status check `quality`
wajib hijau, dan branch harus up to date sebelum merge.

## Struktur
```text
main.py                      kode program
test_main.py                 unit test
requirements.txt             dependency (versi dipin)
pyproject.toml               konfigurasi ruff, black, coverage
.pre-commit-config.yaml      hook lokal (ruff + black)
.github/workflows/ci.yml     pipeline CI
```
