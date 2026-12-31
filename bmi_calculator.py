"""MedLab BMI Calculator - educational only, not medical advice."""
from dataclasses import dataclass


@dataclass
class Profile:
    name: str
    weight_kg: float
    height_m: float


def bmi(weight_kg: float, height_m: float) -> float:
    if weight_kg <= 0 or height_m <= 0:
        raise ValueError("weight and height must be positive")
    return weight_kg / (height_m ** 2)


def bmi_imperial(weight_lb: float, height_in: float) -> float:
    if weight_lb <= 0 or height_in <= 0:
        raise ValueError("weight and height must be positive")
    return 703 * weight_lb / (height_in ** 2)


def category(value: float) -> str:
    if value < 18.5:
        return "Underweight"
    if value < 25:
        return "Healthy weight"
    if value < 30:
        return "Overweight"
    return "Obesity range"


def healthy_weight_range(height_m: float) -> tuple[float, float]:
    """Return kg range corresponding to BMI 18.5 to 24.9."""
    if height_m <= 0:
        raise ValueError("height must be positive")
    return round(18.5 * height_m ** 2, 1), round(24.9 * height_m ** 2, 1)


def distance_to_healthy(profile: Profile) -> float:
    low, high = healthy_weight_range(profile.height_m)
    if profile.weight_kg < low:
        return round(low - profile.weight_kg, 1)
    if profile.weight_kg > high:
        return round(profile.weight_kg - high, 1)
    return 0.0


def summarize(profiles: list[Profile]) -> dict:
    values = [bmi(p.weight_kg, p.height_m) for p in profiles]
    counts: dict[str, int] = {}
    for v in values:
        counts[category(v)] = counts.get(category(v), 0) + 1
    return {
        "count": len(profiles),
        "average_bmi": round(sum(values) / len(values), 2) if values else 0,
        "categories": counts,
    }


def demo() -> None:
    profiles = [
        Profile("Asha", 55, 1.65),
        Profile("Rohan", 78, 1.75),
        Profile("Meera", 48, 1.60),
        Profile("Kabir", 95, 1.78),
    ]
    print("MedLab BMI Calculator (educational only)")
    for p in profiles:
        value = bmi(p.weight_kg, p.height_m)
        low, high = healthy_weight_range(p.height_m)
        print(f"{p.name}: BMI {value:.1f} - {category(value)} | healthy {low}-{high} kg | gap {distance_to_healthy(p)} kg")
    print("Imperial example:", round(bmi_imperial(154, 69), 1))
    print("Summary:", summarize(profiles))


if __name__ == "__main__":
    demo()
