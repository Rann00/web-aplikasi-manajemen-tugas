from flask import Blueprint, render_template, redirect, flash, url_for
from pbo import Tugas, HasilBelajar
from database import ambil_satu_tugas, ambil_banyak_tugas, baca_data, baca_data2

frontend = Blueprint('frontend', __name__, static_folder = 'static')


@frontend.route('/')
def beranda():
    daftar_tugas = ambil_banyak_tugas()
    return render_template('sections/frontend-beranda.html', daftar_tugas = daftar_tugas)

@frontend.route('/dasbor')
def dasbor():
    tugas_raw = ambil_banyak_tugas()
    tugas = []

    for data in tugas_raw:
        tugas_item = Tugas(
            judul_tugas=data['judul_tugas'],
            file_soal=data['file_soal'],
            mata_kuliah=data['mata_kuliah'],
            dosen=data['dosen'],
            keterangan=data['keterangan'],
            tanggal_pemberian_soal=data['tanggal_pemberian_soal'],
            deadline=data['deadline'],
            status=data['status']
        )
        tugas.append(tugas_item)
    
    total_tugas = len(tugas)
    
    belum_dikerjakan = sum(1 for t in tugas if t.status == "belum dikerjakan")
    sudah_dikerjakan = total_tugas - belum_dikerjakan
    
    return render_template('sections/backend-dasbor.html', tugas=tugas, total_tugas=total_tugas, belum_dikerjakan=belum_dikerjakan, sudah_dikerjakan=sudah_dikerjakan)

@frontend.route('/profil')
def profil():
    profil = baca_data('profil')
    return render_template('sections/frontend-profil.html', profil=profil)

@frontend.route('/mahasiswa')
def mahasiswa():
    mahasiswa = baca_data('mahasiswa')
    return render_template('sections/frontend-mahasiswa.html', mahasiswa=mahasiswa)


@frontend.route('/kontak')
def kontak():
    return render_template('sections/frontend-kontak.html')


@frontend.route('/tugas/<int:id>')
def tampilkan_satu_tugas(id):
    tugas = ambil_satu_tugas(id = id)
    return render_template('sections/frontend-satu-tugas.html', tugas = tugas)


@frontend.route('/daftar-tugas')
def tampilkan_banyak_tugas():
    daftar_tugas = ambil_banyak_tugas()
    return render_template('sections/frontend-banyak-tugas.html', daftar_tugas = daftar_tugas)

@frontend.route('/list_tugas')
def tampilkan_list_tugas():
    daftar_tugas = ambil_banyak_tugas()
    return render_template('sections/frontend-list-tugas.html', daftar_tugas = daftar_tugas)

@frontend.route('/hasil-belajar')
def hasil_belajar():
    daftar_hasil_belajar = baca_data2('hasil-belajar')

    ips_per_semester = {}
    for hasil in daftar_hasil_belajar:
        semester = hasil['semester']
        sks = int(hasil['sks'])
        nilai = float(hasil['nilai'])

        if semester not in ips_per_semester:
            ips_per_semester[semester] = {'total_sks': 0, 'total_nilai': 0}
        
        ips_per_semester[semester]['total_sks'] += sks
        ips_per_semester[semester]['total_nilai'] += nilai * sks
    
    for semester in ips_per_semester:
        total_sks = ips_per_semester[semester]['total_sks']
        if total_sks > 0:
            ips_per_semester[semester]['ips'] = ips_per_semester[semester]['total_nilai'] / total_sks
        else:
            ips_per_semester[semester]['ips'] = 0
    
    total_sks_all = sum(data['total_sks'] for data in ips_per_semester.values())
    total_nilai_all = sum(data['total_nilai'] for data in ips_per_semester.values())
    ipk = total_nilai_all / total_sks_all if total_sks_all > 0 else 0

    return render_template(
        'sections/frontend-hasil-belajar.html', 
        daftar_hasil_belajar=daftar_hasil_belajar, 
        ips_per_semester={
            'semesters': list(ips_per_semester.keys()), 
            'ips': [data['ips'] for data in ips_per_semester.values()]
        }, 
        ipk=ipk
    )
