#!/usr/bin/env python3
"""Static package validator for the Shan Hai Yushou story-specific Skill.

Run from repository root:
    python shan-hai-yushou-director/scripts/validate_shanhai_package.py

This checks package completeness and critical project invariants. It does not
judge generated video quality or prove that a video model will obey prompts.
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "shan-hai-yushou-director"

REQUIRED = [
    "README.md", "SKILL.md",
    "references/story-bible.md",
    "references/visual-bible.md",
    "references/midjourney-asset-prompt-spec.md",
    "references/human-character-bible.md",
    "references/beast-lineage-bible.md",
    "references/scene-world-bible.md",
    "references/progression-system-bible.md",
    "references/five-elements-combat.md",
    "references/asset-production-pipeline.md",
    "references/episode-adaptation-pipeline.md",
    "references/storyboard-rules.md",
    "references/seedance-2.5-prompt-spec.md",
    "references/quality-control-matrix.md",
    "templates/production-lock-sheet.md",
    "templates/segment-prompt-template.md",
    "templates/beast-asset-card.md",
    "templates/scene-asset-card.md",
    "templates/episode-breakdown-template.md",
]

REQUIRED_TERMS = {
    "SKILL.md": ["唯一服务对象", "五行", "Seedance", "完整", "质量"],
    "references/story-bible.md": ["陆青玄", "小火", "沧澜", "苍芽", "小金", "石头", "八卷"],
    "references/five-elements-combat.md": ["木生火", "火生土", "土生金", "金生水", "水生木"],
    "references/progression-system-bible.md": ["个体实力等级", "血脉等级", "燃魂", "代价"],
    "references/visual-bible.md": ["妖兽写实", "人物动画化", "场景史诗化", "战斗水墨化", "特效物理化"],
    "references/quality-control-matrix.md": ["BLOCKER", "MAJOR", "G1", "G10"],
    "references/seedance-2.5-prompt-spec.md": ["末帧交接", "参考资产绑定", "时间线", "负面约束"],
}

errors = []
for rel in REQUIRED:
    if not (BASE / rel).is_file():
        errors.append(f"MISSING: {rel}")

for rel, terms in REQUIRED_TERMS.items():
    path = BASE / rel
    if not path.is_file():
        continue
    text = path.read_text(encoding="utf-8")
    for term in terms:
        if term not in text:
            errors.append(f"TERM MISSING: {rel} -> {term}")

# Keep story branches explicitly unresolved until the user decides.
story = BASE / "references/story-bible.md"
if story.exists():
    text = story.read_text(encoding="utf-8")
    for term in ["朱厌", "祸斗", "金乌", "待定"]:
        if term not in text:
            errors.append(f"STORY LOCK WARNING: expected unresolved branch marker {term}")

# Every relative markdown link in the dedicated package must resolve locally.
for md in BASE.rglob("*.md"):
    content = md.read_text(encoding="utf-8")
    import re
    for target in re.findall(r"\]\(([^)]+\.md)(?:#[^)]+)?\)", content):
        if target.startswith(("http://", "https://")):
            continue
        resolved = (md.parent / target).resolve()
        if not resolved.exists():
            errors.append(f"BROKEN LINK: {md.relative_to(BASE)} -> {target}")

if errors:
    print("FAIL: Shan Hai Yushou package validation")
    for item in errors:
        print(f"- {item}")
    sys.exit(1)

print(f"PASS: {len(REQUIRED)} required package files present; critical story/style/system terms verified.")
print("NOTE: This is a static documentation check, not a generated-video quality test.")
