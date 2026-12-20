import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Tạo DataFrame
data = {
    "Họ và tên": [
        "Nguyễn Bình An", "Trần Diệu Tâm", "Lê Minh Chí", "Phạm Quốc Dũng",
        "Hoàng Thị Hà", "Vũ Ngọc Lan Anh", "Trần Đức Minh", "Nguyễn Hoàng Nam",
        "Trần Văn Phúc", "Lê Thị Trang Nơ"],
    "Điểm chuyên cần": [8, 9, 7, 10, 8, 6, 9, 7, 8, 10],
    "Điểm giữa kỳ": [7, 8, 6, 9, 7, 6, 8, 7, 8, 9],
    "Điểm cuối kỳ": [8, 9, 7, 9, 8, 7, 9, 8, 7, 10]}
df = pd.DataFrame(data)

# 2. Tính điểm tổng kết
df["Tong_ket"] = (
    df["Điểm chuyên cần"] * 0.2
    + df["Điểm giữa kỳ"] * 0.3
    + df["Điểm cuối kỳ"] * 0.5).round(2)

# 3. Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 4. Thống kê
diem_trung_binh = df["Tong_ket"].mean()
sv_cao = df.loc[df["Tong_ket"].idxmax()]
sv_thap = df.loc[df["Tong_ket"].idxmin()]
so_dat = (df["Tong_ket"] >= 5).sum()

# ===== GIAO DIỆN STREAMLIT =====
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Bảng điểm (đổi tên cột cho đúng đề bài)
st.subheader("Bảng điểm")
bang_diem = df.rename(columns={
    "Họ và tên": "Họ tên",
    "Điểm chuyên cần": "Chuyên cần",
    "Điểm giữa kỳ": "Giữa kỳ",
    "Điểm cuối kỳ": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"})
st.dataframe(bang_diem, use_container_width=True)

# Thống kê
st.subheader("Thống kê")
st.write(f"**Điểm trung bình của lớp:** {diem_trung_binh:.2f}")
st.write(f"**Sinh viên điểm cao nhất:** {sv_cao['Họ và tên']} ({sv_cao['Tong_ket']})")
st.write(f"**Sinh viên điểm thấp nhất:** {sv_thap['Họ và tên']} ({sv_thap['Tong_ket']})")
st.write(f"**Số sinh viên đạt:** {so_dat}/{len(df)}")

# Selectbox chọn sinh viên
st.subheader("Tra cứu sinh viên")
ten = st.selectbox("Chọn sinh viên:", df["Họ và tên"])
sv = df[df["Họ và tên"] == ten].iloc[0]
st.write(f"- Chuyên cần: {sv['Điểm chuyên cần']}")
st.write(f"- Giữa kỳ: {sv['Điểm giữa kỳ']}")
st.write(f"- Cuối kỳ: {sv['Điểm cuối kỳ']}")
st.write(f"- Điểm tổng kết: {sv['Tong_ket']}")
st.write(f"- Xếp loại: {sv['Xep_loai']}")

# Biểu đồ cột
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(12, 6))
ax.bar(df["Họ và tên"], df["Tong_ket"], color="skyblue")
ax.set_title("BIỂU ĐỒ ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Họ và tên")
ax.set_ylabel("Điểm tổng kết")
for i, diem in enumerate(df["Tong_ket"]):
    ax.text(i, diem + 0.1, str(diem), ha="center")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
st.pyplot(fig)

# Chân trang (chữ nhỏ)
st.markdown("---")
st.caption("Người thực hiện: TRẦN SỸ ANH - MSSV: 042208008162")
