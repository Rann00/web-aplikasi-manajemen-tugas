import json
import os
from datetime import datetime

lokasi_data   = 'data'
extension     = '.json'

berkas_tugas = 'daftar-tugas'
berkas_HasilBelajar = 'hasil-belajar'


def baca_data(nama_berkas):
    lokasi_berkas = os.path.join(lokasi_data, nama_berkas + extension)
    if not os.path.isfile(lokasi_berkas):
        return []
    try:
        with open(lokasi_berkas, 'r') as f:
            daftar_tugas = json.load(f)
            for tugas in daftar_tugas:
                if 'deadline' in tugas:
                    tugas['deadline'] = datetime.strptime(tugas['deadline'],'%Y-%m-%d').date()
    except (json.JSONDecodeError, ValueError) as misal:
        print(f"Error: {misal}")
        daftar_tugas=[]
    return daftar_tugas

    
def simpan_data(nama_berkas, data):
    lokasi_berkas = os.path.join(lokasi_data, nama_berkas + extension)
    with open(lokasi_berkas, 'w') as f:
        json.dump(data, f, default=str, indent=4)

def ambil_banyak_tugas(**kwargs):
    data_tugas = baca_data(berkas_tugas)
    if len(kwargs) <= 0:
        return data_tugas
        
    daftar_tugas = []
    for key, value in kwargs.items():
        for item in data_tugas:
            if item[key].lower() == value.lower():
                daftar_tugas.append(item)
    return daftar_tugas

def ambil_satu_tugas(id = None):
    data_tugas = baca_data(berkas_tugas)
    tugas = {}
    for item in data_tugas:
        if item['id'] == id:
            tugas = item
            break
    return tugas

def simpan_tugas(tugas):
    data_tugas = ambil_banyak_tugas()
    
    id = len(data_tugas) + 1
    file_soal = tugas.file_soal.replace("\\", "/")

    tugas_baru = {
        'id': id,
        'judul_tugas': tugas.judul_tugas,
        'file_soal': file_soal,
        'mata_kuliah': tugas.mata_kuliah,
        'dosen': tugas.dosen,
        'keterangan': tugas.keterangan,
        'tanggal_pemberian_soal': tugas.tanggal_pemberian_soal.strftime('%Y-%m-%d'),
        'deadline': tugas.deadline.strftime('%Y-%m-%d'), 
        'status': 'belum dikerjakan' 
    }

    data_tugas.append(tugas_baru)
    simpan_data(berkas_tugas, data_tugas)

#HasilBelajar
def baca_data2(nama_berkas):
    lokasi_berkas = os.path.join(lokasi_data, nama_berkas + extension)
    if not os.path.isfile(lokasi_berkas):
        return []
    try:
        with open(lokasi_berkas, 'r') as f:
            data = json.load(f)
    except (json.JSONDecodeError, ValueError) as misal:
        print(f"Error: {misal}")
        data = []
    return data

def simpan_data2(nama_berkas, data):
    lokasi_berkas = os.path.join(lokasi_data, nama_berkas + extension)
    with open(lokasi_berkas, 'w') as f:
        json.dump(data, f, default=str, indent=4)

