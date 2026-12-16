import math, os
from PySide6.QtWidgets import QMessageBox, QFileDialog
from shapely import oriented_envelope
from shapely.geometry import MultiPoint, Polygon
from typing import List, Tuple
import pandas as pd
from collections import defaultdict
from ezdxf.entities import Text
from ezdxf.layouts import Modelspace
from ezdxf.enums import TextEntityAlignment
import re
import ezdxf
from ezdxf.math import Matrix44
from ezdxf import bbox
from ezdxf.math import Vec2
from ezdxf.addons import Importer
from ezdxf import transform as ezdxf_transform
from pathlib import Path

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

    # atan2(y, x) 得到弧度，x东 y北
    ang_rad = math.atan2(short_dy, short_dx)
    ang_deg = math.degrees(ang_rad)
    # 转到 [0,180)
    if ang_deg < 0:
        ang_deg += 180.0
    return ang_deg

# `long_edge_angle_from_east`
# **功能**：矩形四点，x东、y北；求长边与 x 正方向（东）夹角，逆时针为正，范围 [0, 180)
# - 输入：`rect_verts: List[Point]`：矩形四个顶点 [(x,y),...]
# - 输出：`float`：长边与正东方向逆时针夹角，单位度
def long_edge_angle_from_east(rect_verts: List[Point]) -> float:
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

    # 按边长降序，取最长边
    edges.sort(key=lambda item: item[0], reverse=True)
    _, long_dx, long_dy = edges[0]

    rad = math.atan2(long_dy, long_dx)
    deg = math.degrees(rad)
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
    df.columns = ["point_index", "location_7_total", "location_6_total", "height_total"]

    df["point_index"] = df["point_index"].astype(str).str.strip()
    df["location_7_total"] = pd.to_numeric(df["location_7_total"], errors="coerce")
    df["location_6_total"] = pd.to_numeric(df["location_6_total"], errors="coerce")
    df["height_total"] = pd.to_numeric(df["height_total"], errors="coerce")

    return df

# `read_dat_point_file_backup`
# **功能**：读取 dat 点文件，行格式：标号,,横坐标,纵坐标,值；自动区分 6 位整数坐标、7 位整数坐标，输出固定列：point_index, location_6, location_7, height
# - 输入：
#   file_path: str，dat 文件路径
#   encoding: str，文件编码，默认 "utf-8"
#   max_bad_lines: int，允许跳过的坏行上限
# - 输出：Tuple[pd.DataFrame, int]，df：结果表；bad_count：跳过的无效行数
def read_dat_point_file_backup(file_path: str, encoding: str = "utf-8", max_bad_lines: int = 10) -> Tuple[pd.DataFrame, int]:
    rows = []
    bad_count = 0

    # 判断一个数字字符串的整数部分位数
    def int_part_len(s: str) -> int:
        m = re.match(r"^\s*(-?)(\d+)(\.\d+)?\s*$", s)
        if not m:
            return 0
        return len(m.group(2))

    with open(file_path, "r", encoding=encoding) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split(",")
            # 结构：标号,空,坐标A,坐标B,height
            if len(parts) < 5:
                bad_count += 1
                if bad_count > max_bad_lines:
                    raise ValueError(f"坏行超过上限 {max_bad_lines}：{line}")
                continue

            idx_str = parts[0].strip()
            x_str = parts[2].strip()
            y_str = parts[3].strip()
            h_str = parts[4].strip()

            try:
                x = float(x_str)
                y = float(y_str)
                # 支持 "-" 代表空值
                height = None if h_str == "-" else float(h_str)
            except ValueError:
                bad_count += 1
                if bad_count > max_bad_lines:
                    raise ValueError(f"数值解析失败，坏行超限：{line}")
                continue

            len_x = int_part_len(x_str)
            len_y = int_part_len(y_str)

            # location_6：整数部分 6 位；location_7：整数部分 7 位
            if len_x == 6 and len_y == 7:
                loc6, loc7 = x, y
            elif len_x == 7 and len_y == 6:
                loc6, loc7 = y, x
            else:
                bad_count += 1
                if bad_count > max_bad_lines:
                    raise ValueError(f"坐标整数位数不是 6+7 组合：{line}")
                continue

            rows.append({
                "point_index": idx_str,
                "location_6": loc6,
                "location_7": loc7,
                "height": height
            })

    if not rows:
        raise RuntimeError("文件中没有识别到有效数据行")

    df = pd.DataFrame(rows)
    return df, bad_count

# `read_dat_point_file`
# **功能**：读取 dat 点文件，行格式：标号,,横坐标,纵坐标,值；自动区分 6 位整数坐标、7 位整数坐标，输出固定列：point_index, location_6, location_7, height
# - 输入：
#   file_path: str，dat 文件路径
#   encoding: str，文件编码，默认 "utf-8"
#   max_bad_lines: int，允许跳过的坏行上限
# - 输出：Tuple[pd.DataFrame, int]，df：结果表；bad_count：跳过的无效行数
def read_dat_point_file(file_path: str, encoding: str = "utf-8", max_bad_lines: int = 10, invert_height=False) -> Tuple[pd.DataFrame, int]:
    rows = []
    bad_count = 0

    # 判断一个数字字符串的整数部分位数
    def int_part_len(s: str) -> int:
        m = re.match(r"^\s*(-?)(\d+)(\.\d+)?\s*$", s)
        if not m:
            return 0
        return len(m.group(2))

    with open(file_path, "r", encoding=encoding) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split(",")
            # 结构：标号,空,坐标A,坐标B,height
            if len(parts) < 5:
                bad_count += 1
                if bad_count > max_bad_lines:
                    raise ValueError(f"坏行超过上限 {max_bad_lines}：{line}")
                continue

            idx_str = parts[0].strip()
            x_str = parts[2].strip()
            y_str = parts[3].strip()
            h_str = parts[4].strip()

            try:
                x = float(x_str)
                y = float(y_str)
                # "-" 代表空值，统一使用 pd.NA
                if h_str == "-":
                    height = pd.NA
                else:
                    height = float(h_str)
            except ValueError:
                bad_count += 1
                if bad_count > max_bad_lines:
                    raise ValueError(f"数值解析失败，坏行超限：{line}")
                continue

            len_x = int_part_len(x_str)
            len_y = int_part_len(y_str)

            # location_6：整数部分 6 位；location_7：整数部分 7 位
            if len_x == 6 and len_y == 7:
                loc6, loc7 = x, y
            elif len_x == 7 and len_y == 6:
                loc6, loc7 = y, x
            else:
                bad_count += 1
                if bad_count > max_bad_lines:
                    raise ValueError(f"坐标整数位数不是 6+7 组合：{line}")
                continue

            if invert_height:
                rows.append({
                    "point_index": idx_str,
                    "location_6": loc6,
                    "location_7": loc7,
                    "height": -height
                })
            else:
                rows.append({
                    "point_index": idx_str,
                    "location_6": loc6,
                    "location_7": loc7,
                    "height": height
                })

    if not rows:
        raise RuntimeError("文件中没有识别到有效数据行")

    df = pd.DataFrame(rows)
    # 把 height 设为可空浮点类型
    df["height"] = df["height"].astype("Float64")
    return df, bad_count

# `build_polyline_segments_from_points_up2positive`
# **功能**：根据点列表和高度阈值，按规则分组生成多段线顶点组；nan / None 按安全对待，可以正常和相邻点连线.适用于旧版dat,埋藏的管线相对高度为负
# - 输入：
#   point_list: list[tuple]，元组顺序 (point_index, location_6, location_7, height)
#   h_threshold: float，超高判定阈值：height > h_threshold → 超高；0 ≤ height ≤ h_threshold → 临界；height < 0、nan、None → 安全
# - 输出：list[dict]，每一项 {"type": str, "vertices": list[tuple[float, float]]}，type 可选："super_thick" / "thick" / "thin"
def build_polyline_segments_from_points_up2positive(point_list: list, h_threshold: float, invert_height=False) -> List[dict]:

    def classify(h):
        # print(h)
        # print(type(h))
        if h is None or (isinstance(h, float) and math.isnan(h)) or h is pd.NA:
            return "safe"
        if h > h_threshold:
            return "super_high"
        elif h > 0:
            return "critical"
        else:
            return "safe"

    classified = []
    for idx, loc6, loc7, h in point_list:
        # print(idx, loc6, loc7, h)
        cls = classify(h)
        classified.append({"xy": (loc6, loc7), "cls": cls})

    if len(classified) <= 1:
        return []

    seg_info = []
    for i in range(1, len(classified)):
        prev = classified[i - 1]
        curr = classified[i]
        if prev["cls"] == "super_high" or curr["cls"] == "super_high":
            t = "super_thick"
        elif prev["cls"] == "critical" or curr["cls"] == "critical":
            t = "thick"
        else:
            t = "thin"
        seg_info.append({"type": t, "p0": prev["xy"], "p1": curr["xy"]})

    if not seg_info:
        return []

    result_groups = []
    # 初始化第一条
    current_type = seg_info[0]["type"]
    current_verts = [seg_info[0]["p0"], seg_info[0]["p1"]]

    for seg in seg_info[1:]:
        if seg["type"] == current_type:
            current_verts.append(seg["p1"])
        else:
            result_groups.append({"type": current_type, "vertices": current_verts})
            current_type = seg["type"]
            current_verts = [seg["p0"], seg["p1"]]
    # 把最后一组加入列表，这一步不能漏
    result_groups.append({"type": current_type, "vertices": current_verts})

    return result_groups

# `build_polyline_segments_from_points_up2negative`
# **功能**：根据点列表和高度阈值，按规则分组生成多段线顶点组；nan / None 按安全对待，可以正常和相邻点连线.适用于新版dat,埋藏的管线相对高度为正
# - 输入：
#   point_list: list[tuple]，元组顺序 (point_index, location_6, location_7, height)
#   h_threshold: float，超高判定阈值：height < -h_threshold → 超高；0 > height > -h_threshold → 临界；height > 0、nan、None → 安全
# - 输出：list[dict]，每一项 {"type": str, "vertices": list[tuple[float, float]]}，type 可选："super_thick" / "thick" / "thin"
def build_polyline_segments_from_points_up2negative(point_list: list, h_threshold: float) -> List[dict]:

    def classify(h):
        # print(h)
        # print(type(h))
        if h is None or (isinstance(h, float) and math.isnan(h)) or h is pd.NA:
            return "safe"
        if h < -h_threshold:
            return "super_high"
        elif h < 0:
            return "critical"
        else:
            return "safe"

    classified = []
    for idx, loc6, loc7, h in point_list:
        # print(idx, loc6, loc7, h)
        cls = classify(h)
        classified.append({"xy": (loc6, loc7), "cls": cls})

    if len(classified) <= 1:
        return []

    seg_info = []
    for i in range(1, len(classified)):
        prev = classified[i - 1]
        curr = classified[i]
        if prev["cls"] == "super_high" or curr["cls"] == "super_high":
            t = "super_thick"
        elif prev["cls"] == "critical" or curr["cls"] == "critical":
            t = "thick"
        else:
            t = "thin"
        seg_info.append({"type": t, "p0": prev["xy"], "p1": curr["xy"]})

    if not seg_info:
        return []

    result_groups = []
    # 初始化第一条
    current_type = seg_info[0]["type"]
    current_verts = [seg_info[0]["p0"], seg_info[0]["p1"]]

    for seg in seg_info[1:]:
        if seg["type"] == current_type:
            current_verts.append(seg["p1"])
        else:
            result_groups.append({"type": current_type, "vertices": current_verts})
            current_type = seg["type"]
            current_verts = [seg["p0"], seg["p1"]]
    # 把最后一组加入列表，这一步不能漏
    result_groups.append({"type": current_type, "vertices": current_verts})

    return result_groups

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
def merge_submarine_and_pipeline_elevation(xlsx_file_path: str, xlsx_sheet_name: str, pipeline_related_elevation_file: str, xlsx_invert=False, dat_invert=False):
    df_submarine = read_longitudinal_profile_xlsx(xlsx_file_path, xlsx_sheet_name)
    if xlsx_invert:
        df_submarine["height_total"] = df_submarine["height_total"] * -1
    df_related_pipeline = read_dat_point_file(file_path=pipeline_related_elevation_file,invert_height=False)[0]
    if dat_invert:
        df_related_pipeline["height"] = df_related_pipeline["height"] * -1
    # print(df_submarine)
    df_submarine['location_7_pipeline_related'] = df_related_pipeline['location_7']
    df_submarine['location_6_pipeline_related'] = df_related_pipeline['location_6']
    df_submarine['pipeline_height_related'] = df_related_pipeline['height']

    # print(df_submarine.columns)
    # 列信息
    # Index(['point_index',
    #        'location_7_total', 'location_6_total', 'height_total',
    #        'location_7_pipeline_related', 'location_6_pipeline_related',
    #        'pipeline_height_related'],
    #       dtype='str')

    df_submarine['sea_bed_abs'] = df_submarine['height_total']
    mask = df_submarine['pipeline_height_related'] < 0
    df_submarine.loc[mask, 'sea_bed_abs'] = df_submarine.loc[mask, 'height_total'] - df_submarine.loc[mask, 'pipeline_height_related']

    df_submarine['pipe_top_abs'] = df_submarine['height_total']
    mask = df_submarine['pipeline_height_related'] > 0
    df_submarine.loc[mask, 'pipe_top_abs'] = df_submarine.loc[mask, 'height_total'] + df_submarine.loc[mask, 'pipeline_height_related']

    mask = df_submarine['pipeline_height_related'].isna()
    df_submarine.loc[mask, 'pipe_top_abs'] = pd.NA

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

# 在图廓边缘标记出经纬度
#
# `seg_angle`
# **功能**：求线段方向
# - 输入：`pa: Point`：纵断面成果表路径（xlsx文件位置）
# - 输入：`pb: Point`：xlsx文件sheet名称
# - 输出：`ang: float`, 线段的方向
def seg_angle(pa: Point, pb: Point) -> float:
    """线段方向，x东 y北，逆时针，单位度 [0,180)"""
    dx = pb[0] - pa[0]
    dy = pb[1] - pa[1]
    ang = math.degrees(math.atan2(dy, dx))
    if ang < 0:
        ang += 180.0
    return ang

# `point_on_segment`
# **功能**：判断点是否在线段上
# - 输入：`pt: Point`：待判断的点 (x,y)
# - 输入：`p0: Point`：线段起点
# - 输入：`p1: Point`：线段终点
# - 输入：`eps: float`：浮点容差，单位和坐标一致，用来抵消浮点计算误差
# - 输出：`bool`：点在线段上返回 True，否则 False
def point_on_segment(pt: Point, p0: Point, p1: Point, eps=1e-6) -> bool:
    vx, vy = pt
    ax, ay = p0
    bx, by = p1
    if not (min(ax, bx) - eps <= vx <= max(ax, bx) + eps):
        return False
    if not (min(ay, by) - eps <= vy <= max(ay, by) + eps):
        return False
    cross = (bx - ax) * (vy - ay) - (by - ay) * (vx - ax)
    return abs(cross) < eps

# `normalize_text_rotation`
# **功能**：修正文字旋转角度，保证文字基线平行边、汉字正向可读，文字与朝北方向夹角不超过 90°
# - 输入：`angle_deg: float`：原始边方向角度（单位：度，x东y北，逆时针为正）
# - 输出：`float`：修正后的文字旋转角度（单位：度）
def normalize_text_rotation(angle_deg: float) -> float:
    """
    保证文字可读、汉字正向朝上，偏转不超过 90°
    边平行基线，必要时翻转文字 180
    """
    # 范围：如果文字头朝下，转 180，让文字正向
    if 90.0 < angle_deg < 270.0:
        angle_deg -= 180.0
    # 收拢到 [-90, 90] 附近，满足朝北可读
    while angle_deg > 90:
        angle_deg -= 180
    while angle_deg < -90:
        angle_deg += 180
    return angle_deg

# `label_points_on_rect_edge`
# **功能**：在矩形边上的点位旁标注 XY 坐标，文字基线平行矩形边，自动修正旋转保证汉字可读、朝向不超过 90°
# - 输入：`msp`：ezdxf 的 modelspace 对象，用于添加图形文字
# - 输入：`rect_verts: list[Point]`：矩形 4 个顶点列表，顺序为闭合环
# - 输入：`label_points: list[Point]`：待标注的边上点位列表
# - 输入：`offset_dist: float`：文字相对于点位向外法向偏移距离
# - 输入：`text_height: float`：文字高度
# - 输出：无返回值，直接向 msp 追加 MTEXT 标注实体
def label_points_on_rect_edge(
    msp,
    rect_verts: list[Point],
    label_points: list[Point],
    offset_dist: float = 2.0,
    text_height: float = 1.5,
    enable_x: bool=False,
    enable_y: bool=False
):
    # 构造四条边
    # print(rect_verts)
    # print(label_points)
    edges = []
    n = len(rect_verts)
    for i in range(n):
        p0 = rect_verts[i]
        p1 = rect_verts[(i+1)%n]
        edges.append((p0, p1))

    for pt in label_points:
        found_edge = None
        for p0, p1 in edges:
            if point_on_segment(pt, p0, p1):
                found_edge = (p0, p1)
                break
        if found_edge is None:
            continue  # 不在矩形边上，跳过

        p0, p1 = found_edge
        ang = seg_angle(p0, p1)
        rot = normalize_text_rotation(ang)

        # 边的方向向量，取垂直向外偏移（法向）
        dx_e = p1[0] - p0[0]
        dy_e = p1[1] - p0[1]
        L = math.hypot(dx_e, dy_e)
        if L < 1e-9:
            continue
        # 逆时针法向向外
        nx = -dy_e / L
        ny = dx_e / L
        text_x = pt[0] + nx * offset_dist
        text_y = pt[1] + ny * offset_dist

        if enable_x and enable_y:
            text_str = f"X={pt[0]:.3f}\nY={pt[1]:.3f}"
        elif enable_x and not enable_y:
            text_str = f"{pt[0]:.0f}"
        elif not enable_x and enable_y:
            text_str = f"{pt[1]:.0f}"
        else:
            text_str = ""

        # print(text_str)

        msp.add_mtext(
            text_str,
            dxfattribs={
                "layer": "Border",
                "insert": (text_x, text_y),
                "char_height": text_height,
                "rotation": rot,
                "attachment_point": 5
            }
        )

# doc = ezdxf.new("R2018")
# msp = doc.modelspace()
#
# # 斜矩形
# rect = [(0, 0), (10, 2), (8, 12), (-2, 10)]
# # 边上已知点
# pts_on_edge = [(5, 1), (9, 5), (3, 11), (-1, 5)]
#
# # 先画出矩形框
# msp.add_lwpolyline(rect, close=True)
#
# # 标注
# label_points_on_rect_edge(
#     msp,
#     rect_verts=rect,
#     label_points=pts_on_edge,
#     offset_dist=1.8,
#     text_height=1.2
# )
#
# doc.saveas("rect_edge_label.dxf")

# `line_intersect`
# **功能**：求两条直线 a1x+b1y+c1=0、a2x+b2y+c2=0 的交点
# - 输入：`a1, b1, c1: float`：第一条直线方程系数
# - 输入：`a2, b2, c2: float`：第二条直线方程系数
# - 输入：`eps: float`：浮点容差，用来抵消浮点计算误差
# - 输出：`Point | None`：交点坐标，平行无交点返回 None
def line_intersect(a1, b1, c1, a2, b2, c2, eps=1e-9):
    det = a1 * b2 - a2 * b1
    if abs(det) < eps:
        return None
    x = (b1 * c2 - b2 * c1) / det
    y = (a2 * c1 - a1 * c2) / det
    return (x, y)

# `offset_parallel_rect`
# **功能**：生成与原矩形边平行、等距偏移的新矩形，和原矩形构成回字形，四边偏移距离相同；保证 d>0 向外扩，d<0 向内缩
# - 输入：`rect_verts: list[Point]`：原矩形四个顶点，闭合顺序（顺时针或逆时针均可）
# - 输入：`d: float`：偏移距离，正值向外扩，负值向内缩
# - 输入：`eps: float`：浮点容差，用来抵消浮点计算误差
# - 输出：`list[Point]`：偏移后矩形四个顶点，保持和输入一致顺序
def offset_parallel_rect(rect_verts: List[Point], d: float, eps=1e-9) -> List[Point]:
    # 计算有向面积，判断环绕方向
    area = 0.0
    n = 4
    for i in range(n):
        x0, y0 = rect_verts[i]
        x1, y1 = rect_verts[(i + 1) % n]
        area += (x0 * y1) - (x1 * y0)
    # area > 0 逆时针；area < 0 顺时针，需要翻转偏移符号
    sign = 1.0 if area > eps else -1.0
    d_effective = sign * d

    edges = []
    for i in range(n):
        x0, y0 = rect_verts[i]
        x1, y1 = rect_verts[(i + 1) % n]
        dx = x1 - x0
        dy = y1 - y0
        L = math.hypot(dx, dy)
        if L < eps:
            QMessageBox.information(
                None,
                "遇到问题",
                "请检查输入文件的正方向.")
            raise ValueError("矩形边长不能为 0")
        a = dy
        b = -dx
        c = -(a * x0 + b * y0) - d_effective * L
        edges.append((a, b, c))

    new_pts = []
    for i in range(n):
        l1 = edges[i]
        l2 = edges[(i + 1) % n]
        pt = line_intersect(*l1, *l2, eps=eps)
        if pt is None:
            raise RuntimeError("偏移后直线无交点，内缩距离过大")
        new_pts.append(pt)
    return new_pts


# `sample_polyline_by_distance_with_mileage`
# **功能**：沿不封闭多段线，从起点开始按固定里程间隔采样点位，强制带上终点，同时输出对应里程
# - 输入：`poly: list[Point]`：多段线顶点列表，起点→终点有序
# - 输入：`distance: float`：采样间隔，单位和坐标一致，必须大于 0
# - 输入：`eps: float`：浮点容差，用来抵消浮点计算误差
# - 输出：`list[tuple[Point, float]]`：列表内每一项为 (坐标点, 累计里程)，包含起点、间隔采样点、终点
def sample_polyline_by_distance_with_mileage(poly: List[Point], distance: float, eps=1e-9) -> List[Tuple[Point, float]]:
    if distance <= eps:
        raise ValueError("采样间隔 distance 必须大于 0")
    if len(poly) < 2:
        raise ValueError("多段线至少需要两个顶点")

    result = []
    # 起点，里程 0
    result.append((poly[0], 0.0))
    current_mile = 0.0
    next_sample_mile = distance

    for i in range(len(poly) - 1):
        p0 = poly[i]
        p1 = poly[i + 1]
        x0, y0 = p0
        x1, y1 = p1
        seg_len = math.hypot(x1 - x0, y1 - y0)
        if seg_len < eps:
            continue

        dx_seg = x1 - x0
        dy_seg = y1 - y0
        seg_start_mile = current_mile
        seg_end_mile = current_mile + seg_len

        # 在这条线段上生成所有落在区间内的采样点
        while next_sample_mile <= seg_end_mile + eps:
            t = (next_sample_mile - seg_start_mile) / seg_len
            x = x0 + t * dx_seg
            y = y0 + t * dy_seg
            result.append(((x, y), next_sample_mile))
            next_sample_mile += distance

        current_mile = seg_end_mile

    # 强制追加终点（如果最后一个采样点不是终点）
    last_pt, last_mile = result[-1]
    if math.hypot(last_pt[0] - poly[-1][0], last_pt[1] - poly[-1][1]) > eps:
        result.append((poly[-1], current_mile))

    return result


# `perpendicular_foot_point`
# **功能**：给定点 A，向直线（不限线段）求垂足
# - 输入：`seg_p0: Point`：线段起点
# - 输入：`seg_p1: Point`：线段终点
# - 输入：`A: Point`：外部点 A
# - 输入：`eps: float`：浮点容差
# - 输出：`Point`：垂足坐标
def perpendicular_foot_point(seg_p0: Point, seg_p1: Point, A: Point, eps=1e-9) -> Point:
    x0, y0 = seg_p0
    x1, y1 = seg_p1
    ax, ay = A
    dx_seg = x1 - x0
    dy_seg = y1 - y0
    len_sq = dx_seg ** 2 + dy_seg ** 2
    if len_sq < eps:
        return (x0, y0)
    t = ((ax - x0) * dx_seg + (ay - y0) * dy_seg) / len_sq
    px = x0 + t * dx_seg
    py = y0 + t * dy_seg
    return (px, py)

# `find_north_long_edge_and_inner_parallel_line`
# **功能**：输入矩形四点，选出最长边；在两条长边中取更靠北侧的那条；再在矩形内部生成一条和该长边平行、距离为 distance 的线段，端点落在两条短边上
# - 输入：`rect_verts: list[Point]`：矩形四个顶点，有序闭合
# - 输入：`distance: float`：新线段到选中长边的垂直距离，d=0 返回长边本身；d>0 向矩形内部偏移
# - 输入：`eps: float`：浮点容差，用来抵消浮点计算误差
# - 输出：`Tuple[Point, Point]`：内部线段 A 的两个端点
def find_north_long_edge_and_inner_parallel_line(rect_verts: List[Point], distance: float, eps=1) -> Tuple[Point, Point]:
    if distance < -eps:
        raise ValueError("distance 不能小于 0，只支持从北侧长边向矩形内部偏移")

    edges = []
    n = 4
    for i in range(n):
        p0 = rect_verts[i]
        p1 = rect_verts[(i + 1) % n]
        x0, y0 = p0
        x1, y1 = p1
        length = math.hypot(x1 - x0, y1 - y0)
        mid_y = (y0 + y1) / 2.0
        edges.append({"p0": p0, "p1": p1, "len": length, "mid_y": mid_y, "idx": i})

    max_len = max(e["len"] for e in edges)
    long_edges = [e for e in edges if math.isclose(e["len"], max_len, abs_tol=eps)]
    if len(long_edges) != 2:
        raise RuntimeError("输入不是矩形，无法找到两条等长长边")

    target_edge = max(long_edges, key=lambda e: e["mid_y"])
    opposite_long = [e for e in long_edges if e is not target_edge][0]
    p0_e, p1_e = target_edge["p0"], target_edge["p1"]

    foot = perpendicular_foot_point(p0_e, p1_e, opposite_long["p0"])
    total_width = math.hypot(foot[0] - opposite_long["p0"][0], foot[1] - opposite_long["p0"][1])
    d_actual = min(distance, total_width)

    x0, y0 = p0_e
    x1, y1 = p1_e
    dx = x1 - x0
    dy = y1 - y0
    L = math.hypot(dx, dy)
    if L < eps:
        raise ValueError("长边长度不能接近0")

    mid_e = ((x0 + x1) / 2, (y0 + y1) / 2)
    # 矩形重心
    cx = sum(p[0] for p in rect_verts) / 4.0
    cy = sum(p[1] for p in rect_verts) / 4.0
    dir_to_center = (cx - mid_e[0], cy - mid_e[1])

    n1x, n1y = -dy / L, dx / L
    n2x, n2y = dy / L, -dx / L
    dot1 = dir_to_center[0] * n1x + dir_to_center[1] * n1y
    inward_nx, inward_ny = (n1x, n1y) if dot1 > 0 else (n2x, n2y)

    off_mid_x = mid_e[0] + inward_nx * d_actual
    off_mid_y = mid_e[1] + inward_ny * d_actual
    a = dy
    b = -dx
    c = -(a * off_mid_x + b * off_mid_y)

    candidates = []
    for e in edges:
        s0, s1 = e["p0"], e["p1"]
        xs0, ys0 = s0
        xs1, ys1 = s1
        as_ = ys1 - ys0
        bs_ = xs0 - xs1
        cs_ = -(as_ * xs0 + bs_ * ys0)
        ip = line_intersect(a, b, c, as_, bs_, cs_, eps=eps)
        if ip is not None and point_on_segment(ip, s0, s1, eps):
            candidates.append(ip)

    unique = []
    for pt in candidates:
        dup = any(math.hypot(pt[0] - u[0], pt[1] - u[1]) < eps for u in unique)
        if not dup:
            unique.append(pt)

    if len(unique) != 2:
        raise RuntimeError(f"偏移直线和矩形边界得到 {len(unique)} 个交点，预期 2 个。target_edge={target_edge}, total_width={total_width}, d_actual={d_actual}")
    return unique[0], unique[1]


# ===================ezdxf部分================================================

# `add_rotated_text`
# **功能**：在指定坐标点添加单行文字，文字逆时针旋转指定角度，支持多种基点对齐
# - 输入：
#   msp: Modelspace，dxf模型空间对象
#   insert_pt: tuple[float, float]，文字对齐基点坐标（x，y，单位m）
#   text_str: str，待写入文字内容
#   angle_deg: float，逆时针旋转角度，单位：度，0度为水平向右
#   height: float，文字高度，单位m
#   align: TextEntityAlignment，对齐枚举，例如 LEFT、MIDDLE_CENTER、TOP_RIGHT
# - 输出：Text，生成的单行文字对象
def add_rotated_text(msp: Modelspace, insert_pt: tuple[float, float], text_str: str,
                     angle_deg: float, height: float = 2.5, align: TextEntityAlignment = TextEntityAlignment.MIDDLE_CENTER) -> Text:
    if angle_deg < 90:
        pass
    elif angle_deg < 180:
        angle_deg = angle_deg -180

    txt = msp.add_text(
        text_str,
        dxfattribs={
            "height": height,
            "rotation": angle_deg,
            "color": 3
        }
    )
    txt.set_placement(insert_pt, align=TextEntityAlignment.BOTTOM_CENTER)
    return txt


# `read_mixed_coord_txt`
# **功能**：读取文本，每行格式：x  y  val；自动判断是【6位整数在前 + 7位整数在后】还是【7位整数在前 + 6位整数在后】，同一文件只允许一种格式
# - 输入：
#   file_path: str，文件路径
#   encoding: str，文本编码，默认 "utf-8"
#   max_bad_lines: int，允许跳过的坏行上限，超过则抛出异常
# - 输出：Tuple[pd.DataFrame, str, int]，df：包含 col1, col2, value 的数据表；flag："6first" / "7first"；bad_count：跳过的坏行数量
def read_mixed_coord_txt(file_path: str, encoding: str = "utf-8", max_bad_lines: int = 10) -> Tuple[pd.DataFrame, str, int]:
    # 匹配：整数部分为6位或7位，后面可以带小数
    pat_6 = re.compile(r"^\s*(\d{6}(\.\d+)?)\s+(\d{7}(\.\d+)?)\s+([+-]?\d+(\.\d+)?)\s*$")
    pat_7 = re.compile(r"^\s*(\d{7}(\.\d+)?)\s+(\d{6}(\.\d+)?)\s+([+-]?\d+(\.\d+)?)\s*$")

    rows = []
    mode = None
    bad_count = 0

    with open(file_path, "r", encoding=encoding) as f:
        for line in f:
            line = line.strip()
            # 空行直接跳过
            if not line:
                continue

            m6 = pat_6.match(line)
            m7 = pat_7.match(line)

            if not m6 and not m7:
                bad_count += 1
                if bad_count > max_bad_lines:
                    raise ValueError(f"坏行数量超过上限 {max_bad_lines}，停止解析。最近坏行：{line}")
                continue

            if mode is None:
                if m6:
                    mode = "6first"
                else:
                    mode = "7first"

            if mode == "6first":
                if not m6:
                    bad_count += 1
                    if bad_count > max_bad_lines:
                        raise ValueError(f"判定为6位在前，但该行不匹配，坏行超限：{line}")
                    continue
                c1 = float(m6.group(1))
                c2 = float(m6.group(3))
                try:
                    val = float(m6.group(5))
                except:
                    val = pd.NA
            else:
                if not m7:
                    bad_count += 1
                    if bad_count > max_bad_lines:
                        raise ValueError(f"判定为7位在前，但该行不匹配，坏行超限：{line}")
                    continue
                c1 = float(m7.group(1))
                c2 = float(m7.group(3))
                try:
                    val = float(m7.group(5))
                except:
                    val = pd.NA


            rows.append({"col1": c1, "col2": c2, "value": val})

    if mode is None:
        raise RuntimeError("文件内没有识别到有效数据行")

    df = pd.DataFrame(rows)
    return df, mode, bad_count

# df, flag, bad = read_mixed_coord_txt("test.txt", max_bad_lines=5)
# print("格式标记：", flag)
# print("跳过坏行数量：", bad)
# print(df.head())

# `write_xyz_by_flag`
# **功能**：将 DataFrame 写回 xyz 文本，控制输出顺序：6位在前("6first") / 7位在前("7first")
# - 输入：
#   df: pd.DataFrame，必须包含 col1、col2、value 三列
#   out_path: str，输出文件路径
#   flag: str，"6first" 表示 col1(6位整数部分)在前；"7first" 表示 col1(7位整数部分)在前
#   encoding: str，输出编码，默认 "utf-8"
#   fmt: str，数值格式化模板，按需调整小数位数
# - 输出：无返回值，直接写入文件
def write_xyz_by_flag(df: pd.DataFrame, out_path: str, flag: str, encoding: str = "utf-8", fmt: str = "%.6f") -> None:
    if flag not in ("6first", "7first"):
        raise ValueError('flag 只能是 "6first" 或 "7first"')
    req_cols = {"col1", "col2", "value"}
    if not req_cols.issubset(df.columns):
        raise KeyError(f"df 缺少必要列，需要：{req_cols}")

    lines = []

    for _, row in df.iterrows():
        c1 = row["col1"]
        c1 = f"{c1:.2f}"
        c2 = row["col2"]
        c2 = f"{c2:.2f}"
        val = row["value"]

        if pd.isna(val):
            val = "-"
        else:
            val = float(val)
            val = f"{val:.2f}"

        if flag == "6first":
            # 6位在前：col1，col2，value
            lines.append(c1 + ' ' + c2 + ' ' + str(val) + '\n')
        else:
            # 7位在前：交换两个坐标顺序输出 col2，col1，value
            lines.append(c2 + ' ' + c1 + ' ' + str(val) + '\n')

    f = open(out_path, "w", encoding=encoding)
    f.writelines(lines)
    f.close()


# `write_xyz_to_dat`
# **功能**：将 DataFrame 写回dat文本，控制输出顺序：6位在前("6first") / 7位在前("7first")
# - 输入：
#   df: pd.DataFrame，必须包含 col1、col2、value 三列
#   out_path: str，输出文件路径
#   flag: str，"6first" 表示 col1(6位整数部分)在前；"7first" 表示 col1(7位整数部分)在前
#   encoding: str，输出编码，默认 "utf-8"
#   fmt: str，数值格式化模板，按需调整小数位数
# - 输出：无返回值，直接写入文件
def write_xyz_to_dat(
    df: pd.DataFrame,
    out_path: str,
    flag: str,
    with_index: bool=True,
    encoding: str = "utf-8",
    fmt: str = "%.2f") -> None:

    if flag not in ("6first", "7first"):
        raise ValueError('flag 只能是 "6first" 或 "7first"')
    req_cols = {"col1", "col2", "value"}
    if not req_cols.issubset(df.columns):
        raise KeyError(f"df 缺少必要列，需要：{req_cols}")

    lines = []
    index_number = 0

    for _, row in df.iterrows():
        c1 = str(round(row["col1"], 2))
        c2 = str(round(row["col2"], 2))
        val = row["value"]

        if pd.isna(val):
            val = "-"
        else:
            val = str(round(float(val), 2))

        if with_index:
            # 带标号输出
            if flag == "6first":
                # 6位在前：col1，col2，value
                lines.append('P' + str(index_number) + ',,' + c1 + ',' + c2 + ',' + val + '\n')
            else:
                # 7位在前：col2，col1，value
                lines.append('P' + str(index_number) + ',,' + c2 + ',' + c1 + ',' + val + '\n')
        else:
            # 不带标号输出
            if flag == "6first":
                # 6位在前：col1，col2，value
                lines.append(c1 + ',' + c2 + ',' + val + '\n')
            else:
                # 7位在前：col2，col1，value
                lines.append(c2 + ',' + c1 + ',' + val + '\n')
        index_number += 1

    f = open(out_path, "w", encoding=encoding)
    # print(out_path)
    f.writelines(lines)
    f.close()


def transform_msp(msp, angle_a: float):
    """
    对已有的 modelspace 执行旋转+平移变换

    Args:
        msp: ezdxf.modelspace() 对象
        angle_a: 已知角度 a (度)
    """
    # 1. 计算旋转角度（逆时针为正，顺时针为负）
    if angle_a >= 90:
        rot_angle_deg = 180 - angle_a  # 逆时针旋转 180-a
    else:
        rot_angle_deg = -angle_a  # 顺时针旋转 a

    rot_angle_rad = math.radians(rot_angle_deg)
    # print(f"旋转角度: {rot_angle_deg}°")

    # 2. 绕原点旋转所有实体
    rot_matrix = Matrix44.z_rotate(rot_angle_rad)
    for entity in msp:
        try:
            entity.transform(rot_matrix)
        except NotImplementedError:
            print(f"  [警告] {entity.dxftype()} 不支持 transform，已跳过")

    # 3. 计算旋转后的整体包围盒 → 外轮廓左下角
    extents = bbox.extents(msp)
    if not extents.has_data:
        raise ValueError("无法计算包围盒，modelspace 可能为空")

    min_x, min_y, _ = extents.extmin
    # print(f"外轮廓左下角: ({min_x:.4f}, {min_y:.4f})")

    # 4. 平移使左下角归零
    trans_matrix = Matrix44.translate(-min_x, -min_y, 0)
    for entity in msp:
        try:
            entity.transform(trans_matrix)
        except NotImplementedError:
            pass

# `draw_normal_at_polyline_points`
# **功能**：按顺序点列构成多段线，在指定点位绘制法线；点位落在折点时绘制角分线
# - 输入：`msp`：dxf 的 modelspace，用来新增直线
# - 输入：`poly_pts: list[Point]`：构成多段线的顶点序列，按顺序相连，Point 为 (x,y)
# - 输入：`points: list[Point]`：多段线上待绘制法线的点位列表，Point 为 (x,y)
# - 输入：`total_len: float`：法线总长度，中点落在点位上，默认 10.0
# - 输入：`eps: float`：浮点容差，单位和坐标一致，用于判断点重合、点在线段上
# - 输出：无返回值，直接在 msp 中添加 LINE 实体
def draw_normal_at_polyline_points(msp, poly_pts, points, total_len=10.0, eps=1e-8):
    from ezdxf.math import Vec2
    import math

    def normalize(v: Vec2) -> Vec2:
        l = v.magnitude
        if l < 1e-12:
            return Vec2(0, 0)
        return v / l

    def angle_bisector(dir_a: Vec2, dir_b: Vec2) -> Vec2:
        a = normalize(dir_a)
        b = normalize(dir_b)
        return normalize(a + b)

    verts = [Vec2(x, y) for x, y in poly_pts]
    if len(verts) < 2:
        return

    half = total_len / 2.0

    for pt in points:
        p = Vec2(pt[0], pt[1])

        is_vertex = False
        vertex_idx = -1
        for i, v in enumerate(verts):
            if p.distance(v) < eps:
                is_vertex = True
                vertex_idx = i
                break

        if is_vertex:
            i = vertex_idx
            if i == 0:
                v0 = verts[0]
                v1 = verts[1]
                tang = normalize(v1 - v0)
                normal = Vec2(-tang.y, tang.x)
            elif i == len(verts) - 1:
                v0 = verts[-2]
                v1 = verts[-1]
                tang = normalize(v1 - v0)
                normal = Vec2(-tang.y, tang.x)
            else:
                v_prev = verts[i - 1]
                v_curr = verts[i]
                v_next = verts[i + 1]
                d1 = normalize(v_curr - v_prev)
                d2 = normalize(v_next - v_curr)
                bis = angle_bisector(d1, d2)
                normal = Vec2(-bis.y, bis.x)
        else:
            seg_found = False
            for j in range(len(verts) - 1):
                s = verts[j]
                e = verts[j + 1]
                seg_vec = e - s
                denom = seg_vec.dot(seg_vec)
                if denom < 1e-12:
                    continue
                t = ((p - s).dot(seg_vec)) / denom
                if 0 - eps <= t <= 1 + eps:
                    tang = normalize(seg_vec)
                    normal = Vec2(-tang.y, tang.x)
                    seg_found = True
                    break
            if not seg_found:
                continue

        p_start = p + normal * half
        p_end = p - normal * half
        msp.add_line(p_start, p_end)

# `rect_short_edge_length`
# **功能**：由矩形4个顶点坐标，计算短边长度
# - 输入：`points: list[Point]`：矩形四个顶点，Point 为 (x,y)，按顺序依次相连
# - 输出：`float`：矩形短边长度
def rect_short_edge_length(points):
    from ezdxf.math import Vec2
    if len(points) != 4:
        raise ValueError("必须传入4个顶点")
    pts = [Vec2(p) for p in points]
    dists = []
    # 依次计算四条边距离
    for i in range(4):
        p1 = pts[i]
        p2 = pts[(i + 1) % 4]
        dists.append(p1.distance(p2))
    return min(dists)

# `label_points_index_and_height`
# **功能**：遍历 points_with_index，以 (location_6, location_7) 为坐标，在 dxf 中标注 point_index 和 height
# - 输入：`msp`：dxf 的 modelspace，用来新增文字
# - 输入：`points_with_index`：zip 生成列表，每项格式 (point_index, location_6, location_7, height)
# - 输入：`text_height: float`：CAD 文字高度，默认 2.5
# - 输出：无返回值，直接在 msp 中添加 TEXT 实体
def label_points_index_and_height(msp, points_with_index, text_height=2.5, invert_height=False):
    from ezdxf.math import Vec2
    from ezdxf.entities.text import TextEntityAlignment

    for idx, x, y, h_val in points_with_index:
        pos = Vec2(x, y)
        if invert_height:
            h_val = -h_val
        txt = f"{idx},\nH={h_val:.3f}"
        text = msp.add_text(txt, dxfattribs={
            "height": text_height,
        })
        text.set_placement(pos, align=TextEntityAlignment.LEFT)


# `calc_seabed_and_pipe_top`
# **功能**：读取海底标高和管顶标高dat文件，并生成两个list文件，list的内容是沿路径上各个点的海底高度和管线相对于海底的高度
# - 输入：`df_total`：DataFrame，列 point_index, location_6, location_7, height；height：海底连同管线顶部总高程
# - 输入：`df_cable_rel`：DataFrame，列 point_index, location_6, location_7, height；height：管线顶端相对海底高度，埋入负、悬空正，允许 nan
# - 输出：`DataFrame`，列依次为 point_index, location_6, location_7, height_bottom_orig, high_pipe_abs


def get_seabed_height_sequence_and_pipeline_top_sequence(seabed_dat_path: str, pipeline_top_dat_path: str):
    df_seabed_seq, _ = read_dat_point_file(file_path=seabed_dat_path, max_bad_lines=2)
    df_pipeline_top_seq, _ = read_dat_point_file(file_path=pipeline_top_dat_path, max_bad_lines=2)
    if len(df_seabed_seq) != len(df_pipeline_top_seq):
        QMessageBox.information(
            None,
            "数据错误",
            "两个dat的数据数量不一样，请检查"
        )
        return [], []

# `calc_path_cum_dist_with_height`
# **功能**：点依次连线形成路径，计算累计里程，输出 [点号, 累计距离, 高程] 列表；height 为 nan 时高程填 None
# - 输入：`df`：DataFrame，列 point_index, location_6, location_7, height，行顺序就是路径顺序
# - 输出：`List[List]`：[[point_index, cumulative_dist, height_val], ...]
def calc_path_cum_dist_with_height(df: pd.DataFrame) -> List[List]:
    result = []
    cum_dist = 0.0
    prev_x, prev_y = None, None

    for _, row in df.iterrows():
        idx = row["point_index"]
        x = float(row["location_6"])
        y = float(row["location_7"])
        h = row["height"]

        # nan 转为 None
        h_out = None if pd.isna(h) else float(h)

        if prev_x is not None and prev_y is not None:
            seg_len = ((x - prev_x) ** 2 + (y - prev_y) ** 2) ** 0.5
            cum_dist += seg_len

        result.append([idx, cum_dist, h_out])

        prev_x, prev_y = x, y
    return result

# `draw_polyline_by_mileage_height`
# **功能**：根据 [point_index, cumulative_dist, height_val] 列表绘制多段线；height_val 为 None 的点断开，分段绘制
# - 输入：`msp`：ezdxf modelspace
# - 输入：`path_list`：List[List]，每项 [point_index, cumulative_dist, height_val]
# - 输出：无返回，直接在 msp 添加多段线
from ezdxf.entities import LWPolyline

def draw_polyline_by_mileage_height(msp, path_list, color, line_width=1):
    current_segment = []
    for item in path_list:
        _, dist, h_val = item
        if h_val is None:
            # 遇到空高程，先输出当前段
            if len(current_segment) >= 2:
                pline = msp.add_lwpolyline(current_segment, dxfattribs={'color': color})
                pline.dxf.const_width = line_width
            current_segment = []
        else:
            current_segment.append((dist, h_val))
    # 循环结束，处理最后一段
    if len(current_segment) >= 2:
        pline = msp.add_lwpolyline(current_segment, dxfattribs={'color': color})
        pline.dxf.const_width = line_width

# `draw_mileage_height_grid`
# **功能**：绘制里程-高程剖面网格
# - 输入：
#   msp: ezdxf.modelspace.Modelspace，目标绘图模型空间
#   path_list: List[List]，每项 [point_index, cumulative_dist, height_val]，height_val 可为 None；非 None 时为负值
#   cell_w: float，网格单格宽度（里程方向），默认 50
#   cell_h: float，网格单格高度（向下为 y 增大），默认 20
#   text_h: float，标注文字高度，默认 2.5
# - 输出：Tuple[float, float, float, float]，x_min, x_max, y_min, y_max
import math
from ezdxf.enums import TextEntityAlignment

def draw_mileage_height_grid(msp, path_list, cell_w: float = 50, cell_h: float = 20, text_h: float = 2.5):
    valid_pts = []
    for _, dist, h in path_list:
        if h is not None:
            # h 本身是负高程，y = -h，y 为正，向下延伸
            valid_pts.append((dist, -h))

    if not valid_pts:
        raise ValueError("path_list 中没有有效的高程点，无法生成网格")

    xs = [p[0] for p in valid_pts]
    ys = [p[1] for p in valid_pts]

    raw_xmax = max(xs)
    raw_ymax = max(ys)

    # 网格起点固定 (0, 0)，向右、向下扩展，对齐网格
    x_min = 0.0
    x_max = math.ceil(raw_xmax / cell_w) * cell_w

    y_min = 0.0
    y_max = math.ceil(raw_ymax / cell_h) * cell_h

    # 多延申3行
    y_max = y_max + cell_h * 3

    # 竖线 + 底部里程标注
    x = x_min
    while x <= x_max:
        msp.add_line((x, -y_min), (x, -y_max))
        msp.add_text(f"{x:.0f}m", dxfattribs={"height": text_h}).set_placement(
            (x, -y_max-(text_h*1.2)),
            align=TextEntityAlignment.CENTER
        )
        x += cell_w

    # 横线 + 左侧高程标注（还原原始负高程）
    y = y_min
    while y <= y_max:
        msp.add_line((x_min, -y), (x_max, -y))
        orig_h = y/10
        msp.add_text(f"{orig_h:.1f}m", dxfattribs={"height": text_h}).set_placement(
            (x_min-(text_h*0.5), -y),
            align=TextEntityAlignment.RIGHT
        )
        y += cell_h

    return x_min, x_max, -y_min, -y_max

# `draw_mileage_height_grid_v2`
# **功能**：绘制里程-高程剖面网格
# - 输入：
#   msp: ezdxf.modelspace.Modelspace，目标绘图模型空间
#   path_list: List[List]，每项 [point_index, cumulative_dist, height_val]，height_val 可为 None
#   cell_w: float，网格单格宽度（里程方向），默认 50
#   cell_h: float，网格单格高度，默认 20
#   text_h: float，标注文字高度，默认 2.5
# - 输出：Tuple[float, float, float, float]，x_min, x_max, y_min, y_max
import math
from ezdxf.enums import TextEntityAlignment

def draw_mileage_height_grid_v2(msp, path_list, cell_w: float = 50, cell_h: float = 20, text_h: float = 2.5):
    # 预处理：有效点，y = -height_val
    valid_pts = []
    for _, dist, h in path_list:
        if h is not None:
            valid_pts.append((dist, -h))
    if not valid_pts:
        raise ValueError("path_list 没有有效的高程点，无法生成网格")

    xs = [p[0] for p in valid_pts]
    ys = [p[1] for p in valid_pts]

    raw_xmin, raw_xmax = min(xs), max(xs)
    raw_ymin, raw_ymax = min(ys), max(ys)

    # 网格起点固定 x=0，向右下铺开，外扩对齐网格
    x_min = 0.0
    x_max = math.ceil(raw_xmax / cell_w) * cell_w

    y_min = math.floor(raw_ymin / cell_h) * cell_h
    y_max = math.ceil(raw_ymax / cell_h) * cell_h

    # 竖线 + 底部里程标注
    x = x_min
    while x <= x_max:
        msp.add_line((x, y_min), (x, y_max))
        msp.add_text(f"{x:.0f}m", dxfattribs={"height": text_h}).set_placement(
            (x, y_max),
            align=TextEntityAlignment.CENTER
        )
        x += cell_w

    # 横线 + 左侧高程标注（还原回原始高程值）
    y = y_min
    while y <= y_max:
        msp.add_line((x_min, y), (x_max, y))
        orig_h = -y
        msp.add_text(f"{orig_h:.1f}m", dxfattribs={"height": text_h}).set_placement(
            (x_min, y),
            align=TextEntityAlignment.RIGHT
        )
        y += cell_h

    return x_min, x_max, y_min, y_max

# `import_rotate_and_shift_dxf_to_msp`
# **功能**：读取外部 dxf 文件，以 (0,0) 为中心逆时针旋转指定角度（单位度），再平移指定 xy 偏移，复制追加到当前 msp
# - 输入：
#   target_msp: ezdxf.modelspace.Modelspace，目标当前工作空间
#   external_dxf_path: str，外部 dxf 文件路径
#   rotate_deg: float，逆时针旋转角度（°），旋转中心 (0, 0)
#   shift_xy: Tuple[float, float]，(dx, dy) 平移量
# - 输出：None
def import_rotate_and_shift_dxf_to_msp(
    target_msp,
    external_dxf_path: str,
    rotate_deg: float,
    shift_xy: Tuple[float, float]
) -> None:
    """
    读取外部 dxf 文件，以 (0,0) 为中心逆时针旋转指定角度（单位度），
    再平移指定 xy 偏移，复制追加到当前 msp。
    """
    source_doc = ezdxf.readfile(external_dxf_path)
    target_doc = target_msp.doc

    # 构造变换矩阵：先旋转（绕Z轴逆时针），再平移
    # Matrix44.chain 从左到右依次应用变换
    m = Matrix44.chain(
        Matrix44.z_rotate(math.radians(rotate_deg)),
        Matrix44.translate(shift_xy[0], shift_xy[1], 0)
    )

    # 使用 Importer 处理资源依赖（图层、线型、块定义等）
    importer = Importer(source_doc, target_doc)

    # 记录导入前 target_msp 的实体数量
    entity_count_before = len(target_msp)

    # 将源 modelspace 的所有实体导入到 target_msp
    importer.import_modelspace(target_msp)
    importer.finalize()  # 必须调用，确保块定义等依赖项被完整导入

    # 获取新导入的实体（即 target_msp 中超出原有数量的部分）
    # ezdxf 的 Layout 是有序的，新实体追加在末尾
    all_entities = list(target_msp)
    new_entities = all_entities[entity_count_before:]

    # 对新导入的实体就地应用变换矩阵
    ezdxf_transform.inplace(new_entities, m=m)



# `get_east_short_edge_north_point`
# **功能**：输入矩形四个顶点，找出两条短边，选出中点x更大（整体更靠东侧）的短边，返回该短边上靠北的端点
# - 输入：rect_verts: List[Point]，矩形四点，x东、y北
# - 输出：Point，目标点
def get_east_short_edge_north_point(rect_verts: List[Point]) -> Point:
    if len(rect_verts) != 4:
        raise ValueError("必须传入4个顶点")

    edges = []
    for i in range(4):
        p0 = rect_verts[i]
        p1 = rect_verts[(i + 1) % 4]
        dx = p1[0] - p0[0]
        dy = p1[1] - p0[1]
        L = math.hypot(dx, dy)
        edges.append((p0, p1, L))

    # 区分短边
    edges.sort(key=lambda e: e[2])
    short_len = edges[0][2]
    short_edges = [e for e in edges if abs(e[2] - short_len) < 1e-2]
    if len(short_edges) != 2:
        raise ValueError("输入不是标准矩形，识别不到两条短边")

    # 按短边中点x判断：中点x更大 = 整体更靠东侧
    def edge_mid_x(e):
        p0, p1, _ = e
        return (p0[0] + p1[0]) / 2.0

    east_short_edge = max(short_edges, key=edge_mid_x)
    p0, p1, _ = east_short_edge

    # 选y更大，靠北侧端点
    return p0 if p0[1] > p1[1] else p1

def get_west_short_edge_north_point(rect_verts: List[Point]) -> Point:
    if len(rect_verts) != 4:
        raise ValueError("必须传入4个顶点")

    edges = []
    for i in range(4):
        p0 = rect_verts[i]
        p1 = rect_verts[(i + 1) % 4]
        dx = p1[0] - p0[0]
        dy = p1[1] - p0[1]
        L = math.hypot(dx, dy)
        edges.append((p0, p1, L))

    edges.sort(key=lambda e: e[2])
    short_len = edges[0][2]
    short_edges = [e for e in edges if abs(e[2] - short_len) < 1e-2]
    if len(short_edges) != 2:
        raise ValueError("输入不是标准矩形，识别不到两条短边")

    def edge_mid_x(e):
        p0, p1, _ = e
        return (p0[0] + p1[0]) / 2.0

    west_short_edge = min(short_edges, key=edge_mid_x)
    p0, p1, _ = west_short_edge
    return p0 if p0[1] > p1[1] else p1


# `replace_placeholder_to_temp`
# **功能**：读取指定文件，将内容中 "pic_name_placeholder" 替换为输入字符串，输出到名为 _new.dxf 的文本文件
# - 输入：
#   file_path: str，原始文件路径
#   replace_str: str，用于替换占位符的字符串
# - 输出：返回新文件路径
def replace_placeholder_to_temp(file_path: str, replace_str: str):
    file_path_class = Path(file_path)
    with open(str(file_path_class), "r", encoding="utf-8") as f_in:
        content = f_in.read()

    new_content = content.replace("pic_name_placeholder", replace_str)

    new_file = os.path.join(str(file_path_class.parent), file_path_class.stem + '_new.dxf')
    with open(new_file, "w", encoding="utf-8") as f_out:
        f_out.write(new_content)

    return new_file