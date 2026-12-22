import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")

# Tiêu đề chính
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Dữ liệu & xử lý
data = {
   import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")

# Tiêu đề chính
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Dữ liệu & xử lý
data = {
    "Ho_ten": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyen_can": [9.0, 8.5, 7.0, 9.5, 8.0, 7.5, 8.5, 6.5, 9.0, 9.5],
    "Giua_ky":    [8.0, 7.5, 6.0, 8.5, 7.0, 6.5, 8.0, 5.5, 8.5, 9.0],
    "Cuoi_ky":    [8.5, 8.0, 5.5, 9.0, 7.5, 7.0, 8.5, 5.0, 8.0, 9.5],
}
df = pd.DataFrame(data)
df["Tong_ket"] = (
    0.20 * df["Chuyen_can"]
    + 0.30 * df["Giua_ky"]
    + 0.50 * df["Cuoi_ky"]
).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# Bảng điểm 10 sinh viên
st.subheader("Bảng điểm sinh viên")
df_display = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại",
})
st.dataframe(df_display, use_container_width=True, hide_index=True)

# Thống kê tổng quan
st.subheader("Thống kê lớp")
diem_tb = df["Tong_ket"].mean()
sv_max = df.loc[df["Tong_ket"].idxmax()]
sv_min = df.loc[df["Tong_ket"].idxmin()]
so_dat = int((df["Tong_ket"] >= 5.0).sum())

c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
c2.metric("Cao nhất", f"{sv_max['Ho_ten']} ({sv_max['Tong_ket']})")
c3.metric("Thấp nhất", f"{sv_min['Ho_ten']} ({sv_min['Tong_ket']})")
c4.metric("Số SV đạt", f"{so_dat} / {len(df)}")

# Tra cứu từng sinh viên
st.subheader("Tra cứu chi tiết sinh viên")
selected_name = st.selectbox("Chọn sinh viên", df["Ho_ten"].tolist())
sv = df[df["Ho_ten"] == selected_name].iloc[0]

sc1, sc2, sc3, sc4, sc5 = st.columns(5)
sc1.metric("Chuyên cần", sv["Chuyen_can"])
sc2.metric("Giữa kỳ", sv["Giua_ky"])
sc3.metric("Cuối kỳ", sv["Cuoi_ky"])
sc4.metric("Tổng kết", sv["Tong_ket"])
sc5.metric("Xếp loại", sv["Xep_loai"])

# Biểu đồ cột điểm tổng kết
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(, 4.5))
ax.barh(df["Ho_ten"], df["Tong_ket"])
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_xlim(0, 10)
ax.invert_yaxis()
ax.grid(axis="x", linestyle="--", alpha=0.5)
st.pyplot(fig)

# Footer chữ nhỏ (nhớ sửa họ tên và MSSV thật của bạn)
st.markdown(
    "<p style='font-size: 12px; color: gray; text-align: center; margin-top: 24px;'>"
    "Người thực hiện: Họ và tên — MSSV: 082308012501"
    "</p>",
    unsafe_allow_html=True,
)

