"""Entry for make.fun bounty: Your Houseplant Writes Your Performance Review.

The brief asks for one funny line, written as a houseplant giving its
owner a performance review, as a small program that writes it.
"""

ENTRY = (
    "Performance review, from the monstera by the window: Meets "
    "expectations, mostly on Sundays. He waters me, apologises to my "
    "yellow leaf as if it filed a complaint, and once moved me six "
    "inches toward the light and called it a promotion for both of us. "
    "Development area: he talks to the laptop more than to me, and his "
    "idea of misting is sighing near the kettle. Recommendation: "
    "retain, rotate toward sunlight occasionally, and do not let him "
    "buy another fern until he can keep a basil plant alive past "
    "Thursday."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    print(ENTRY)


if __name__ == "__main__":
    main()
