# Lesson 18 (Capstone): Read, Understand & Debug a Work-Style Python File
# Run this file with:  python3 ex18_capstone.py
#
# Your mission (NO Copilot!):
#   This script uses almost everything you learned (Lessons 1–17).
#   It contains 5 CLASSIC Python bugs hidden across the code.
#   Find and fix all 5 bugs so the output matches EXPECTED OUTPUT below!
#
# EXPECTED OUTPUT:
#   [START] parse_users
#   [END] parse_users
#   [START] build_report
#   [END] build_report
#   Active users: ['Vikas', 'Priya']
#   Sorted scores: [78, 88, 92, 95]
#   Discount for Vikas: 0%
#   Discount for Priya: 10%
#   Email for Rahul: N/A
#   Report saved to report.json: True

import json
from dataclasses import dataclass
from pathlib import Path


def log_step(func):
    def wrapper(*args, **kwargs):
        print(f"[START] {func.__name__}")
        result = func(*args, **kwargs)
        print(f"[END] {func.__name__}")
        return result
    return wrapper


@dataclass
class User:
    name: str
    score: int
    active: bool
    discount: int | None = None
    email: str | None = None


@log_step
def parse_users(raw_json: str) -> list[dict]:
    try:
        return json.loads(raw_json)
    except json.JSONDecodeError:
        return []


def format_discount(user: User) -> str:
    if user.discount is not None and user.discount >= 0:
        return f"{user.discount}%"
    return "N/A"


@log_step
def build_report(raw_users: list[dict]) -> dict:
    users = [
        User(
            name=u["name"],
            score=u["score"],
            active=u["active"],
            discount=u.get("discount"),
            email=u.get("email"), # error with Rahul row
        )
        for u in raw_users
    ]

    active_names = [u.name for u in users if u.active] # vikas & priya
    scores = [u.score for u in users] # [92,95,78,88]
    sorted_scores = sorted(scores)  

    discounts = {u.name: format_discount(u) for u in users} # {vikas:0, priya:10, anita: 5}
    emails = {u.name: u.email if u.email is not None else "N/A" for u in users} # {vikas, priya, rahul:N/A, anita}

    return {
        "active_users": active_names,
        "sorted_scores": sorted_scores,
        "discounts": discounts,
        "emails": emails,
    }


if __name__ == "__main__":
    sample_json = json.dumps([
        {"name": "Vikas", "score": 92, "active": True, "discount": 0, "email": "vikas@example.com"},
        {"name": "Priya", "score": 95, "active": True, "discount": 10, "email": "priya@example.com"},
        {"name": "Rahul", "score": 78, "active": False},
        {"name": "Anita", "score": 88, "active": False, "discount": 5, "email": "anita@example.com"},
    ])

    raw_users = parse_users(sample_json)
    # print(f"raw_users: {raw_users}")
    report = build_report(raw_users)

    report_path = Path("report.json")
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    print(f"Active users: {report['active_users']}")
    print(f"Sorted scores: {report['sorted_scores']}")
    print(f"Discount for Vikas: {report['discounts']['Vikas']}")
    print(f"Discount for Priya: {report['discounts']['Priya']}")
    print(f"Email for Rahul: {report['emails']['Rahul']}")
    print(f"Report saved to report.json: {report_path.exists()}")

#   Active users: ['Vikas', 'Priya']
#   Sorted scores: [78, 88, 92, 95]
#   Discount for Vikas: 0%
#   Discount for Priya: 10%
#   Email for Rahul: N/A
#   Report saved to report.json: True