#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_storyboard.py — 分镜稿结构检查器。

检查真实 SHOT 的结构字段、编号、BEAT 回溯与状态前后态。
本工具只检查结构完整性，不替代导演对动作、空间、物理因果和 Q1–Q5 的判断。

用法：
  python sd-storyboard-engine/scripts/check_storyboard.py <分镜稿.md>
  python sd-storyboard-engine/scripts/check_storyboard.py <分镜稿.md> --panels <P3故事板.md>
  python sd-storyboard-engine/scripts/check_storyboard.py --self-test
"""
import argparse
import json
import re
import sys
from pathlib import Path

TITLE_RE = re.compile(
    r"^### 镜头\s*(\d+)\s*\|\s*(SHOT-[A-Z0-9_-]+)\s*\|\s*(BEAT-[A-Z0-9_-]+)\s*\|",
    re.M,
)
FIELD_NAMES = [
    "对应节拍", "本镜目的", "时长预算", "场景", "画面内容", "动作链", "运镜执行",
    "状态", "光影", "色调", "台词", "重音", "人声", "音效",
]
EMPTY_OK = {"动作链", "台词", "重音", "人声", "音效"}
FIELD_RE = re.compile(r"^(" + "|".join(map(re.escape, FIELD_NAMES + ["镜内关键帧"])) + r")：[ \t]*(.*)$", re.M)


def split_shots(text):
    matches = list(TITLE_RE.finditer(text))
    shots = []
    for i, match in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        shots.append((match, text[match.start():end]))
    return shots


def check_text(text):
    errors, stats = [], {"shots": 0}
    shots = split_shots(text)
    stats["shots"] = len(shots)
    raw_titles = re.findall(r"^###\s*镜头\b.*$", text, re.M)
    if len(raw_titles) != len(shots):
        errors.append(f"发现 {len(raw_titles)} 个镜头标题，但只有 {len(shots)} 个符合标准格式；请检查标题中的 SHOT ID / BEAT ID")
    if not shots:
        return errors + ["未识别到标准镜头标题：### 镜头 N | SHOT-01 | BEAT-01 | ..."], stats

    numbers, shot_ids = [], set()
    for match, block in shots:
        number, shot_id, beat_id = int(match.group(1)), match.group(2), match.group(3)
        numbers.append(number)
        shot_suffix = re.search(r"(\d+)$", shot_id)
        if shot_suffix and int(shot_suffix.group(1)) != number:
            errors.append(f"镜头 {number:02d}：标题序号与 SHOT ID {shot_id} 不一致")
        if shot_id in shot_ids:
            errors.append(f"镜头 {number:02d}：SHOT ID {shot_id} 重复")
        shot_ids.add(shot_id)

        fields = {}
        for field_match in FIELD_RE.finditer(block):
            fields.setdefault(field_match.group(1), []).append(field_match.group(2).strip())

        for name in FIELD_NAMES:
            values = fields.get(name, [])
            if not values:
                errors.append(f"{shot_id}：缺少字段「{name}」")
            elif len(values) > 1:
                errors.append(f"{shot_id}：字段「{name}」重复出现 {len(values)} 次")
            elif not values[0] and name not in EMPTY_OK:
                errors.append(f"{shot_id}：字段「{name}」内容为空")
            elif values[0] in ("无", "—") and name not in EMPTY_OK:
                errors.append(f"{shot_id}：字段「{name}」不能用「无/—」代替")

        beat_values = fields.get("对应节拍", [])
        if beat_values and beat_id not in beat_values[0]:
            errors.append(f"{shot_id}：标题 BEAT ID={beat_id}，但「对应节拍」未回填该 ID")

        state_values = fields.get("状态", [])
        if state_values and state_values[0] not in ("无", "—") and "→" not in state_values[0]:
            errors.append(f"{shot_id}：状态字段必须明确 state_in → state_out")

    expected = list(range(1, len(numbers) + 1))
    if numbers != expected:
        errors.append(f"镜头序号必须从 1 连续递增；当前为 {numbers}")

    return errors, stats


MAP_BLOCK_RE = re.compile(r"```shot-panel-map\s*(.*?)```", re.S | re.I)
PANEL_MAP_RE = re.compile(
    r"^[ \t]*P(\d+)[ \t]*\|[ \t]*(SHOT-[A-Z0-9_-]+)[ \t]*\|[ \t]*(BEAT-[A-Z0-9_-]+)[ \t]*$",
    re.M,
)


def check_panel_map(shot_text, panel_text):
    """核对 P3 故事板面板是否从批准的 SHOT 序列一对一派生。"""
    errors = []
    shots = split_shots(shot_text)
    expected = []
    for match, block in shots:
        number, shot_id, beat_id = int(match.group(1)), match.group(2), match.group(3)
        expected.append((number, shot_id, beat_id))

    map_blocks = MAP_BLOCK_RE.findall(panel_text)
    if len(map_blocks) != 1:
        return [f"P3 故事板必须且只能包含一个 ```shot-panel-map 映射块；当前 {len(map_blocks)} 个"]

    raw_rows = [line for line in map_blocks[0].splitlines() if line.strip()]
    panels = []
    for match in PANEL_MAP_RE.finditer(map_blocks[0]):
        panels.append((int(match.group(1)), match.group(2), match.group(3)))
    if len(raw_rows) != len(panels):
        errors.append(f"shot-panel-map 有 {len(raw_rows) - len(panels)} 行格式错误；每行必须为 P01 | SHOT-01 | BEAT-01")

    if not panels:
        return ["P3 故事板的 shot-panel-map 映射块为空或格式错误；每行格式：P01 | SHOT-01 | BEAT-01"]
    if len(panels) != len(expected):
        errors.append(f"P3 面板数 {len(panels)} 与真实 SHOT 数 {len(expected)} 不相等")

    panel_numbers = [p[0] for p in panels]
    if panel_numbers != list(range(1, len(panels) + 1)):
        errors.append(f"P3 面板 ID 必须从 P01 连续编号；当前为 {panel_numbers}")

    mapped_shots = [p[1] for p in panels]
    if len(mapped_shots) != len(set(mapped_shots)):
        errors.append("P3 故事板存在重复 SHOT 映射；每个 SHOT 只能出现一次")

    for i, panel in enumerate(panels):
        if i >= len(expected):
            break
        exp_number, exp_shot, exp_beat = expected[i]
        panel_number, panel_shot, panel_beat = panel
        if panel_shot != exp_shot:
            errors.append(f"P3 面板 P{panel_number:02d} 映射 {panel_shot}，应为 {exp_shot}")
        if panel_beat != exp_beat:
            errors.append(f"P3 面板 P{panel_number:02d} 的 BEAT ID={panel_beat}，应为 {exp_beat}")

    return errors


def self_test():
    good = """### 镜头 01 | SHOT-01 | BEAT-01 | 室外 | 中景 | 35mm | 侧45度 | 固定 | 人物镜头
对应节拍：BEAT-01 · 主角发现门锁被破坏
本镜目的：让观众看清门锁损坏，建立危险已接近的信息
时长预算：3–4 秒
场景：老楼门口
画面内容：主角站在门框左侧，低头看向断裂的锁舌，右手悬停在门把上。
动作链：主角伸手触碰断裂锁舌，锁舌轻晃。
运镜执行：固定在门内侧两米处侧45度中景；全镜固定不移动，保留门锁与人物手部关系，让观众看清触碰结果。
镜内关键帧：无
状态：state_in 主角站立、双手空置 → state_out 主角右手触碰门锁
光影：走廊顶灯从右上方照亮门锁
色调：冷灰色，色温 4300K
台词：无
重音：无
人声：短促吸气
音效：金属锁舌轻响

### 镜头 02 | SHOT-02 | BEAT-01 | 室外 | 近景 | 50mm | 侧面平视 | 缓推 | 人物镜头
对应节拍：BEAT-01 · 主角确认门锁被破坏
本镜目的：呈现主角意识到危险后的微表情变化
时长预算：2–3 秒
场景：老楼门口
画面内容：主角抬眼望向门内，眉心收紧，右手仍停在门锁旁。
动作链：无复杂动作链
运镜执行：起幅固定于人物侧面中近景；主角抬眼时摄影机沿门内侧轨道缓慢推进约半步，匀速后减速停在侧脸近景，焦点始终锁定双眼。
状态：state_in 主角右手触碰门锁 → state_out 主角抬眼望向门内
光影：门内暖光勾出侧脸轮廓
色调：冷暖对照，色温 4100K
台词：无
重音：无
人声：无
音效：门内传来轻微脚步声
"""
    errors, stats = check_text(good)
    assert not errors, errors
    assert stats["shots"] == 2

    good_panels = """```shot-panel-map
P01 | SHOT-01 | BEAT-01
P02 | SHOT-02 | BEAT-01
```
"""
    assert not check_panel_map(good, good_panels), check_panel_map(good, good_panels)

    missing_panel = """```shot-panel-map
P01 | SHOT-01 | BEAT-01
```
"""
    assert any("面板数 1 与真实 SHOT 数 2" in e for e in check_panel_map(good, missing_panel))

    bad_panel_beat = good_panels.replace("SHOT-02 | BEAT-01", "SHOT-02 | BEAT-02")
    assert any("BEAT ID=BEAT-02" in e for e in check_panel_map(good, bad_panel_beat))

    duplicate_panel = good_panels.replace("SHOT-02 | BEAT-01", "SHOT-01 | BEAT-01")
    assert any("重复 SHOT 映射" in e for e in check_panel_map(good, duplicate_panel))

    duplicate_map_block = good_panels + good_panels
    assert any("必须且只能包含一个" in e for e in check_panel_map(good, duplicate_map_block))

    malformed_map_row = good_panels.replace("P02 | SHOT-02 | BEAT-01", "P02 | BAD-SHOT")
    assert any("行格式错误" in e for e in check_panel_map(good, malformed_map_row))

    bad_title = good.replace("### 镜头 02 | SHOT-02 | BEAT-01 |", "### 镜头 02 | 中景 |")
    errors, _ = check_text(bad_title)
    assert any("只有 1 个符合标准格式" in e for e in errors), errors

    bad_missing = good.replace("光影：走廊顶灯从右上方照亮门锁\n", "")
    errors, _ = check_text(bad_missing)
    assert any("缺少字段「光影」" in e for e in errors), errors

    bad_duplicate = good.replace("SHOT-02", "SHOT-01")
    errors, _ = check_text(bad_duplicate)
    assert any("SHOT ID SHOT-01 重复" in e for e in errors), errors

    bad_id_number = good.replace("SHOT-01", "SHOT-09", 1)
    errors, _ = check_text(bad_id_number)
    assert any("标题序号与 SHOT ID" in e for e in errors), errors

    bad_beat = good.replace("对应节拍：BEAT-01 · 主角发现门锁被破坏", "对应节拍：BEAT-02 · 主角发现门锁被破坏")
    errors, _ = check_text(bad_beat)
    assert any("标题 BEAT ID=BEAT-01" in e for e in errors), errors

    bad_order = good.replace("镜头 02", "镜头 03")
    errors, _ = check_text(bad_order)
    assert any("镜头序号必须从 1 连续递增" in e for e in errors), errors

    bad_state = good.replace("state_in 主角站立、双手空置 → state_out 主角右手触碰门锁", "主角站立")
    errors, _ = check_text(bad_state)
    assert any("状态字段必须明确" in e for e in errors), errors

    bad_budget = good.replace("时长预算：3–4 秒", "时长预算：")
    errors, _ = check_text(bad_budget)
    assert any("字段「时长预算」内容为空" in e for e in errors), errors

    print("[+] storyboard self-test PASSED (15 cases)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--panels", help="P3 故事板文档；核对面板与 SHOT / BEAT 一对一映射")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    if args.self_test:
        self_test()
        return 0
    if not args.file:
        parser.error("请提供分镜稿文件，或使用 --self-test")

    try:
        text = Path(args.file).read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"[-] 读取失败：{exc}")
        return 2

    errors, stats = check_text(text)
    if args.panels:
        try:
            panel_text = Path(args.panels).read_text(encoding="utf-8-sig")
        except (OSError, UnicodeDecodeError) as exc:
            print(f"[-] 故事板读取失败：{exc}")
            return 2
        errors.extend(check_panel_map(text, panel_text))
    if args.json:
        print(json.dumps({"stats": stats, "errors": errors}, ensure_ascii=False, indent=2))
    else:
        print(f"[i] {args.file} · 真实 SHOT {stats['shots']}")
        for error in errors:
            print("[-] FAIL: " + error)
        print("[+] PASS" if not errors else f"[-] FAIL {len(errors)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
