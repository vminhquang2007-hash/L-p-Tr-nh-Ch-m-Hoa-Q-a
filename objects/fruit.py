import pygame
import random


class Fruit:
    def __init__(self, fruit_image):
        self.image = fruit_image
        self.rect = self.image.get_rect()

        # Vị trí xuất phát ngẫu nhiên ở cạnh dưới màn hình
        self.rect.x = random.randint(100, 700)
        self.rect.y = 600

        # Tốc độ bay parabol
        self.vx = random.uniform(-3, 3)
        self.vy = random.uniform(-14, -18)

        # Trạng thái chém và khoảng cách dạt ra giữa 2 mảnh
        self.chopped = False
        self.cut_offset = 0

        # Khởi tạo 2 biến chứa ảnh cắt (sẽ tạo khi bị chém)
        self.cut_left = None
        self.cut_right = None

    def update(self):
        self.vy += 0.3  # Trọng lực kéo xuống
        self.rect.x += self.vx
        self.rect.y += self.vy

        # Nếu đã bị chém, tăng khoảng cách dạt sang 2 bên của 2 mảnh
        if self.chopped:
            self.cut_offset += 3

    def draw(self, surface):
        if not self.chopped:
            # Chưa chém: Vẽ quả nguyên vẹn
            surface.blit(self.image, self.rect)
        else:
            # Đã chém: Vẽ 2 mảnh tự động dạt sang 2 bên từ vị trí tâm hiện tại
            if self.cut_left and self.cut_right:
                # Mảnh trái bay lệch sang trái
                surface.blit(self.cut_left, (self.rect.x - self.cut_offset, self.rect.y))
                # Mảnh phải bay lệch sang phải
                surface.blit(self.cut_right, (self.rect.x + self.rect.width // 2 + self.cut_offset, self.rect.y))

    def slice_fruit(self):
        """Hàm tự động cắt ảnh nguyên thành 2 nửa Trái/Phải bằng code"""
        self.chopped = True
        self.vy = -4  # Cho 2 mảnh nảy nhẹ lên khi trúng kiếm nhìn cho sống động

        w = self.rect.width
        h = self.rect.height

        # Cắt lấy nửa bên trái của ảnh (Từ tọa độ x=0 đến x=w/2)
        self.cut_left = self.image.subsurface(pygame.Rect(0, 0, w // 2, h))

        # Cắt lấy nửa bên phải của ảnh (Từ tọa độ x=w/2 đến hết chiều rộng w)
        self.cut_right = self.image.subsurface(pygame.Rect(w // 2, 0, w // 2, h))