class Tugas:
    def __init__(self, judul_tugas, file_soal, mata_kuliah, dosen, keterangan, tanggal_pemberian_soal, deadline, status ):
        self.judul_tugas = judul_tugas
        self.file_soal = file_soal
        self.mata_kuliah = mata_kuliah
        self.dosen = dosen
        self.keterangan = keterangan
        self.tanggal_pemberian_soal = tanggal_pemberian_soal
        self.deadline = deadline
        self.status = status

    def data(self, id):
        self.id = int(id)
        return{
            'id': self.id,
            'judul_tugas': self.judul_tugas,
            'file_soal': self.file_soal,
            'mata_kuliah': self.mata_kuliah,
            'dosen': self.dosen,
            'keterangan': self.keterangan,
            'tanggal_pemberian_soal': self.tanggal_pemberian_soal,
            'deadline': self.deadline,
            'status': self.status,
        }
    
class Mahasiswa:
    def __init__(self, foto, npm, nama_mahasiswa, fakultas, prodi, semester, kelas, tanggal_lahir, jenis_kelamin, alamat_mahasiswa, no_hp, moto, prestasi, organisasi, proyek, pengalaman_kerja):
        self.foto = foto
        self.npm = npm
        self.nama_mahasiswa = nama_mahasiswa
        self.fakultas = fakultas
        self.prodi = prodi
        self.semester = semester
        self.kelas = kelas
        self.tanggal_lahir = tanggal_lahir
        self.jenis_kelamin = jenis_kelamin
        self.alamat_mahasiswa = alamat_mahasiswa
        self.no_hp = no_hp
        self.moto = moto
        self.prestasi = prestasi
        self.organisasi = organisasi
        self.proyek = proyek
        self.pengalaman_kerja = pengalaman_kerja

    def data(self):
        return{
            'foto': self.foto,
            'npm': self.npm,
            'nama_mahasiswa': self.nama_mahasiswa,
            'fakultas': self.fakultas,
            'prodi': self.prodi,
            'semester': self.semester,
            'kelas': self.kelas,
            'tanggal_lahir': self.tanggal_lahir,
            'jenis_kelamin': self.jenis_kelamin,
            'alamat_mahsiswa': self.alamat_mahasiswa,
            'no_hp': self.no_hp,
            'moto': self.moto,
            'prestasi': self.prestasi,
            'organisasi': self.organisasi,
            'proyek': self.proyek,
            'pengalaman_kerja': self.pengalaman_kerja,
        }
    
class Profil:
    def __init__(self, nama_pt, singkatan_pt, kode_pt, deskripsi_pt, alamat_pt):
        self.nama_pt = nama_pt
        self.singkatan_pt = singkatan_pt
        self.kode_pt = kode_pt
        self.deskripsi_pt = deskripsi_pt
        self.alamat_pt = alamat_pt

    def data(self):
        return{
            'nama_pt': self.nama_pt,
            'singkatan_pt': self.singkatan_pt,
            'kode_pt': self.kode_pt,
            'deskripsi_pt': self.deskripsi_pt,
            'alamat_pt': self.alamat_pt,
        }
    
class HasilBelajar:
    def __init__(self, semester, kode_matakuliah, mata_kuliah, sks, dosen_pengampu, nilai):
        self.semester = semester
        self.kode_matakuliah = kode_matakuliah
        self.mata_kuliah = mata_kuliah
        self.sks = sks
        self.dosen_pengampu = dosen_pengampu
        self.nilai = nilai

    def data(self):
        return{
            'semester': self.semester,
            'kode_matakuliah': self.kode_matakuliah,
            'mata_kuliah': self.mata_kuliah,
            'sks': self.sks,
            'dosen_pengampu': self.dosen_pengampu,
            'nilai': self.nilai,
        }