#!/usr/bin/env python3
"""Генерация Obsidian Canvas (.canvas) дорожной карты: стикеры-карточки + группы-этапы."""
import json, random

random.seed(7)
def nid():
    return ''.join(random.choices('0123456789abcdef', k=16))

nodes, edges = [], []

def card(x, y, w, h, text, color=None):
    n = {"id": nid(), "type": "text", "text": text, "x": x, "y": y, "width": w, "height": h}
    if color: n["color"] = color
    nodes.append(n)
    return n

def group(x, y, w, h, label, color=None):
    n = {"id": nid(), "type": "group", "label": label, "x": x, "y": y, "width": w, "height": h}
    if color: n["color"] = color
    nodes.append(n)
    return n

def edge(a, b, label=None):
    e = {"id": nid(), "fromNode": a["id"], "fromSide": "bottom", "toNode": b["id"], "toSide": "top"}
    if label: e["label"] = label
    edges.append(e)

STAGES = [
    ("Этап 1 · Фундамент — база знаний", [
        "База знаний — продукты",
        "База знаний — возражения",
    ], "Агент отвечает без выдумок"),
    ("Этап 2 · Первый сквозной срез — компания X", [
        "Досье по компании X (факты + источники)",
        "Анализ болей X",
        "Черновик КП по X",
    ], "Цепочка целиком → показать коллеге"),
    ("Этап 3 · Повторяемость", [
        "Презентация из КП (6 слайдов)",
        "Прогон компаний Y и Z (≤30 мин)",
        "Скрининг 5 входящих заявок",
    ], "Конвейер повторён на 3 компаниях"),
    ("Этап 4 · Коммуникация", [
        "Разбор 3 реальных переписок",
        "Дайджест рынка по своим источникам",
        "Follow-up письма после встреч",
    ], "Работает на реальных диалогах"),
    ("Этап 5 · Реальный клиент и команда", [
        "Реальный лид → отправленное КП",
        "Инструкция для коллег (1 страница)",
    ], "Коллега справился без помощи"),
]

X, W = 0, 680
goal = card(X + 40, -180, W - 80, 120,
            "# От лида до КП\nИИ-конвейер продаж Магамеда\n*Порядок — по готовности, не по календарю*", color="4")

y = 0
groups = []
for title, tasks, checkpoint in STAGES:
    gh = 70 + len(tasks) * 120 + 100
    g = group(X, y, W, gh, title, color="5")
    ty = y + 60
    for task in tasks:
        card(X + 30, ty, W - 60, 100, f"- [ ] {task}", color="3")
        ty += 120
    card(X + 30, ty, W - 60, 80, f"🏁 **Чекпоинт:** {checkpoint}", color="2")
    groups.append(g)
    y += gh + 80

fin = card(X + 90, y, W - 180, 110,
           "🏁 **Готово:** первый реальный лид доведён до отправленного КП, реакция клиента зафиксирована", color="4")

edge(goal, groups[0])
for a, b in zip(groups, groups[1:]):
    edge(a, b)
edge(groups[-1], fin)

doc = {"nodes": nodes, "edges": edges}
out = "/Users/roman/OpenCode/SAP Alumni/Участник Магамед/roadmap.canvas"
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent=1)
print(f"saved {out}: {len(nodes)} nodes, {len(edges)} edges")
