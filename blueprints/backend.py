import os
from flask import Blueprint, render_template, redirect, url_for, flash, request
from werkzeug.utils import secure_filename
from database import baca_data, simpan_data, simpan_tugas, baca_data2, simpan_data2
from pbo import Tugas, Profil, Mahasiswa, HasilBelajar
import json
from datetime import datetime

backend = Blueprint('backend', __name__, url_prefix='/backend', static_folder='static')

LOKASI_FOTO = 'static/tugas/'
if not os.path.exists(LOKASI_FOTO):
    os.makedirs(LOKASI_FOTO)

LOKASI_FOTO_MAHASISWA = 'static/mhs/'
if not os.path.exists(LOKASI_FOTO_MAHASISWA):
    os.makedirs(LOKASI_FOTO_MAHASISWA)


@backend.route('/buat-tugas', methods=['GET', 'POST'])
def buat_tugas():
    if request.method == 'POST':
        judul_tugas = request.form['judul_tugas']
        mata_kuliah = request.form['mata_kuliah']
        dosen = request.form['dosen']
        keterangan = request.form['keterangan']
        tanggal_pemberian_soal = datetime.strptime(request.form['tanggal_pemberian_soal'], '%Y-%m-%d')
        deadline = datetime.strptime(request.form['deadline'], '%Y-%m-%d')
        file_soal = request.files['file_soal']
        if file_soal:
            filename = secure_filename(file_soal.filename)
            file_soal.save(os.path.join(LOKASI_FOTO, filename))
            file_soal_path = os.path.join('tugas', filename)
        else:
            file_soal_path = None
        status = "belum dikerjakan"

        tugas = Tugas(judul_tugas, file_soal_path, mata_kuliah, dosen, keterangan, tanggal_pemberian_soal, deadline, status)
        simpan_tugas(tugas)
        return redirect(url_for('frontend.tampilkan_banyak_tugas'))
    
    return render_template('sections/backend-tugas.html')

@backend.route('/ubah-status-tugas/<int:id>', methods=['POST'])
def ubah_status_tugas(id):
    LOKASI_BERKAS_TUGAS = 'data/daftar-tugas.json'
    with open(LOKASI_BERKAS_TUGAS, 'r') as f:
        data_tugas = json.load(f)
        for tugas in data_tugas:
            if tugas['id'] == id:
                if tugas['status'] == 'belum dikerjakan':
                    tugas['status'] = 'sudah dikerjakan' 
                    with open(LOKASI_BERKAS_TUGAS, 'w') as f:
                        json.dump(data_tugas, f, indent=4)

                    flash('Status tugas berhasil diubah menjadi sudah dikerjakan', 'success')
                else:
                    flash('Tugas sudah dalam status sudah dikerjakan', 'warning')

                return redirect(url_for('frontend.tampilkan_satu_tugas', id=id))
            
    flash('Tugas tidak ditemukan', 'danger')
    return redirect(url_for('frontend.dasbor'))


@backend.route('/buat-mahasiswa', methods=['GET', 'POST'])
def buat_mahasiswa():
    if request.method == 'POST':
        npm = request.form['npm']
        nama_mahasiswa = request.form['nama_mahasiswa']
        fakultas = request.form['fakultas']
        prodi = request.form['prodi']
        semester = request.form['semester']
        kelas = request.form['kelas']
        tanggal_lahir = request.form['tanggal_lahir']
        jenis_kelamin = request.form['jenis_kelamin']
        alamat_mahasiswa = request.form['alamat_mahasiswa']
        no_hp = request.form['no_hp']
        moto = request.form['moto']
        prestasi = request.form['prestasi']
        organisasi = request.form['organisasi']
        proyek = request.form['proyek']
        pengalaman_kerja = request.form['pengalaman_kerja']

        if 'foto' in request.files:
            foto = request.files['foto']
            if foto.filename != '':
                filename = secure_filename(foto.filename)
                foto.save(os.path.join(LOKASI_FOTO_MAHASISWA, filename))
                foto_path = os.path.join('mhs', filename)
            else:
                foto_path = 'mhs/rama.jpg'
        else:
            foto_path = 'mhs/rama.jpg'

        mahasiswa = Mahasiswa(foto_path, npm, nama_mahasiswa, fakultas, prodi, semester, kelas, tanggal_lahir, jenis_kelamin, alamat_mahasiswa, no_hp, moto, prestasi, organisasi, proyek, pengalaman_kerja)
        simpan_data('mahasiswa', mahasiswa.data())
        return redirect(url_for('frontend.mahasiswa'))
    
    mahasiswa = baca_data('mahasiswa')
    return render_template('sections/backend-mahasiswa.html', mahasiswa=mahasiswa)

@backend.route('/buat-profil', methods=['GET', 'POST'])
def buat_profil():
    if request.method == 'POST':
        nama_pt = request.form['nama_pt']
        singkatan_pt = request.form['singkatan_pt']
        kode_pt = request.form['kode_pt']
        deskripsi_pt = request.form['deskripsi_pt']
        alamat_pt = request.form['alamat_pt']
        
        profil = Profil(nama_pt, singkatan_pt, kode_pt, deskripsi_pt, alamat_pt)
        simpan_data('profil', profil.data())

        return redirect(url_for('frontend.profil'))
    
    profil = baca_data('profil')
    return render_template('sections/backend-profil.html', profil=profil)

@backend.route('/buat-hasil-belajar', methods=['GET', 'POST'])
def buat_hasil_belajar():
    if request.method == 'POST':
        semester = request.form['semester']
        kode_matakuliah = request.form['kode_matakuliah']
        mata_kuliah = request.form['mata_kuliah']
        sks = int(request.form['sks'])
        dosen_pengampu = request.form['dosen_pengampu']
        nilai = float(request.form['nilai']) 

        hasil_belajar = baca_data2('hasil-belajar')
        hasil_belajar.append({
            'semester': semester,
            'kode_matakuliah': kode_matakuliah,
            'mata_kuliah': mata_kuliah,
            'sks': sks,
            'dosen_pengampu': dosen_pengampu,
            'nilai': nilai
        })
        simpan_data2('hasil-belajar', hasil_belajar)

        flash('Hasil belajar berhasil disimpan', 'success')
        return redirect(url_for('frontend.hasil_belajar'))

    hasil_belajar = baca_data2('hasil-belajar')
    return render_template('sections/backend-hasil-belajar.html', hasil_belajar=hasil_belajar)


@backend.route('/ubah-hasil-belajar/<int:index>', methods=['GET', 'POST'])
def ubah_hasil_belajar(index):
    hasil_belajar = baca_data2('hasil-belajar')

    if index < 0 or index >= len(hasil_belajar):
        flash('Hasil belajar tidak ditemukan', 'danger')
        return redirect(url_for('backend.buat_hasil_belajar'))

    if request.method == 'POST':
        try:
            semester = request.form['semester']
            kode_matakuliah = request.form['kode_matakuliah']
            mata_kuliah = request.form['mata_kuliah']
            sks = int(request.form['sks'])
            dosen_pengampu = request.form['dosen_pengampu']
            nilai = float(request.form['nilai'])

            hasil_belajar[index] = {
                'semester': semester,
                'kode_matakuliah': kode_matakuliah,
                'mata_kuliah': mata_kuliah,
                'sks': sks,
                'dosen_pengampu': dosen_pengampu,
                'nilai': nilai
            }
            simpan_data2('hasil-belajar', hasil_belajar)

            flash('Hasil belajar berhasil diubah', 'success')
            return redirect(url_for('backend.buat_hasil_belajar'))
        except ValueError:
            flash('Data input tidak valid', 'danger')
            return redirect(url_for('backend.ubah_hasil_belajar', index=index))

    hasil = hasil_belajar[index]
    return render_template('sections/backend-ubah-hasil-belajar.html', hasil=hasil, index=index)

@backend.route('/hapus-hasil-belajar/<int:index>', methods=['GET', 'POST'])
def hapus_hasil_belajar(index):
    hasil_belajar = baca_data2('hasil-belajar')
    hasil_belajar.pop(index)
    simpan_data2('hasil-belajar', hasil_belajar)

    flash('Hasil belajar berhasil dihapus', 'success')
    return redirect(url_for('backend.buat_hasil_belajar'))