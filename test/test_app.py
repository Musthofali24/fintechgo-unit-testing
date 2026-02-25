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

    def test_TC_VN_01_path1_nama_kosong(self):
        valid, msg = validate_nama("")
        self.assertFalse(valid)
        self.assertEqual(msg, "Nama target wajib diisi.")

    def test_TC_VN_01_path2_nama_terlalu_panjang(self):
        nama_panjang = "a" * 51
        valid, msg = validate_nama(nama_panjang)
        self.assertFalse(valid)
        self.assertEqual(msg, "Nama target maksimal 50 karakter.")

    def test_TC_VN_01_path3_nama_karakter_spesial(self):
        valid, msg = validate_nama("Target@123")
        self.assertFalse(valid)
        self.assertEqual(msg, "Nama target hanya boleh huruf, angka, dan spasi.")

    def test_TC_VN_01_path4_nama_valid_huruf(self):
        valid, msg = validate_nama("Laptop Gaming")
        self.assertTrue(valid)
        self.assertEqual(msg, "")

    def test_TC_VN_01_path4_nama_valid_50_karakter(self):
        nama_50 = "a" * 50
        valid, msg = validate_nama(nama_50)
        self.assertTrue(valid)
        self.assertEqual(msg, "")


class TestValidateNominal(unittest.TestCase):

    def test_TC_VNO_01_path1_bukan_angka(self):
        valid, msg = validate_nominal("abc")
        self.assertFalse(valid)
        self.assertEqual(msg, "Target nominal harus berupa angka.")

    def test_TC_VNO_02_path2_dibawah_minimum(self):
        valid, msg = validate_nominal("99999")
        self.assertFalse(valid)
        self.assertEqual(msg, "Target nominal minimal Rp 100.000.")

    def test_TC_VNO_03_path3_diatas_maksimum(self):
        valid, msg = validate_nominal("100000001")
        self.assertFalse(valid)
        self.assertEqual(msg, "Target nominal maksimal Rp 100.000.000.")

    def test_TC_VNO_04_path4_valid_dalam_range(self):
        valid, nominal = validate_nominal("5000000")
        self.assertTrue(valid)
        self.assertEqual(nominal, 5000000)

    def test_TC_VNO_05_path4_boundary_minimum(self):
        valid, nominal = validate_nominal("100000")
        self.assertTrue(valid)
        self.assertEqual(nominal, 100000)

    def test_TC_VNO_06_path4_boundary_maksimum(self):
        valid, nominal = validate_nominal("100000000")
        self.assertTrue(valid)
        self.assertEqual(nominal, 100000000)


class TestValidateTanggal(unittest.TestCase):

    def test_TC_VT_01_path1_format_invalid(self):
        valid, msg = validate_tanggal("31/12/2026")
        self.assertFalse(valid)
        self.assertEqual(msg, "Format tanggal tidak valid.")

    def test_TC_VT_02_path2_tanggal_lampau(self):
        kemarin = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
        valid, msg = validate_tanggal(kemarin)
        self.assertFalse(valid)
        self.assertEqual(msg, "Tanggal mulai tidak boleh kurang dari hari ini.")

    def test_TC_VT_03_path3_lebih_1_tahun(self):
        tanggal_366 = (datetime.now() + timedelta(days=366)).strftime("%Y-%m-%d")
        valid, msg = validate_tanggal(tanggal_366)
        self.assertFalse(valid)
        self.assertEqual(msg, "Tanggal mulai tidak boleh lebih dari 1 tahun ke depan.")

    def test_TC_VT_04_path4_hari_ini(self):
        hari_ini = datetime.now().strftime("%Y-%m-%d")
        valid, tanggal = validate_tanggal(hari_ini)
        self.assertTrue(valid)
        self.assertEqual(tanggal, datetime.now().date())

    def test_TC_VT_05_path4_besok(self):
        besok = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")
        valid, tanggal = validate_tanggal(besok)
        self.assertTrue(valid)

    def test_TC_VT_06_path4_boundary_365_hari(self):
        tanggal_365 = (datetime.now() + timedelta(days=365)).strftime("%Y-%m-%d")
        valid, tanggal = validate_tanggal(tanggal_365)
        self.assertTrue(valid)


class TestHitungTotal(unittest.TestCase):

    def test_TC_HT_01_path1_error_asuransi(self):
        hasil = hitung_total(1000000, 6, "Reguler", True, "Dana Darurat")
        self.assertTrue(hasil["error_asuransi"])
        self.assertEqual(hasil["biaya_asuransi"], 0)
        self.assertEqual(hasil["diskon"], 0)
        self.assertEqual(hasil["total"], 1000000)

    def test_TC_HT_02_path2_diskon_dan_asuransi(self):
        hasil = hitung_total(2000000, 12, "Premium", True, "Kendaraan")
        self.assertEqual(hasil["setoran_bulanan_int"], 166666)
        self.assertEqual(hasil["diskon"], 10000)
        self.assertEqual(hasil["biaya_asuransi"], 100000)  # 5% dari 2000000
        self.assertEqual(hasil["total"], 2090000)  # 2000000 + 100000 - 10000
        self.assertFalse(hasil["error_asuransi"])

    def test_TC_HT_03_path3_diskon_saja(self):
        hasil = hitung_total(1200000, 12, "Premium", False, "Liburan")
        self.assertEqual(hasil["setoran_bulanan_int"], 100000)
        self.assertEqual(hasil["diskon"], 10000)
        self.assertEqual(hasil["biaya_asuransi"], 0)
        self.assertEqual(hasil["total"], 1190000)  # 1200000 - 10000
        self.assertFalse(hasil["error_asuransi"])

    def test_TC_HT_04_path4_asuransi_saja(self):
        hasil = hitung_total(1000000, 6, "Reguler", True, "Gadget")
        self.assertEqual(hasil["setoran_bulanan_int"], 166666)
        self.assertEqual(hasil["diskon"], 0)
        self.assertEqual(hasil["biaya_asuransi"], 50000)  # 5% dari 1000000
        self.assertEqual(hasil["total"], 1050000)
        self.assertFalse(hasil["error_asuransi"])

    def test_TC_HT_05_path5_tanpa_diskon_asuransi(self):
        hasil = hitung_total(1200000, 3, "Reguler", False, "Gadget")
        self.assertEqual(hasil["setoran_bulanan_int"], 400000)
        self.assertEqual(hasil["setoran_bulanan_float"], 400000.0)
        self.assertEqual(hasil["diskon"], 0)
        self.assertEqual(hasil["biaya_asuransi"], 0)
        self.assertEqual(hasil["total"], 1200000)
        self.assertFalse(hasil["error_asuransi"])


class TestFlaskRoutes(unittest.TestCase):

    def setUp(self):
        self.app = app
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()
        targets.clear()

    def test_index_route(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_list_route(self):
        response = self.client.get("/list")
        self.assertEqual(response.status_code, 200)

    def test_create_route_valid_data(self):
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
        self.assertEqual(response.status_code, 302)
        self.assertEqual(len(targets), 0)

    def test_create_route_nominal_invalid(self):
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

    def setUp(self):
        self.app = app
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()
        targets.clear()

    def test_flow_create_multiple_targets(self):
        tanggal_besok = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")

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
