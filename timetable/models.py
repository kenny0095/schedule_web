from django.db import models

class Course(models.Model):
    name = models.CharField(max_length=100)       # 課程名稱
    day = models.CharField(max_length=20)         # 星期幾
    period = models.CharField(max_length=20)      # 第幾節
    room = models.CharField(max_length=50, blank=True)     # 教室（可空白）
    teacher = models.CharField(max_length=50, blank=True)  # 老師（可空白）

    def __str__(self):
        return f"{self.name} ({self.day} {self.period})"