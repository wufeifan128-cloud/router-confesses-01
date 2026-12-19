"""Wi-Fi router confesses entry.

One line, one sentence: it dies at the worst moment because
that is when the whole house asks for everything at once.
"""

import os

LINE = (
    "Fine, I confess: I die at 9 p.m. because that's when "
    "everyone streams, updates and video-calls at once — even "
    "routers deserve a union break."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
