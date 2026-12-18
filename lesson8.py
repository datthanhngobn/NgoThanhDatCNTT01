import matplotlib.pyplot as plt
import pandas as pd

plt.rcParams["figure.figsize"] = (7, 4)
plt.rcParams["figure.dpi"] = 100

df = pd.read_csv("sinhvien.csv")

print(f"Số sinh viên: {df.value_counts("class")}")
print(f"Số điểm còn thiếu của môn giải tích: {df["giải tích"].isnull().sum()}")
print(f"Số điểm còn thiếu của môn triết: {df["triết"].isnull().sum()}")
print(f"Số điểm còn thiếu của môn dstt: {df["dstt"].isnull().sum()}")

df["average"] = (df["giải tích"] + df["triết"] + df["dstt"]) / 3
df["average"] = df["average"].fillna("thiếu")
# print(df)

df_filled = df.copy()
subjects = ["giải tích", "triết", "dstt"]
df_filled[subjects] = df_filled[subjects].fillna(df_filled[subjects].median())
# print(df_filled)

print(df.groupby("class")["dstt"].agg(["count", "mean"]))

# Bài 4: Tổng hợp và vẽ biểu đồ
diem_dstt_lop = df.groupby("class")["dstt"].mean()

fig, axes = plt.subplots(1, 2, figsize=(11, 4), layout="constrained")

axes[0].bar(diem_dstt_lop.index, diem_dstt_lop.values, color="steelblue")
axes[0].set_title("Điểm DSTT trung bình theo lớp")
axes[0].set_xlabel("Lớp")
axes[0].set_ylabel("Điểm")
axes[0].set_ylim(0, 10)

axes[1].hist(df["dstt"].dropna(), bins=[0, 2, 4, 6, 8, 10], edgecolor="black")
axes[1].set_title("Phân bố điểm DSTT")
axes[1].set_xlabel("Điểm")
axes[1].set_ylabel("Số sinh viên")
axes[1].set_xticks([0, 2, 4, 6, 8, 10])

plt.savefig("bao_cao_diem.png", dpi=150, bbox_inches="tight")
plt.show()

# Bài 5: Biểu đồ đường - so sánh giờ tự học
tuan = [1, 2, 3, 4, 5]
gio_hoc_an = [3, 5, 4, 6, 8]
gio_hoc_binh = [2, 3, 5, 5, 6]

plt.figure(figsize=(8, 4))
plt.plot(tuan, gio_hoc_an, color="tab:blue", marker="o", label="An")
plt.plot(tuan, gio_hoc_binh, color="tab:orange", marker="s", label="Binh")
plt.title("Số giờ tự học của An và Binh")
plt.xlabel("Tuần")
plt.ylabel("Số giờ")
plt.xticks(tuan)
plt.legend()
plt.grid(alpha=0.3)

plt.savefig("gio_tu_hoc.png", dpi=150, bbox_inches="tight")
plt.show()

# Bài 6: Scatter - điểm hai môn theo lớp
df_plot = df.dropna(subset=["giải tích", "dstt"])
colors = {"AI01": "tab:blue", "AI02": "tab:orange", "AI03": "tab:green"}

plt.figure()
for lop, group in df_plot.groupby("class"):
    plt.scatter(
        group["giải tích"],
        group["dstt"],
        color=colors.get(lop),
        s=60,
        label=lop,
    )

plt.title("Điểm Giải tích và DSTT theo lớp")
plt.xlabel("Giải tích")
plt.ylabel("DSTT")
plt.xlim(0, 10)
plt.ylim(0, 10)
plt.legend(title="Lớp")

plt.savefig("diem_hai_mon.png", dpi=150, bbox_inches="tight")
plt.show()
