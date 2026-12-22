import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")

# Tiêu đề chính của Web App
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 1. Tạo DataFrame 10 sinh viên
data = {
    "Họ tên": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyên cần": [8.0, 8.5, 7.0, 9.0, 7.5, 6.0, 9.0, 7.0, 8.0, 9.5],
    "Giữa kỳ": [7.5, 8.0, 6.5, 9.0, 7.0, 6.0, 8.5, 7.0, 7.5, 9.0],
    "Cuối kỳ": [7.8, 8.3, 6.3, 9.2, 7.1, 5.6, 8.5, 6.8, 7.3, 9.4]
}
df = pd.DataFrame(data)

# 2. Tính điểm tổng kết
df["Tổng kết"] = (0.2 * df["Chuyên cần"] + 0.3 * df["Giữa kỳ"] + 0.5 * df["Cuối kỳ"]).round(2)

# 3. Xếp loại sinh viên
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

# Hiển thị bảng điểm đầy đủ
st.subheader("Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True)

# 4. Thống kê tổng quan
st.subheader("Thống kê lớp")
diem_tb = round(df["Tổng kết"].mean(), 2)
max_diem = df["Tổng kết"].max()
min_diem = df["Tổng kết"].min()

ds_cao_nhat = df[df["Tổng kết"] == max_diem]["Họ tên"].tolist()
ds_thap_nhat = df[df["Tổng kết"] == min_diem]["Họ tên"].tolist()
so_dat = int((df["Tổng kết"] >= 5.0).sum())

col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
col2.metric("Điểm cao nhất", f"{max_diem:.2f}", ", ".join(ds_cao_nhat))
col3.metric("Điểm thấp nhất", f"{min_diem:.2f}", ", ".join(ds_thap_nhat))
col4.metric("Số SV đạt (>= 5)", f"{so_dat}/{len(df)}")

# 5. Danh sách xổ xuống (Selectbox) xem chi tiết từng sinh viên
st.subheader("Tra cứu chi tiết sinh viên")
sv_chon = st.selectbox("Chọn sinh viên:", df["Họ tên"])
thong_tin_sv = df[df["Họ tên"] == sv_chon].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.write(f"**Chuyên cần:** {thong_tin_sv['Chuyên cần']}")
c2.write(f"**Giữa kỳ:** {thong_tin_sv['Giữa kỳ']}")
c3.write(f"**Cuối kỳ:** {thong_tin_sv['Cuối kỳ']}")
c4.write(f"**Điểm tổng kết:** {thong_tin_sv['Tổng kết']:.2f}")
c5.write(f"**Xếp loại:** {thong_tin_sv['Xếp loại']}")

# 6. Biểu đồ cột điểm tổng kết của 10 sinh viên
st.subheader("Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(10, 4.5))
bars = ax.bar(df["Họ tên"], df["Tổng kết"], color="#4A90E2")
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
ax.grid(axis="y", linestyle="--", alpha=0.5)

for bar in bars:
    h = bar.get_height()
    ax.text(bar.get_x() + bar.get_width() / 2, h + 0.15, f"{h:.2f}", ha="center", va="bottom", fontsize=9)

st.pyplot(fig)

# 7. Thông tin người tạo ứng dụng ở cuối trang với chữ nhỏ
st.markdown("---")
st.markdown(
    "<p style='font-size: 12px; color: gray; text-align: center;'>Người tạo ứng dụng: Ngô Minh Như — MSSV: [082308012501]import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")

# Tiêu đề chính của Web App
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 1. Tạo DataFrame 10 sinh viên
data = {
    "Họ tên": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyên cần": [8.0, 8.5, 7.0, 9.0, 7.5, 6.0, 9.0, 7.0, 8.0, 9.5],
    "Giữa kỳ": [7.5, 8.0, 6.5, 9.0, 7.0, 6.0, 8.5, 7.0, 7.5, 9.0],
    "Cuối kỳ": [7.8, 8.3, 6.3, 9.2, 7.1, 5.6, 8.5, 6.8, 7.3, 9.4]
}
df = pd.DataFrame(data)

# 2. Tính điểm tổng kết
df["Tổng kết"] = (0.2 * df["Chuyên cần"] + 0.3 * df["Giữa kỳ"] + 0.5 * df["Cuối kỳ"]).round(2)

# 3. Xếp loại sinh viên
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

# Hiển thị bảng điểm đầy đủ
st.subheader("Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True)

# 4. Thống kê tổng quan
st.subheader("Thống kê lớp")
diem_tb = round(df["Tổng kết"].mean(), 2)
max_diem = df["Tổng kết"].max()
min_diem = df["Tổng kết"].min()

ds_cao_nhat = df[df["Tổng kết"] == max_diem]["Họ tên"].tolist()
ds_thap_nhat = df[df["Tổng kết"] == min_diem]["Họ tên"].tolist()
so_dat = int((df["Tổng kết"] >= 5.0).sum())

col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
col2.metric("Điểm cao nhất", f"{max_diem:.2f}", ", ".join(ds_cao_nhat))
col3.metric("Điểm thấp nhất", f"{min_diem:.2f}", ", ".join(ds_thap_nhat))
col4.metric("Số SV đạt (>= 5)", f"{so_dat}/{len(df)}")

# 5. Danh sách xổ xuống (Selectbox) xem chi tiết từng sinh viên
st.subheader("Tra cứu chi tiết sinh viên")
sv_chon = st.selectbox("Chọn sinh viên:", df["Họ tên"])
thong_tin_sv = df[df["Họ tên"] == sv_chon].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.write(f"**Chuyên cần:** {thong_tin_sv['Chuyên cần']}")
c2.write(f"**Giữa kỳ:** {thong_tin_sv['Giữa kỳ']}")
c3.write(f"**Cuối kỳ:** {thong_tin_sv['Cuối kỳ']}")
c4.write(f"**Điểm tổng kết:** {thong_tin_sv['Tổng kết']:.2f}")
c5.write(f"**Xếp loại:** {thong_tin_sv['Xếp loại']}")

# 6. Biểu đồ cột điểm tổng kết của 10 sinh viên
st.subheader("Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(10, 4.5))
bars = ax.bar(df["Họ tên"], df["Tổng kết"], color="#4A90E2")
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
ax.grid(axis="y", linestyle="--", alpha=0.5)

for bar in bars:
    h = bar.get_height()
    ax.text(bar.get_x() + bar.get_width() / 2, h + 0.15, f"{h:.2f}", ha="center", va="bottom", fontsize=9)

st.pyplot(fig)

# 7. Thông tin người tạo ứng dụng ở cuối trang với chữ nhỏ
st.markdown("---")
st.markdown(
    "<p style='font-size: 12px; color: gray; text-align: center;'>Người tạo ứng dụng: Ngô Minh Như — MSSV: [082308012501]</p>",
    unsafe_allow_html=True
)
)
