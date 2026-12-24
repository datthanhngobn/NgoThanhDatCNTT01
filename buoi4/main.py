import numpy as np

# def normalize_name(text: str) -> str:
#     return " ".join(text.strip().split())

# def average_score(scores: list) -> float:
#     avg = 0
#     for i in scores:
#         avg += i / len(scores)
#     return avg

# def count_passed(scores: list, threshold: float = 5) -> int:
#     passed = 0
#     for i in scores:
#         if i >= threshold:
#             passed += 1
#     return passed

# def rank_students(score_by_name: dict) -> dict:
#     return dict(sorted(score_by_name.items(), key=lambda student: (-student[1], student[0])))


# print(f"{normalize_name("  Nguyễn   An  ")} \n{normalize_name("minh")} \n{normalize_name("   ")}")

# scores = [8, 4, 9, 5]
# print(average_score(scores), count_passed(scores), count_passed(scores, 8))
# scores = [5]
# print(average_score(scores), count_passed(scores), count_passed(scores, 8))
# scores = []
# print(average_score(scores), count_passed(scores), count_passed(scores, 8))


# score_by_name = {"Minh": 9, "Lan": 7, "An": 9, "Vy": 5}
# print(rank_students(score_by_name))
# score_by_name = {}
# print(rank_students(score_by_name))

scores = [[8, 6, 7], [5, 9, 8], [6, 7, 9], [9, 8, 7]]
scores_np = np.array(scores)

print(f"{scores_np.shape}, {scores_np.ndim}, {scores_np.size} \n{scores_np[:,[1]]}")

print(f"trung binh tung hoc vien: \n{scores_np.mean(axis=1)}")
print(f"trung binh tung mon: \n{scores_np.mean(axis=0)}")
print(f"loc tu tren 8 {scores_np[scores_np >= 8]}")

celsius = np.array([25, 27, 26, 30, 28, 24, 29])
print(f"trung binh: {celsius.mean()}")
print(f"min: {celsius.min()}")
print(f"max: {celsius.max()}")
print(f"do F: {celsius * 9/5 + 32}")