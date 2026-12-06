import math, os
from PySide6.QtWidgets import QMessageBox, QFileDialog

def get_rotated_rect_vertices(x0: float, y0:float, length: float, width: float, angle_deg: float):
    """
    计算绕左下角顺时针旋转后的矩形四个顶点坐标。

    Args:
        origin: 矩形左下角顶点坐标 (x, y)，单位：米
        length: 矩形横向长度（未旋转时），单位：米
        width: 矩形纵向宽度（未旋转时），单位：米
        angle_deg: 顺时针旋转角度，单位：度

    Returns:
        包含4个顶点坐标的列表 [(x1,y1), (x2,y2), (x3,y3), (x4,y4)]，
        顺序为：左下 → 右下 → 右上 → 左上（旋转后）
        :param angle_deg:
        :param width:
        :param length:
        :param x0:
        :param y0:
    """

    # 1. 构建未旋转时的四个顶点（以origin为左下角）
    vertices_unrotated = [
        (0.0, 0.0),           # 左下（旋转中心）
        (length, 0.0),        # 右下
        (length, width),      # 右上
        (0.0, width)          # 左上
    ]

    # 2. 顺时针旋转：θ_clockwise = -θ_counterclockwise
    rad = math.radians(-angle_deg)
    cos_a = math.cos(rad)
    sin_a = math.sin(rad)

    # 3. 对每个顶点做旋转变换 + 平移
    rotated_vertices = []
    for dx, dy in vertices_unrotated:
        rx = dx * cos_a - dy * sin_a + x0
        ry = dx * sin_a + dy * cos_a + y0
        rotated_vertices.append((rx, ry))

    return rotated_vertices



def browser_to_folder():
    folder_path = QFileDialog.getExistingDirectory(
        parent=None,
        caption="选择文件夹",
        dir=".")
    if folder_path and os.path.isdir(folder_path):
        return folder_path
    else:
        QMessageBox.information(
            None,
            "错误",
            f"选择的目标路径非法！")
        return None