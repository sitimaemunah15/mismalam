import streamlit as st

st.set_page_config(page_title="Aplikasi Pertamaku", page_icon="+")

st.title("Aplikasi Streamlit Pertamaku!")
st.write("Hallo dunia! Jika kamu bisa melihat halaman ini, berarti kamu sudah **BERHASIL** meng-upload dan mendeploy aplikasi streamlit dari GitHub,")

st.divider()

nama = st.text_input("Siapa namamu?")

if st.button("Klik Saya!"):
    if nama:
        st.success(f"Halo, {nama}! Selamat belajar streamlit. Kamu Hebat!")
        st.balloons()
    else:
        st.warning("Isi namamu dulu di kotak atas ya!")