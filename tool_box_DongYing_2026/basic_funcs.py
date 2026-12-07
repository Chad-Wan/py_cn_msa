import math, os
from PySide6.QtWidgets import QMessageBox, QFileDialog
from shapely import oriented_envelope
from shapely.geometry import MultiPoint, Polygon
from typing import List, Tuple
import pandas as pd
from collections import defaultdict

Point = Tuple[float, float]
Segment = Tuple[Point, Point]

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

def browser_to_file(file_format: str):
    file_path, filter_str = QFileDialog.getOpenFileName(
        parent=None,
        caption="请选择数据文件",
        dir=".",
        filter="{} File(*.{});;All Files (*.*)".format(file_format, file_format)
    )
    if file_path and os.path.isfile(file_path):
        return file_path
    else:
        QMessageBox.information(
            None,
            "错误",
            f"选择的目标路径非法！")
        return None

def min_rotated_bbox_with_margin(points: list[tuple[float, float]], dist: float):
    """
    求包围所有点的面积最小旋转矩形，向外预留 dist 距离
    :param points: 坐标列表，[(a,b), ...]，单位 m
    :param dist: 点到矩形边最小距离，>=0
    :return: 偏移后矩形四个顶点，顺序为 shapely 环顺序
    """
    if len(points) < 1:
        raise ValueError("至少传入一个点")
    mp = MultiPoint(points)
    bbox_geo = oriented_envelope(mp)

    if bbox_geo.geom_type in ("Point", "LineString"):
        # 点或者线，buffer 之后变成多边形
        buffered = bbox_geo.buffer(dist, join_style=2, mitre_limit=10.0)
    else:
        buffered = bbox_geo.buffer(dist, join_style=2, mitre_limit=10.0)

    if not isinstance(buffered, Polygon):
        raise RuntimeError("缓冲后不是简单多边形，请检查输入")

    coords = list(buffered.exterior.coords)
    return coords[:-1]

def seg_intersection(seg_a: Segment, seg_b: Segment, eps: float = 1e-9) -> List[Point]:
    """线段-线段求交，只返回落在线段上（含端点）的交点"""
    (x1, y1), (x2, y2) = seg_a
    (x3, y3), (x4, y4) = seg_b

    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    if math.isclose(den, 0, abs_tol=eps):
        return []

    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
    u = -((x1 - x2) * (y1 - y3) - (y1 - y2) * (x1 - x3)) / den

    if -eps <= t <= 1 + eps and -eps <= u <= 1 + eps:
        px = x1 + t * (x2 - x1)
        py = y1 + t * (y2 - y1)
        return [(px, py)]
    return []

# `grid_intersect_rotated_rect`
# **功能**：输入一个任意旋转矩形、网格间距 `d`；网格为轴对齐正方形，正方形顶点坐标都是 `d` 的整数倍，求网格线与矩形四条边的交点并去重。
# - 输入：
#   - `rect_verts: list[tuple[float, float]]`：矩形四个顶点
#   - `d: float`：网格正方形边长
# - 输出：`list[tuple[float, float]]`：全部交点
def grid_intersect_rotated_rect(rect_verts: List[Point], d: float) -> List[Point]:
    """
    :param rect_verts: 矩形四个顶点 [(x0,y0), (x1,y1), (x2,y2), (x3,y3)]，顺序为闭合环
    :param d: 网格正方形边长，正方形顶点坐标都是 d 的整数倍
    :return: 网格线与矩形四条边的全部交点，已去重
    """
    if len(rect_verts) != 4:
        raise ValueError("rect_verts 必须是 4 个顶点")

    # 拆成四条边
    rect_segs: List[Segment] = []
    for i in range(4):
        p0 = rect_verts[i]
        p1 = rect_verts[(i + 1) % 4]
        rect_segs.append((p0, p1))

    xs = [p[0] for p in rect_verts]
    ys = [p[1] for p in rect_verts]
    xmin, xmax = min(xs), max(xs)
    ymin, ymax = min(ys), max(ys)
    eps = 1e-9

    # 网格线：x = m*d，y = n*d
    x_start = math.floor(xmin / d) * d
    x_end = math.ceil(xmax / d) * d
    y_start = math.floor(ymin / d) * d
    y_end = math.ceil(ymax / d) * d

    intersections: List[Point] = []

    # 竖网格线 x = m*d
    x = x_start
    while x <= x_end + eps:
        grid_seg = ((x, y_start), (x, y_end))
        for seg in rect_segs:
            pts = seg_intersection(seg, grid_seg, eps)
            intersections.extend(pts)
        x += d

    # 横网格线 y = n*d
    y = y_start
    while y <= y_end + eps:
        grid_seg = ((x_start, y), (x_end, y))
        for seg in rect_segs:
            pts = seg_intersection(seg, grid_seg, eps)
            intersections.extend(pts)
        y += d

    # 简单去重
    unique = []
    for p in intersections:
        dup = False
        for q in unique:
            if math.hypot(p[0] - q[0], p[1] - q[1]) < eps:
                dup = True
                break
        if not dup:
            unique.append(p)
    return unique

# 把x值相同的点放在一组
def group_by_x(points: list[tuple[float, float]]) -> list[list[tuple[float, float]]]:
    groups = defaultdict(list)
    eps = 1e-9
    for pt in points:
        x, y = pt
        # 浮点匹配，不能直接 ==
        matched_key = None
        for k in groups.keys():
            if abs(x - k) < eps:
                matched_key = k
                break
        if matched_key is None:
            matched_key = x
        groups[matched_key].append(pt)
    return list(groups.values())

# 把y值相同的点放在一组
def group_by_y(points: list[tuple[float, float]]) -> list[list[tuple[float, float]]]:
    groups = defaultdict(list)
    eps = 1e-9
    for pt in points:
        x, y = pt
        matched_key = None
        for k in groups.keys():
            if abs(y - k) < eps:
                matched_key = k
                break
        if matched_key is None:
            matched_key = y
        groups[matched_key].append(pt)
    return list(groups.values())

#
# `short_edge_angle`
# **功能**：矩形四个顶点，x 向东正、y 向北正；求较短边与 x 正方向（东）的夹角。正方形时返回第一条边方向。角度范围 `[0, 180)`。
# - 输入：`rect_verts: list[tuple[float, float]]`：矩形四个顶点
# - 输出：`float`：角度，单位 °
def short_edge_angle(rect_verts: List[Point]) -> float:
    """
    矩形四个顶点（顺序任意，只要是闭合矩形），x东，y北
    返回：较短边 与 x 正方向（东）的夹角，单位度，范围 [0, 180)
    """
    if len(rect_verts) != 4:
        raise ValueError("必须传入4个顶点")

    # 四条边向量 + 长度
    edges = []
    for i in range(4):
        x0, y0 = rect_verts[i]
        x1, y1 = rect_verts[(i + 1) % 4]
        dx = x1 - x0
        dy = y1 - y0
        length = math.hypot(dx, dy)
        edges.append((length, dx, dy))

    # 合并两组对边（矩形只有两种边长）
    # 按长度分组，取短的那一组
    e1_len, e1_dx, e1_dy = edges[0]
    # 找不一样长度的那条
    short_dx, short_dy = e1_dx, e1_dy
    for L, dx, dy in edges[1:]:
        if not math.isclose(L, e1_len):
            if L < e1_len:
                short_dx, short_dy = dx, dy
            else:
                short_dx, short_dy = e1_dx, e1_dy
            break
    else:
        # 正方形，两条边一样长，直接用第一条边
        short_dx, short_dy = e1_dx, e1_dy

    # atan2(y, x) 得到弧度，x东 y北，正好符合你的坐标系
    ang_rad = math.atan2(short_dy, short_dx)
    ang_deg = math.degrees(ang_rad)
    # 转到 [0,180)
    if ang_deg < 0:
        ang_deg += 180.0
    return ang_deg

def long_edge_angle_from_east(rect_verts: List[Point]) -> float:
    """
    矩形四点，x东、y北；求长边与 x 正方向（东）夹角，逆时针为正，范围 [0, 180)
    """
    if len(rect_verts) != 4:
        raise ValueError("必须传入4个顶点")

    edges = []
    for i in range(4):
        x0, y0 = rect_verts[i]
        x1, y1 = rect_verts[(i + 1) % 4]
        dx = x1 - x0
        dy = y1 - y0
        L = math.hypot(dx, dy)
        edges.append((L, dx, dy))

    # 拿到两种边长
    len_list = [e[0] for e in edges]
    # 区分长边长度
    L0, L1 = len_list[0], len_list[1]
    long_dx, long_dy = 0.0, 0.0
    if math.isclose(L0, L1):
        # 正方形，随便取第一条
        long_dx, long_dy = edges[0][1], edges[0][2]
    else:
        # 找一个长边
        for L, dx, dy in edges:
            if L > L0 + 1e-9 or (not math.isclose(L, L0) and L > L1):
                long_dx, long_dy = dx, dy
                break
        else:
            long_dx, long_dy = edges[0][1], edges[0][2]

    rad = math.atan2(long_dy, long_dx)
    deg = math.degrees(rad)
    # 转到 [0, 180)
    if deg < 0:
        deg += 180.0
    return deg

def scale_similar_rect(rect_verts: List[Point], scale: float) -> List[Point]:
    """
    输入原矩形四个顶点（顺序保持一致），中心不变、边平行、相似缩放
    :param rect_verts: [(x0,y0), (x1,y1), (x2,y2), (x3,y3)]
    :param scale: 缩放比例，>0
    :return: 缩放后的四个顶点，顺序和输入一致
    """
    if scale <= 0:
        raise ValueError("缩放比例必须大于 0")
    xs = [p[0] for p in rect_verts]
    ys = [p[1] for p in rect_verts]
    cx = sum(xs) / 4.0
    cy = sum(ys) / 4.0

    new_verts = []
    for x, y in rect_verts:
        nx = cx + (x - cx) * scale
        ny = cy + (y - cy) * scale
        new_verts.append((nx, ny))
    return new_verts

#
# `read_longitudinal_profile_xlsx`
# **功能**：读取excel版本的纵断面成果表，并返回dataframe数据格式
# - 输入：`xlsx_file_path: str`：纵断面成果表路径（xlsx文件位置）
# - 输入：`sheet_name: str`：xlsx文件sheet名称
# - 输出：`df: pd.DataFrame`：dataframe数据格式
def read_longitudinal_profile_xlsx(xlsx_file_path: str, sheet_name: str) -> pd.DataFrame:
    df_raw = pd.read_excel(
        xlsx_file_path,
        sheet_name=sheet_name,
        skiprows=3,
        header=None
    )

    # 只保留前 4 列
    df = df_raw.iloc[:, :4].copy()
    df.columns = ["point_index", "location_7", "location_6", "height"]

    df["point_index"] = df["point_index"].astype(str).str.strip()
    df["location_7"] = pd.to_numeric(df["location_7"], errors="coerce")
    df["location_6"] = pd.to_numeric(df["location_6"], errors="coerce")
    df["height"] = pd.to_numeric(df["height"], errors="coerce")

    return df

#
# `create_elevation_dat`
# **功能**：将pandas化的成果表重写成dat格式，每行类似于： K0+010.176,,396935.55,4235604.45,-12.29; 生成海底标高.dat 或者管顶标高.dat
# - 输入：`df: pd.DataFrame`：df化之后的果表
# - 输入：`target_file: str`：最终生成的dat文件路径和名字
# - 输出：无
def create_elevation_dat(df: pd.DataFrame, target_file: str):
    dat_lines = []
    for row in df.itertuples(index=False):
        if round(row.height, 2) < 100:
            dat_lines.append(row.point_index + ",," +
                             str(round(row.location_6, 2)) + "," +
                             str(round(row.location_7, 2)) + "," +
                             str(round(row.height, 2)) + "\n")
        else:
            dat_lines.append(row.point_index + ",," +
                             str(round(row.location_6, 2)) + "," +
                             str(round(row.location_7, 2)) + "," +
                             "-\n")

    f = open(target_file, "w")
    f.writelines(dat_lines)
    f.close()

#
# `read_pipeline_related_elevation_dat`
# **功能**：读取输油海管相对海底平面高程.dat; 生成对应的pd.dataframe数据
# - 输入：`target_file: str`：输油海管相对海底平面高程.dat 的路径
# - 输入：`df: pd.DataFrame`：生成的对应的pd.dataframe数据
# - 输出：无
def read_pipeline_related_elevation_dat(target_file: str):
    f = open(target_file, "r")
    lines = f.readlines()
    f.close()

    pipeline_info_list = []

    for line in lines:
        # print(line.split(","))
        try:
            point_index, location_6, location_7, height = line.replace('\n', '').replace(',', ' ').split()
        except:
            continue

        try:
            height = round(float(height),2)
        except:
            height = 1000.0
        pipeline_info_list.append([point_index, round(float(location_6),2), round(float(location_7),2),  round(float(height),2)])

    # print(pipeline_info_list)

    df = pd.DataFrame(
        pipeline_info_list,
        columns=["point_index", "location_6", "location_7", "height"]
    ).astype({
        "point_index": str,
        "location_7": float,
        "location_6": float,
        "height": float
    })

    return df

#
# `merge_submarine_and_pipeline_elevation`
# **功能**：读取输油海管相对海底平面高程和海底平面高程集中到一个dataframe中，并计算出海管绝对值高程
# - 输入：`xlsx_file_path: str`：纵断面成果表路径（xlsx文件位置）
# - 输入：`xlsx_sheet_name: str`：xlsx文件sheet名称
# - 输入：`pipeline_related_elevation_file: str`：输油海管相对海底平面高程.dat 的路径
# - 输出：混合pd.dataframe, 列名为
# [point_index, location_7, location_6, height,
# location_7_pipeline, location_6_pipeline, pipeline_related_height,
# pipeline_abs_height]
def merge_submarine_and_pipeline_elevation(xlsx_file_path: str, xlsx_sheet_name: str, pipeline_related_elevation_file: str):
    df_submarine = read_longitudinal_profile_xlsx(xlsx_file_path, xlsx_sheet_name)
    df_related_pipeline = read_pipeline_related_elevation_dat(pipeline_related_elevation_file)
    # print(df_submarine)
    # print(df_related_pipeline)
    df_submarine['location_7_pipeline'] = df_related_pipeline['location_7'].values
    df_submarine['location_6_pipeline'] = df_related_pipeline['location_6'].values
    df_submarine['pipeline_related_height'] = df_related_pipeline['height'].values
    df_submarine['pipeline_abs_height'] = df_submarine['pipeline_related_height']+df_submarine['height']

    return df_submarine

# if __name__ == "__main__":
#     # 示例：斜矩形
#     rect = [(0, 0), (10, 2), (8, 12), (-2, 10)]
#     d = 2.0
#     result = grid_intersect_rotated_rect(rect, d)
#     print("交点列表：")
#     for pt in result:
#         print(pt)

# import ezdxf
#
# points = [(1,1), (2,4), (3,3), (4,3)]
# points_2 = min_rotated_bbox_with_margin(points,2)
# points_3 = grid_intersect_rotated_rect(points_2, 2)
#
#
# # 1. 创建一个新的 DXF 文档（推荐 R2010 版本，兼容性好）
# doc = ezdxf.new("R2018")
#
# # 预先创建图层，方便管理不同运算结果的显示
# doc.layers.add(name="BOUNDARY", color=3)      # 绿色
# # 获取模型空间（所有图形都画在这里）
# msp = doc.modelspace()
#
# msp.add_lwpolyline(points, close=True, dxfattribs={'layer': 'BOUNDARY'})
# msp.add_lwpolyline(points_2, close=True, dxfattribs={'layer': 'BOUNDARY'})
# msp.add_lwpolyline(points_3, close=True, dxfattribs={'layer': 'BOUNDARY'})
# # 4. 保存为 DXF 文件
# doc.saveas("E:/zz_temp/my_drawing.dxf")