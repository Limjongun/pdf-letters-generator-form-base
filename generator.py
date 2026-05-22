from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
import datetime
import PySimpleGUI as sg

# --- Form input untuk user ---
layout = [
    [sg.Text('Nama Sekolah / Instansi'), sg.Input(key='sekolah')],
    [sg.Text('Alamat'), sg.Input(key='alamat')],
    [sg.Text('Nomor Surat'), sg.Input(key='nomor')],
    [sg.Text('Perihal'), sg.Input(key='perihal')],
    [sg.Text('Kepada'), sg.Input(key='kepada')],
    [sg.Text('Tanggal Acara (dd-mm-yyyy)'), sg.Input(key='tgl')],
    [sg.Text('Pukul'), sg.Input(key='pukul')],
    [sg.Text('Tempat'), sg.Input(key='tempat')],
    [sg.Text('Acara'), sg.Input(key='acara')],
    [sg.Text('Nama Kepala Sekolah'), sg.Input(key='kepala')],
    [sg.Text('NIP Kepala Sekolah'), sg.Input(key='nip')],
    [sg.Button('Buat Surat')]
]

window = sg.Window('Generator Surat Resmi', layout)

while True:
    event, values = window.read()
    if event == sg.WINDOW_CLOSED:
        break
    if event == 'Buat Surat':
        # --- Set PDF ---
        c = canvas.Canvas("surat_resmi.pdf", pagesize=A4)
        width, height = A4

        margin = 30*mm
        y = height - margin

        # Header
        c.setFont("Times-Bold", 14)
        c.drawCentredString(width/2, y, values['sekolah'].upper())
        y -= 18
        c.setFont("Times-Roman", 12)
        c.drawCentredString(width/2, y, values['alamat'])
        y -= 15
        c.line(margin, y, width-margin, y)
        y -= 30

        # Tanggal dan nomor surat
        c.drawRightString(width-margin, y, f"Pengasih, {values['tgl']}")
        y -= 20
        c.drawString(margin, y, f"Nomor     : {values['nomor']}")
        y -= 15
        c.drawString(margin, y, f"Perihal   : {values['perihal']}")
        y -= 30

        # Kepada
        c.drawString(margin, y, f"Kepada")
        y -= 15
        c.drawString(margin+20, y, f"Yth. {values['kepada']}")
        y -= 15
        c.drawString(margin+20, y, "Di tempat")
        y -= 30

        # Salam pembuka
        c.drawString(margin, y, "Assalamu'alaikum Wr. Wb.")
        y -= 20

        # Isi surat
        text = f"Diberitahukan dengan hormat bahwa kegiatan {values['acara']} akan dilaksanakan pada:"
        c.drawString(margin, y, text)
        y -= 20
        c.drawString(margin+20, y, f"Hari/Tanggal : {values['tgl']}")
        y -= 15
        c.drawString(margin+20, y, f"Pukul        : {values['pukul']}")
        y -= 15
        c.drawString(margin+20, y, f"Tempat      : {values['tempat']}")
        y -= 20

        c.drawString(margin, y, "Mengingat pentingnya acara tersebut, kami mohon kehadirannya.")
        y -= 40

        c.drawString(width - margin - 200, y, "Kepala Sekolah")
        y -= 60
        c.drawString(width - margin - 200, y, values['kepala'])
        y -= 15
        c.drawString(width - margin - 200, y, f"NIP {values['nip']}")

        # Save PDF
        c.save()
        sg.popup("Surat resmi berhasil dibuat: surat_resmi.pdf")

window.close()
