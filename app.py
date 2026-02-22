import streamlit as st

# Setup Halaman
st.set_page_config(page_title="Kalkulator Poin PR Australia", page_icon="🦘", layout="centered")

# Custom CSS biar tampilan Metric Card (Skor) lebih modern di HP
st.markdown("""
<style>
div[data-testid="metric-container"] {
    background-color: #f8f9fa;
    border: 1px solid #e9ecef;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 2px 2px 15px rgba(0,0,0,0.05);
}
</style>
""", unsafe_allow_html=True)

st.title("🦘 Kalkulator PR Australia")
st.markdown("Hitung estimasi poin Anda untuk visa **189, 190, dan 491**.")
st.divider()

total = 0

st.subheader("1. Usia")
age = st.number_input("Usia Anda saat ini?", min_value=18, max_value=45, value=30)
if 18 <= age <= 24: total += 25
elif 25 <= age <= 32: total += 30
elif 33 <= age <= 39: total += 25
elif 40 <= age <= 44: total += 15

st.markdown("<br>", unsafe_allow_html=True)

st.subheader("2. Bahasa Inggris")
eng = st.selectbox("Tingkat kemahiran (IELTS/PTE)?", [
    "Competent (IELTS 6 / PTE 50) - 0 poin", 
    "Proficient (IELTS 7 / PTE 65) - 10 poin", 
    "Superior (IELTS 8 / PTE 79) - 20 poin"
])
if eng == "Proficient (IELTS 7 / PTE 65) - 10 poin": total += 10
elif eng == "Superior (IELTS 8 / PTE 79) - 20 poin": total += 20

st.markdown("<br>", unsafe_allow_html=True)

st.subheader("3. Pengalaman (Luar Australia)")
exp_out = st.selectbox("Lama kerja di luar Australia?", [
    "Kurang dari 3 tahun (0 poin)", 
    "3-4 tahun (5 poin)", 
    "5-7 tahun (10 poin)", 
    "8 tahun atau lebih (15 poin)"
])
if exp_out == "3-4 tahun (5 poin)": total += 5
elif exp_out == "5-7 tahun (10 poin)": total += 10
elif exp_out == "8 tahun atau lebih (15 poin)": total += 15

st.markdown("<br>", unsafe_allow_html=True)

st.subheader("4. Pengalaman (Dalam Australia)")
exp_in = st.selectbox("Lama kerja di dalam Australia?", [
    "Kurang dari 1 tahun (0 poin)", 
    "1-2 tahun (5 poin)", 
    "3-4 tahun (10 poin)", 
    "5-7 tahun (15 poin)", 
    "8 tahun atau lebih (20 poin)"
])
if exp_in == "1-2 tahun (5 poin)": total += 5
elif exp_in == "3-4 tahun (10 poin)": total += 10
elif exp_in == "5-7 tahun (15 poin)": total += 15
elif exp_in == "8 tahun atau lebih (20 poin)": total += 20

st.markdown("<br>", unsafe_allow_html=True)

st.subheader("5. Pendidikan")
edu = st.selectbox("Kualifikasi tertinggi Anda?", [
    "Tidak ada kualifikasi relevan (0 poin)", 
    "Diploma / Trade Qualification (10 poin)", 
    "Gelar Sarjana (S1) / Magister (S2) (15 poin)", 
    "Gelar Doktor (S3) / PhD (20 poin)"
])
if edu == "Diploma / Trade Qualification (10 poin)": total += 10
elif edu == "Gelar Sarjana (S1) / Magister (S2) (15 poin)": total += 15
elif edu == "Gelar Doktor (S3) / PhD (20 poin)": total += 20

st.markdown("<br>", unsafe_allow_html=True)

st.subheader("6. Target Visa")
visa = st.selectbox("Jalur visa yang dituju:", [
    "Subclass 189 (Independen - 0 poin)", 
    "Subclass 190 (State Sponsorship - 5 poin)", 
    "Subclass 491 (Regional Sponsorship - 15 poin)"
])
if visa == "Subclass 190 (State Sponsorship - 5 poin)": total += 5
elif visa == "Subclass 491 (Regional Sponsorship - 15 poin)": total += 15

st.markdown("<br>", unsafe_allow_html=True)

st.subheader("7. Status Pasangan (Partner)")
partner = st.selectbox("Status pasangan Anda saat ini?", [
    "Lajang / Pasangan WN Australia (10 poin)",
    "Pasangan punya skill assessment & bahasa Competent (10 poin)",
    "Pasangan hanya punya bahasa Competent (5 poin)",
    "Pasangan tidak memenuhi kriteria (0 poin)"
])
if partner == "Lajang / Pasangan WN Australia (10 poin)": total += 10
elif partner == "Pasangan punya skill assessment & bahasa Competent (10 poin)": total += 10
elif partner == "Pasangan hanya punya bahasa Competent (5 poin)": total += 5

st.markdown("<br>", unsafe_allow_html=True)

st.subheader("8. Faktor Tambahan")
if st.checkbox("Pernah menempuh studi di Australia minimal 2 tahun? (+5 poin)"): total += 5
if st.checkbox("Lulusan S2 Research / S3 bidang STEM di Australia? (+10 poin)"): total += 10
if st.checkbox("Pernah menempuh studi dan tinggal di Regional Australia? (+5 poin)"): total += 5

naati_text = (
    "Apakah Anda memiliki kredensial bahasa komunitas dari NAATI? (+5 poin)"
)
if st.checkbox(naati_text): total += 5
if st.checkbox("Menyelesaikan Professional Year di Australia? (+5 poin)"): total += 5

st.divider()

# --- HASIL AKHIR ---
st.markdown("<h3 style='text-align: center;'>🎯 Estimasi Poin Anda</h3>", unsafe_allow_html=True)

# Metric ditengah khusus layar kecil
m1, m2, m3 = st.columns([1, 2, 1])
with m2:
    st.metric(label="", value=f"{total} Poin")

progress_val = min(total / 130.0, 1.0)
st.progress(progress_val)
st.markdown("<br>", unsafe_allow_html=True)

if total >= 65:
    st.success("✅ **Memenuhi Syarat Minimal!** Anda mencapai batas 65 poin. Persaingan sangat ketat, terus maksimalkan poin Anda.")
else:
    st.error("⚠️ **Belum Memenuhi Syarat.** Poin Anda di bawah batas minimal 65 poin. Kejar skor tes bahasa, ambil tes NAATI, atau cari opsi regional.")

# --- DISCLAIMER ---
st.markdown("---")
st.info("""
**Informasi Penting:**
* Simulasi poin PR ini dirancang khusus untuk jalur visa Subclass 189, 190, dan 491.
* Meskipun ambang batas minimum (*pool mark*) untuk visa General Skilled Migration (GSM) berada di angka 65 poin, mencapai skor ini tidak serta-merta menjamin Anda akan menerima undangan pendaftaran (*invitation to apply*). 
Persaingan di lapangan sangatlah tinggi.
* Standar poin untuk mendapatkan undangan selalu berubah-ubah. Hal ini dipengaruhi oleh periode waktu, volume pelamar di profesi yang sama, serta sisa kuota profesi (*occupation ceiling*) yang tersedia.
* Jadikan kalkulator ini semata-mata sebagai alat bantu estimasi awal. Total poin yang Anda dapatkan di sini tidak bisa dijadikan jaminan atas hasil perhitungan akhir dari Department of Home Affairs (DHA) saat proses pengajuan 
visa resmi.
""")
