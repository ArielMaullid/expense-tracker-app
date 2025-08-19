import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression

# Contoh Data Pengeluaran
data = {
    'Tanggal': ['2025-08-01', '2025-08-05', '2025-08-07', '2025-08-10', '2025-08-12', 
                '2025-08-15', '2025-08-17', '2025-08-18', '2025-08-19', '2025-08-20'],
    'Kategori': ['Makanan', 'Transportasi', 'Hiburan', 'Kesehatan', 'Makanan',
                 'Transportasi', 'Hiburan', 'Kesehatan', 'Makanan', 'Transportasi'],
    'Jumlah': [50, 30, 70, 20, 40, 60, 80, 10, 55, 25]
}

df = pd.DataFrame(data)
df['Tanggal'] = pd.to_datetime(df['Tanggal'])

# Fungsi untuk Visualisasi Grafik Pengeluaran
def plot_expenses(df):
    df['Week'] = df['Tanggal'].dt.isocalendar().week
    df['Month'] = df['Tanggal'].dt.month
    df['Year'] = df['Tanggal'].dt.year

    weekly_expenses = df.groupby('Week')['Jumlah'].sum()
    monthly_expenses = df.groupby('Month')['Jumlah'].sum()
    yearly_expenses = df.groupby('Year')['Jumlah'].sum()

    fig, ax = plt.subplots(3, 1, figsize=(10, 15))
    
    sns.barplot(x=weekly_expenses.index, y=weekly_expenses.values, ax=ax[0])
    ax[0].set_title('Pengeluaran Mingguan')
    ax[0].set_xlabel('Minggu')
    ax[0].set_ylabel('Jumlah Pengeluaran')

    sns.barplot(x=monthly_expenses.index, y=monthly_expenses.values, ax=ax[1])
    ax[1].set_title('Pengeluaran Bulanan')
    ax[1].set_xlabel('Bulan')
    ax[1].set_ylabel('Jumlah Pengeluaran')

    sns.barplot(x=yearly_expenses.index, y=yearly_expenses.values, ax=ax[2])
    ax[2].set_title('Pengeluaran Tahunan')
    ax[2].set_xlabel('Tahun')
    ax[2].set_ylabel('Jumlah Pengeluaran')

    plt.tight_layout()
    plt.show()

# Streamlit interface
st.title("Aplikasi Tracker Biaya")

# Input Pengeluaran
st.header("Tambah Pengeluaran")
date_input = st.date_input("Tanggal Pengeluaran")
category_input = st.selectbox("Kategori Pengeluaran", ['Makanan', 'Transportasi', 'Hiburan', 'Kesehatan'])
amount_input = st.number_input("Jumlah Pengeluaran", min_value=0)

# Menambahkan Pengeluaran
if st.button("Tambah Pengeluaran"):
    df = df.append({'Tanggal': date_input, 'Kategori': category_input, 'Jumlah': amount_input}, ignore_index=True)
    st.success("Pengeluaran berhasil ditambahkan!")

# Tampilkan Grafik Pengeluaran
st.header("Visualisasi Pengeluaran")
plot_expenses(df)

# Fungsi Tips Budgeting
def display_budgeting_tips():
    tips = [
        "Tentukan anggaran bulanan yang realistis berdasarkan pendapatan.",
        "Kelompokkan pengeluaran Anda berdasarkan kategori untuk mengetahui prioritas.",
        "Cek kembali pengeluaran Anda setiap minggu untuk menilai apakah masih sesuai anggaran.",
        "Sisihkan sedikit uang untuk tabungan atau investasi."
    ]
    
    st.write("### Tips Budgeting")
    for tip in tips:
        st.write(f"- {tip}")

# Tampilkan Tips Budgeting
display_budgeting_tips()

# Template Budget
def show_budget_template():
    template = {
        'Kategori': ['Makanan', 'Transportasi', 'Hiburan', 'Kesehatan', 'Lainnya'],
        'Anggaran': [200, 100, 50, 30, 20]
    }
    df_template = pd.DataFrame(template)
    st.write("### Template Budget")
    st.dataframe(df_template)

# Tampilkan Template Budget
show_budget_template()