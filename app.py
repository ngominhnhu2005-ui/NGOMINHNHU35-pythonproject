import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")

# Tiêu đề chính
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Dữ liệu & xử lý
data = {
    "Họ tên": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyên cần": [8.0, 8.5, 7.0, 9.0, 7.5, 6.0, 9.0, 7.0, 8.0, 9.5],
    "Giữa kỳ": [7.5, 8.0, 6.5, 9.0, 7.0, 6.0, 8.5, 7.0, 7.5, 9.0],
    "Cuối kỳ": [7.8, 8.3, 6.3, 9.2, 7.1, 5.6, 8.5, 6.8, 7.3, 9.4],
}
df = pd.DataFrame(data)
df["Tổng kết"] = (
    0.20 * df["Chuyên cần"]
    + 0.30 * df["Giữa kỳ"]
    + 0.50 * df["Cuối kỳ"]
).round(2)


def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Yếu"


df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# Bảng điểm 10 sinh viên
st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

# Thống kê tổng quan
st.subheader("Thống kê lớp")
diem_tb = df["Tổng kết"].mean()
sv_max = df.loc[df["Tổng kết"].idxmax()]
sv_min = df.loc[df["Tổng kết"].idxmin()]
so_dat = int((df["Tổng kết"] >= 5.0).sum())

c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
c2.metric("Cao nhất", f"{sv_max['Họ tên']} ({sv_max['Tổng kết']:.2f})")
c3.metric("Thấp nhất", f"{sv_min['Họ tên']} ({sv_min['Tổng kết']:.2f})")
c4.metric("Số SV đạt", f"{so_dat} / {len(df)}")

# Tra cứu từng sinh viên
st.subheader("Tra cứu chi tiết sinh viên")
selected_name = st.selectbox("Chọn sinh viên", df["Họ tên"].tolist())
sv = df[df["Họ tên"] == selected_name].iloc[0]

sc1, sc2, sc3, sc4, sc5 = st.columns(5)
sc1.metric("Chuyên cần", f"{sv['Chuyên cần']:.2f}")
sc2.metric("Giữa kỳ", f"{sv['Giữa kỳ']:.2f}")
sc3.metric("Cuối kỳ", f"{sv['Cuối kỳ']:.2f}")
sc4.metric("Tổng kết", f"{sv['Tổng kết']:.2f}")
sc5.metric("Xếp loại", sv["Xếp loại"])

# Biểu đồ cột điểm tổng kết
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 4.5))
bars = ax.barh(df["Họ tên"], df["Tổng kết"], color="#4A90E2")
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_xlim(0, 10.5)
ax.invert_yaxis()
ax.grid(axis="x", linestyle="--", alpha=0.5)

for bar in bars:
    w = bar.get_width()
    ax.text(w + 0.12, bar.get_y() + bar.get_height() / 2, f"{w:.2f}", va="center", fontsize=9)

st.pyplot(fig)

# Footer chữ nhỏ
st.markdown(
    "<p style='font-size: 12px; color: gray; text-align: center; margin-top: 24px;'>"
    "Người thực hiện: Ngô Minh Như — MSSV: 082308012501"
    "</p>",
    unsafe_allow_html=True,
)
