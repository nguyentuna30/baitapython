import numpy as np

# Dữ liệu đầu vào
student_id = np.array([1023, 5202, 6230, 1671, 1682, 5241, 4532])
student_height = np.array([40., 42., 45., 41., 38., 40., 42.0])

# lexsort: sắp theo cột cuối cùng trước
indices = np.lexsort((student_id, student_height))

print("Chỉ số:")
print(indices)

print("\nDữ liệu sắp xếp:")
for i in indices:
    print(student_id[i], student_height[i])
