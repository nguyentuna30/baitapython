class Hinhchunhat:
    def __init__(self, dai, rong):
        self.dai = dai
        self.rong = rong

    def dientich(self):
        return self.dai * self.rong


# Ví dụ sử dụng
hcn = Hinhchunhat(5, 3)
print("Diện tích hình chữ nhật:", hcn.dientich())
