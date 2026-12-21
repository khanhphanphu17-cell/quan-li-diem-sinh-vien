import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

data = {
    "Ho_ten": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyen_can": [8.0, 9.0, 7.0, 9.5, 8.0, 6.5, 9.0, 7.5, 8.0, 10.0],
    "Giua_ky": [7.5, 8.0, 6.0, 9.0, 7.0, 5.5, 8.5, 6.5, 7.0, 9.0],
    "Cuoi_ky": [7.5, 8.5, 6.5, 9.0, 7.0, 6.0, 8.5, 7.0, 7.5, 9.5],
}
df = pd.DataFrame(data)
df["Tong_ket"] = (0.2 * df["Chuyen_can"] + 0.3 * df["Giua_ky"] + 0.5 * df["Cuoi_ky"]).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

st.subheader("Bảng điểm lớp")
st.dataframe(df, use_container_width=True)

diem_tb = df["Tong_ket"].mean()
sv_cao = df.loc[df["Tong_ket"].idxmax()]
sv_thap = df.loc[df["Tong_ket"].idxmin()]
so_dat = int((df["Tong_ket"] >= 5.0).sum())

c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
c2.metric("Cao nhất", f"{sv_cao['Ho_ten']} ({sv_cao['Tong_ket']:.2f})")
c3.metric("Thấp nhất", f"{sv_thap['Ho_ten']} ({sv_thap['Tong_ket']:.2f})")
c4.metric("Số SV đạt (>= 5)", f"{so_dat}")

st.subheader("Tra cứu sinh viên")
ten_chon = st.selectbox("Chọn sinh viên", df["Ho_ten"].tolist())
sv = df[df["Ho_ten"] == ten_chon].iloc[0]
st.write(
    f"Chuyên cần: **{sv['Chuyen_can']}** | Giữa kỳ: **{sv['Giua_ky']}** | "
    f"Cuối kỳ: **{sv['Cuoi_ky']}** | Tổng kết: **{sv['Tong_ket']:.2f}** | "
    f"Xếp loại: **{sv['Xep_loai']}**"
)

st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 4))
ax.barh(df["Ho_ten"], df["Tong_ket"])
ax.set_xlim(0, 10)
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Tên sinh viên")
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên")
st.pyplot(fig)

st.markdown(
    "<p style='font-size:12px; color:gray;'>phan phú khánh - STT: 24 - MSSV: MSSV_CUA_khánh</p>",
    unsafe_allow_html=True,
)
