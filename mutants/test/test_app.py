import unittest
from datetime import datetime, timedelta
from app import (
    validate_nama,
    validate_nominal,
    validate_tanggal,
    hitung_total,
    app,
    targets,
)


class TestValidateNama(unittest.TestCase):
    """Test cases untuk fungsi validate_nama"""

    def test_nama_kosong(self):
        """Test dengan nama kosong"""
        valid, msg = validate_nama("")
        self.assertFalse(valid)
        self.assertEqual(msg, "Nama target wajib diisi.")

    def test_nama_none(self):
        """Test dengan nama None"""
        valid, msg = validate_nama(None)
        self.assertFalse(valid)
        self.assertEqual(msg, "Nama target wajib diisi.")

    def test_nama_terlalu_panjang(self):
        """Test dengan nama lebih dari 50 karakter"""
        nama_panjang = "a" * 51
        valid, msg = validate_nama(nama_panjang)
        self.assertFalse(valid)
        self.assertEqual(msg, "Nama target maksimal 50 karakter.")

    def test_nama_dengan_karakter_spesial(self):
        """Test dengan nama mengandung karakter spesial"""
        valid, msg = validate_nama("Target@123")
        self.assertFalse(valid)
        self.assertEqual(msg, "Nama target hanya boleh huruf, angka, dan spasi.")

    def test_nama_dengan_simbol(self):
        """Test dengan nama mengandung simbol"""
        valid, msg = validate_nama("Target #1")
        self.assertFalse(valid)
        self.assertEqual(msg, "Nama target hanya boleh huruf, angka, dan spasi.")

    def test_nama_valid_huruf_only(self):
        """Test dengan nama valid hanya huruf"""
        valid, msg = validate_nama("Laptop Gaming")
        self.assertTrue(valid)
        self.assertEqual(msg, "")

    def test_nama_valid_dengan_angka(self):
        """Test dengan nama valid mengandung angka"""
        valid, msg = validate_nama("iPhone 15 Pro")
        self.assertTrue(valid)
        self.assertEqual(msg, "")

    def test_nama_valid_50_karakter(self):
        """Test dengan nama tepat 50 karakter"""
        nama_50 = "a" * 50
        valid, msg = validate_nama(nama_50)
        self.assertTrue(valid)
        self.assertEqual(msg, "")

    def test_nama_valid_dengan_spasi(self):
        """Test dengan nama valid dengan spasi"""
        valid, msg = validate_nama("Tabungan Liburan Bali")
        self.assertTrue(valid)
        self.assertEqual(msg, "")


class TestValidateNominal(unittest.TestCase):
    """Test cases untuk fungsi validate_nominal"""

    def test_nominal_bukan_angka(self):
        """Test dengan input bukan angka"""
        valid, msg = validate_nominal("abc")
        self.assertFalse(valid)
        self.assertEqual(msg, "Target nominal harus berupa angka.")

    def test_nominal_string_kosong(self):
        """Test dengan string kosong"""
        valid, msg = validate_nominal("")
        self.assertFalse(valid)
        self.assertEqual(msg, "Target nominal harus berupa angka.")

    def test_nominal_desimal(self):
        """Test dengan angka desimal"""
        valid, msg = validate_nominal("1000000.50")
        self.assertFalse(valid)
        self.assertEqual(msg, "Target nominal harus berupa angka.")

    def test_nominal_dibawah_minimum(self):
        """Test dengan nominal di bawah 100.000"""
        valid, msg = validate_nominal("99999")
        self.assertFalse(valid)
        self.assertEqual(msg, "Target nominal minimal Rp 100.000.")

    def test_nominal_minimum_boundary(self):
        """Test dengan nominal tepat 100.000"""
        valid, nominal = validate_nominal("100000")
        self.assertTrue(valid)
        self.assertEqual(nominal, 100000)

    def test_nominal_diatas_maksimum(self):
        """Test dengan nominal di atas 100.000.000"""
        valid, msg = validate_nominal("100000001")
        self.assertFalse(valid)
        self.assertEqual(msg, "Target nominal maksimal Rp 100.000.000.")

    def test_nominal_maksimum_boundary(self):
        """Test dengan nominal tepat 100.000.000"""
        valid, nominal = validate_nominal("100000000")
        self.assertTrue(valid)
        self.assertEqual(nominal, 100000000)

    def test_nominal_valid_tengah(self):
        """Test dengan nominal valid di tengah range"""
        valid, nominal = validate_nominal("5000000")
        self.assertTrue(valid)
        self.assertEqual(nominal, 5000000)

    def test_nominal_negatif(self):
        """Test dengan nominal negatif"""
        valid, msg = validate_nominal("-100000")
        self.assertFalse(valid)
        self.assertEqual(msg, "Target nominal minimal Rp 100.000.")


class TestValidateTanggal(unittest.TestCase):
    """Test cases untuk fungsi validate_tanggal"""

    def test_tanggal_format_salah(self):
        """Test dengan format tanggal salah"""
        valid, msg = validate_tanggal("31/12/2026")
        self.assertFalse(valid)
        self.assertEqual(msg, "Format tanggal tidak valid.")

    def test_tanggal_string_invalid(self):
        """Test dengan string bukan tanggal"""
        valid, msg = validate_tanggal("abc")
        self.assertFalse(valid)
        self.assertEqual(msg, "Format tanggal tidak valid.")

    def test_tanggal_kemarin(self):
        """Test dengan tanggal kemarin"""
        kemarin = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
        valid, msg = validate_tanggal(kemarin)
        self.assertFalse(valid)
        self.assertEqual(msg, "Tanggal mulai tidak boleh kurang dari hari ini.")

    def test_tanggal_hari_ini(self):
        """Test dengan tanggal hari ini"""
        hari_ini = datetime.now().strftime("%Y-%m-%d")
        valid, tanggal = validate_tanggal(hari_ini)
        self.assertTrue(valid)
        self.assertEqual(tanggal, datetime.now().date())

    def test_tanggal_besok(self):
        """Test dengan tanggal besok"""
        besok = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")
        valid, tanggal = validate_tanggal(besok)
        self.assertTrue(valid)

    def test_tanggal_365_hari(self):
        """Test dengan tanggal tepat 365 hari ke depan"""
        tanggal_365 = (datetime.now() + timedelta(days=365)).strftime("%Y-%m-%d")
        valid, tanggal = validate_tanggal(tanggal_365)
        self.assertTrue(valid)

    def test_tanggal_366_hari(self):
        """Test dengan tanggal 366 hari ke depan (lebih dari 1 tahun)"""
        tanggal_366 = (datetime.now() + timedelta(days=366)).strftime("%Y-%m-%d")
        valid, msg = validate_tanggal(tanggal_366)
        self.assertFalse(valid)
        self.assertEqual(msg, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan.")

    def test_tanggal_2_tahun_kedepan(self):
        """Test dengan tanggal 2 tahun ke depan"""
        tanggal_2tahun = (datetime.now() + timedelta(days=730)).strftime("%Y-%m-%d")
        valid, msg = validate_tanggal(tanggal_2tahun)
        self.assertFalse(valid)
        self.assertEqual(msg, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan.")


class TestHitungTotal(unittest.TestCase):
    """Test cases untuk fungsi hitung_total"""

    def test_hitung_tanpa_asuransi_tanpa_diskon(self):
        """Test perhitungan tanpa asuransi dan tanpa diskon (Reguler, 3 bulan)"""
        hasil = hitung_total(1200000, 3, "Reguler", False, "Gadget")
        self.assertEqual(hasil["setoran_bulanan_int"], 400000)
        self.assertEqual(hasil["setoran_bulanan_float"], 400000.0)
        self.assertEqual(hasil["diskon"], 0)
        self.assertEqual(hasil["biaya_asuransi"], 0)
        self.assertEqual(hasil["total"], 1200000)
        self.assertFalse(hasil["error_asuransi"])

    def test_hitung_dengan_asuransi_tanpa_diskon(self):
        """Test perhitungan dengan asuransi tanpa diskon (Reguler, 6 bulan)"""
        hasil = hitung_total(1000000, 6, "Reguler", True, "Gadget")
        self.assertEqual(hasil["setoran_bulanan_int"], 166666)
        self.assertEqual(hasil["diskon"], 0)
        self.assertEqual(hasil["biaya_asuransi"], 50000)  # 5% dari 1000000
        self.assertEqual(hasil["total"], 1050000)
        self.assertFalse(hasil["error_asuransi"])

    def test_hitung_dengan_diskon_premium_12_bulan(self):
        """Test perhitungan dengan diskon (Premium, 12 bulan)"""
        hasil = hitung_total(1200000, 12, "Premium", False, "Liburan")
        self.assertEqual(hasil["setoran_bulanan_int"], 100000)
        self.assertEqual(hasil["diskon"], 10000)
        self.assertEqual(hasil["biaya_asuransi"], 0)
        self.assertEqual(hasil["total"], 1190000)  # 1200000 - 10000
        self.assertFalse(hasil["error_asuransi"])

    def test_hitung_premium_bukan_12_bulan(self):
        """Test Premium tapi bukan 12 bulan (tidak dapat diskon)"""
        hasil = hitung_total(600000, 6, "Premium", False, "Gadget")
        self.assertEqual(hasil["diskon"], 0)
        self.assertEqual(hasil["total"], 600000)
        self.assertFalse(hasil["error_asuransi"])

    def test_hitung_reguler_12_bulan(self):
        """Test Reguler 12 bulan (tidak dapat diskon)"""
        hasil = hitung_total(1200000, 12, "Reguler", False, "Gadget")
        self.assertEqual(hasil["diskon"], 0)
        self.assertEqual(hasil["total"], 1200000)
        self.assertFalse(hasil["error_asuransi"])

    def test_hitung_dengan_asuransi_dan_diskon(self):
        """Test dengan asuransi dan diskon (Premium, 12 bulan)"""
        hasil = hitung_total(2000000, 12, "Premium", True, "Kendaraan")
        self.assertEqual(hasil["setoran_bulanan_int"], 166666)
        self.assertEqual(hasil["diskon"], 10000)
        self.assertEqual(hasil["biaya_asuransi"], 100000)  # 5% dari 2000000
        self.assertEqual(hasil["total"], 2090000)  # 2000000 + 100000 - 10000
        self.assertFalse(hasil["error_asuransi"])

    def test_hitung_error_asuransi_dana_darurat(self):
        """Test error ketika asuransi dipilih untuk Dana Darurat"""
        hasil = hitung_total(1000000, 6, "Reguler", True, "Dana Darurat")
        self.assertTrue(hasil["error_asuransi"])
        self.assertEqual(hasil["biaya_asuransi"], 0)
        self.assertEqual(hasil["diskon"], 0)
        self.assertEqual(hasil["total"], 1000000)

    def test_hitung_dana_darurat_tanpa_asuransi(self):
        """Test Dana Darurat tanpa asuransi (valid)"""
        hasil = hitung_total(500000, 3, "Reguler", False, "Dana Darurat")
        self.assertFalse(hasil["error_asuransi"])
        self.assertEqual(hasil["biaya_asuransi"], 0)
        self.assertEqual(hasil["total"], 500000)

    def test_hitung_pembulatan_kebawah(self):
        """Test pembulatan ke bawah untuk setoran bulanan"""
        hasil = hitung_total(1000000, 3, "Reguler", False, "Gadget")
        self.assertEqual(hasil["setoran_bulanan_int"], 333333)  # pembulatan ke bawah
        self.assertAlmostEqual(hasil["setoran_bulanan_float"], 333333.33, places=2)

    def test_hitung_biaya_asuransi_5_persen(self):
        """Test perhitungan biaya asuransi 5%"""
        hasil = hitung_total(10000000, 12, "Reguler", True, "Liburan")
        self.assertEqual(hasil["biaya_asuransi"], 500000)  # 5% dari 10000000


class TestFlaskRoutes(unittest.TestCase):
    """Test cases untuk Flask routes"""

    def setUp(self):
        """Setup test client dan test mode"""
        self.app = app
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()
        targets.clear()

    def test_index_route(self):
        """Test route index (GET /)"""
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_list_route(self):
        """Test route list (GET /list)"""
        response = self.client.get("/list")
        self.assertEqual(response.status_code, 200)

    def test_create_route_valid_data(self):
        """Test create route dengan data valid"""
        tanggal_besok = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")
        data = {
            "nama": "Laptop Baru",
            "kategori": "Gadget",
            "nominal": "5000000",
            "jangka_waktu": "12",
            "tanggal_mulai": tanggal_besok,
            "status": "Premium",
            "asuransi": "on",
        }
        response = self.client.post("/create", data=data, follow_redirects=False)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(targets), 1)
        self.assertEqual(targets[0]["nama"], "Laptop Baru")

    def test_create_route_nama_kosong(self):
        """Test create route dengan nama kosong"""
        tanggal_besok = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")
        data = {
            "nama": "",
            "kategori": "Gadget",
            "nominal": "5000000",
            "jangka_waktu": "12",
            "tanggal_mulai": tanggal_besok,
            "status": "Reguler",
        }
        response = self.client.post("/create", data=data, follow_redirects=False)
        self.assertEqual(response.status_code, 302)  # Redirect karena error
        self.assertEqual(len(targets), 0)

    def test_create_route_nominal_invalid(self):
        """Test create route dengan nominal invalid"""
        tanggal_besok = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")
        data = {
            "nama": "Laptop",
            "kategori": "Gadget",
            "nominal": "50000",  # Dibawah minimum
            "jangka_waktu": "12",
            "tanggal_mulai": tanggal_besok,
            "status": "Reguler",
        }
        response = self.client.post("/create", data=data, follow_redirects=False)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(len(targets), 0)

    def test_create_route_jangka_waktu_invalid(self):
        """Test create route dengan jangka waktu invalid"""
        tanggal_besok = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")
        data = {
            "nama": "Laptop",
            "kategori": "Gadget",
            "nominal": "5000000",
            "jangka_waktu": "24",
            "tanggal_mulai": tanggal_besok,
            "status": "Reguler",
        }
        response = self.client.post("/create", data=data, follow_redirects=False)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(len(targets), 0)

    def test_create_route_tanggal_lampau(self):
        """Test create route dengan tanggal lampau"""
        tanggal_kemarin = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
        data = {
            "nama": "Laptop",
            "kategori": "Gadget",
            "nominal": "5000000",
            "jangka_waktu": "12",
            "tanggal_mulai": tanggal_kemarin,
            "status": "Reguler",
        }
        response = self.client.post("/create", data=data, follow_redirects=False)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(len(targets), 0)

    def test_create_route_asuransi_dana_darurat(self):
        """Test create route dengan asuransi pada Dana Darurat (error)"""
        tanggal_besok = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")
        data = {
            "nama": "Dana Darurat",
            "kategori": "Dana Darurat",
            "nominal": "5000000",
            "jangka_waktu": "12",
            "tanggal_mulai": tanggal_besok,
            "status": "Reguler",
            "asuransi": "on",
        }
        response = self.client.post("/create", data=data, follow_redirects=False)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(len(targets), 0)


class TestIntegration(unittest.TestCase):
    """Integration tests untuk alur lengkap"""

    def setUp(self):
        """Setup test client"""
        self.app = app
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()
        targets.clear()

    def test_flow_create_multiple_targets(self):
        """Test membuat beberapa target sekaligus"""
        tanggal_besok = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")

        # Target 1
        data1 = {
            "nama": "iPhone 15",
            "kategori": "Gadget",
            "nominal": "15000000",
            "jangka_waktu": "12",
            "tanggal_mulai": tanggal_besok,
            "status": "Premium",
            "asuransi": "on",
        }
        self.client.post("/create", data=data1)

        # Target 2
        data2 = {
            "nama": "Liburan Bali",
            "kategori": "Liburan",
            "nominal": "10000000",
            "jangka_waktu": "6",
            "tanggal_mulai": tanggal_besok,
            "status": "Reguler",
        }
        self.client.post("/create", data=data2)

        self.assertEqual(len(targets), 2)
        self.assertEqual(targets[0]["nama"], "iPhone 15")
        self.assertEqual(targets[1]["nama"], "Liburan Bali")


if __name__ == "__main__":
    unittest.main(verbosity=2)
