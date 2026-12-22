import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Cấu hình trang
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")

# 1. Tiêu đề ứng dụng
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 2. Tạo DataFrame 10 sinh viên
data = {
    "Họ tên": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyên cần": [8.0, 8.5, 7.0, 9.0, 7.5, 6.0, 9.0, 7.0, 8.0, 9.5],
    "Giữa kỳ": [7.5, 8.0, 6.5, 9.0, 7.0, 6.0, 8.5, 7.0, 7.5, 9.0],
    "Cuối kỳ": [7.8, 8.3, 6.3, 9.2, 7.1, 5.6, 8.5, 6.8, 7.3, 9.4]
}
df = pd.DataFrame(data)

# Tính điểm tổng kết: 20% Chuyên cần + 30% Giữa kỳ + 50% Cuối kỳ
df["Tổng kết"] = (
    0.2 * df["Chuyên cần"] + 0.3 * df["Giữa kỳ"] + 0.5 * df["Cuối kỳ"]
).round(2)

# Xếp loại theo thang điểm quy định
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# 3. Hiển thị bảng điểm 10 sinh viên
st.subheader("Bảng điểm của 10 sinh viên")
st.dataframe(
    df[["Họ tên", "Chuyên cần", "Giữa kỳ", "Cuối kỳ", "Tổng kết", "Xếp loại"]],
    use_container_width=True
)

# 4. Hiển thị thống kê: Điểm TB lớp, Cao nhất, Thấp nhất, Số SV đạt
st.subheader("Thống kê lớp")
diem_tb_lop = round(df["Tổng kết"].mean(), 2)
max_diem = df["Tổng kết"].max()
min_diem = df["Tổng kết"].min()

sv_cao_nhat = df[df["Tổng kết"] == max_diem]["Họ tên"].tolist()
sv_thap_nhat = df[df["Tổng kết"] == min_diem]["Họ tên"].tolist()
so_sv_dat = int((df["Tổng kết"] >= 5.0).sum())

col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm trung bình của lớp", f"{diem_tb_lop:.2f}")
col2.metric("Điểm tổng kết cao nhất", f"{max_diem:.2f}", f"SV: {', '.join(sv_cao_nhat)}")
col3.metric("Điểm tổng kết thấp nhất", f"{min_diem:.2f}", f"SV: {', '.join(sv_thap_nhat)}")
col4.metric("Số sinh viên đạt (≥ 5.0)", f"{so_sv_dat} sinh viên")

# 5. Danh sách xổ xuống (Selectbox) chọn sinh viên và hiển thị chi tiết
st.subheader("Tra cứu điểm chi tiết theo sinh viên")
sv_duoc_chon = st.selectbox("Chọn một sinh viên:", df["Họ tên"])
chi_tiet = df[df["Họ tên"] == sv_duoc_chon].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", chi_tiet["Chuyên cần"])
c2.metric("Giữa kỳ", chi_tiet["Giữa kỳ"])
c3.metric("Cuối kỳ", chi_tiet["Cuối kỳ"])
c4.metric("Điểm tổng kết", f"{chi_tiet['Tổng kết']:.2f}")
c5.metric("Xếp loại", chi_tiet["Xếp loại"])

# 6. Biểu đồ cột điểm tổng kết của 10 sinh viên
st.subheader("Biểu đồ cột điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(10, 4.5))
bars = ax.bar(df["Họ tên"], df["Tổng kết"], color="#4A90E2")
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
ax.grid(axis="y", linestyle="--", alpha=0.5)

for bar in bars:
    h = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        h + 0.15,
        f"{h:.2f}",
        ha="center",
        va="bottom",
        fontsize=9
    )

st.pyplot(fig)

# 7. Họ tên và MSSV ở cuối trang với kích thước chữ nhỏ
st.markdown("---")
st.markdown(
    "<p style='font-size: 12px; color: #666666; text-align: center;'>Thực hiện bởi: Ngô Minh Như — MSSV: 082308012501</p>",
    unsafe_allow_html=True
)
