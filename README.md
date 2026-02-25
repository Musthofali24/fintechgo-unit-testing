# Testing Guide - White Box Testing

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run Unit Tests

```bash
python -m pytest test/ -v
```

### 3. Run dengan Coverage Report

```bash
python -m pytest test/ --cov=app --cov-report=html -v
```

### 4. Run Mutation Testing

```bash
python -m mutmut run --paths-to-mutate=app.py
python -m mutmut results
```

---

## Unit Testing

### Jalankan semua test:

```bash
python -m pytest test/ -v
```

### Test spesifik class:

```bash
python -m pytest test/test_app.py::TestValidateNama -v
```

### Test spesifik function:

```bash
python -m pytest test/test_app.py::TestValidateNama::test_nama_kosong -v
```

---

## Coverage Report

### Coverage Report (Terminal):

```bash
python -m pytest test/ --cov=app --cov-report=term-missing -v
```

### Coverage Report (HTML):

```bash
python -m pytest test/ --cov=app --cov-report=html -v
```

Buka `htmlcov/index.html` di browser.

### Coverage Summary:

```bash
python -m coverage report
```

---

## Mutation Testing

### Step 1: Jalankan Mutation Testing

```bash
python -m mutmut run --paths-to-mutate=app.py
```

### Step 2: Lihat Hasil

```bash
python -m mutmut results
```

### Step 3: Lihat Detail Mutant

```bash
# Lihat semua mutant
python -m mutmut show

# Lihat mutant tertentu
python -m mutmut show 1
```

### Step 4: Generate HTML Report

```bash
python -m mutmut html
```

Buka `html/index.html` di browser.

---

## Interpretasi Hasil

### Coverage Report:

- **Hijau**: Code sudah ter-test
- **Merah**: Code belum ter-test
- **Target**: Minimal 80-90% coverage

### Mutation Testing:

- **Killed**: Test detect mutasi (bagus!)
- **Survived**: Test tidak detect mutasi (perlu tambah test)
- **Mutation Score**: % mutant yang killed (target: > 80%)

---

## Workflow Testing Lengkap

```bash
# 1. Unit test dengan coverage
python -m pytest test/ -v --cov=app --cov-report=html

# 2. Mutation testing
python -m mutmut run --paths-to-mutate=app.py

# 3. Lihat hasil mutation
python -m mutmut results

# 4. Generate mutation HTML
python -m mutmut html
```

---

## Struktur Report

Setelah menjalankan testing:

```
studi-kasus-white-box/
├── app.py
├── test/
│   └── test_app.py
├── htmlcov/              # Coverage HTML report
│   └── index.html
├── html/                 # Mutation HTML report
│   └── index.html
└── .mutmut-cache         # Mutmut cache
```

---

## Membersihkan Cache

```bash
# Hapus coverage cache
rm -rf .coverage htmlcov/

# Hapus mutation cache
rm -rf .mutmut-cache html/

# Hapus semua cache
rm -rf .coverage htmlcov/ .mutmut-cache html/ __pycache__ .pytest_cache
```
