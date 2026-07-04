from typing import Final

CATEGORY_TAXONOMY: Final[tuple[str, ...]] = (
    "d2c_beauty_skincare",
    "fashion_apparel",
    "food_beverage",
    "fintech",
    "saas_b2b",
    "hospitality_travel",
    "home_lifestyle",
    "health_wellness",
    "other",
)

POSITIONING_TAXONOMY: Final[tuple[str, ...]] = (
    "premium_heritage",
    "mass_market",
    "disruptor_challenger",
    "niche_community_led",
)

CATEGORY_LOOKUP: Final[dict[str, str]] = {
    "d2c_beauty_skincare": "D2C beauty skincare",
    "fashion_apparel": "fashion apparel",
    "food_beverage": "food and beverage",
    "fintech": "fintech",
    "saas_b2b": "SaaS B2B",
    "hospitality_travel": "hospitality and travel",
    "home_lifestyle": "home and lifestyle",
    "health_wellness": "health and wellness",
    "other": "",
}

POSITIONING_LOOKUP: Final[dict[str, str]] = {
    "premium_heritage": "premium heritage",
    "mass_market": "mass market",
    "disruptor_challenger": "challenger brand",
    "niche_community_led": "niche community-led",
}


def normalize_category(value: str | None) -> str:
    if value in CATEGORY_TAXONOMY:
        return value
    return "other"


def normalize_positioning(value: str | None) -> str:
    if value in POSITIONING_TAXONOMY:
        return value
    return "disruptor_challenger"
