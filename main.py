import streamlit as st

# Uygulama Başlığı
st.title("🎯 Gelecek Karar Destek Merkezi")
st.markdown("""
Bu uygulama, matematiksel bir model kullanarak kariyer hedeflerini değerlendirmene yardımcı olur.
Geçmişin yükünü değil, **geleceğin potansiyelini** puanla.
""")

st.divider()

# Yan Menü: Kriter Ağırlıkları (Toplam 100 olmalı)
st.sidebar.header("⚖️ Kriter Ağırlıkları")
st.sidebar.info("Hangi kriter senin için daha önemli? Yüzdeleri ayarla.")
w_maas = st.sidebar.slider("Maaş Etkisi (%)", 0, 100, 40)
w_garanti = st.sidebar.slider("İş Garantisi Etkisi (%)", 0, 100, 40)
w_kariyer = st.sidebar.slider("Kariyer Prestiji Etkisi (%)", 0, 100, 20)

# Ana Ekran: Puanlama
col1, col2 = st.columns(2)

with col1:
    st.header("🏫 Akademi")
    a_maas = st.number_input("Akademi Maaş (1-10)", 1, 10, 5)
    a_garanti = st.number_input("Akademi Garanti (1-10)", 1, 10, 8)
    a_kariyer = st.number_input("Akademi Prestij (1-10)", 1, 10, 9)

with col2:
    st.header("💼 Özel Sektör")
    s_maas = st.number_input("Sektör Maaş (1-10)", 1, 10, 8)
    s_garanti = st.number_input("Sektör Garanti (1-10)", 1, 10, 6)
    s_kariyer = st.number_input("Sektör Prestij (1-10)", 1, 10, 7)

# Hesaplama (Matematiksel Model)
# Yüzdeleri 0-1 arasına çekiyoruz
w1, w2, w3 = w_maas/100, w_garanti/100, w_kariyer/100

skor_akademi = (a_maas * w1) + (a_garanti * w2) + (a_kariyer * w3)
skor_sektor = (s_maas * w1) + (s_garanti * w2) + (s_kariyer * w3)

st.divider()

# Sonuçları Gösterme
st.subheader("📊 Analiz Sonuçları")
st.write(f"**Akademi Puanı:** {round(skor_akademi, 2)}")
st.write(f"**Özel Sektör Puanı:** {round(skor_sektor, 2)}")

if skor_akademi > skor_sektor:
    st.success("✅ Matematiksel modelin senin için **AKADEMİ** yolunu öneriyor.")
elif skor_sektor > skor_akademi:
    st.info("✅ Matematiksel modelin senin için **ÖZEL SEKTÖR** yolunu öneriyor.")
else:
    st.warning("🤔 İki seçenek de eşit puanda. Biraz daha düşünmeye ne dersin?")

st.balloons() # Başarı kutlaması!
