"""
Eligibility Analyzer Module
Checks if a user profile meets a scheme's eligibility criteria
"""

from typing import Dict, Tuple


class EligibilityAnalyzer:
    """
    Rule-based eligibility analyzer.

    Each scheme can define an 'eligibility' dict with these keys:
      - min_age, max_age         : age range (inclusive)
      - max_income               : annual income ceiling (₹)
      - gender                   : required gender(s) e.g. ["Female"]
      - occupation               : required occupation(s) e.g. ["Farmer", "Student"]
      - categories               : required caste categories e.g. ["SC", "ST"]
      - gender_special / categories_special : at least one of these conditions must match
    """

    def check(self, profile: Dict, scheme: Dict) -> Dict:
        """
        Returns dict: { "status": "eligible" | "not_eligible" | "partial", "reason": str }
        """
        criteria = scheme.get("eligibility", {})
        if not criteria:
            return {
                "status": "partial",
                "reason": "No strict eligibility criteria defined. "
                          "Please visit the official portal to confirm."
            }

        failures = []
        passes = []

        # Age check
        age = profile.get("age", 0)
        if "min_age" in criteria and age < criteria["min_age"]:
            failures.append(f"Minimum age required is {criteria['min_age']} (yours: {age})")
        elif "min_age" in criteria:
            passes.append(f"Age {age} meets the minimum age {criteria['min_age']}")

        if "max_age" in criteria and age > criteria["max_age"]:
            failures.append(f"Maximum age allowed is {criteria['max_age']} (yours: {age})")
        elif "max_age" in criteria:
            passes.append(f"Age {age} is within the limit of {criteria['max_age']}")

        # Income check
        income = profile.get("annual_income", 0)
        if "max_income" in criteria and income > criteria["max_income"]:
            failures.append(
                f"Income limit is ₹{criteria['max_income']:,}/year "
                f"(yours: ₹{income:,})"
            )
        elif "max_income" in criteria:
            passes.append(f"Income ₹{income:,} is within the limit of ₹{criteria['max_income']:,}")

        # Gender check (strict requirement)
        gender = profile.get("gender", "")
        if "gender" in criteria and gender not in criteria["gender"]:
            failures.append(f"This scheme is for {', '.join(criteria['gender'])} only")
        elif "gender" in criteria:
            passes.append(f"Your gender ({gender}) meets the requirement")

        # Occupation check
        occupation = profile.get("occupation", "")
        if "occupation" in criteria and occupation not in criteria["occupation"]:
            failures.append(
                f"This scheme targets: {', '.join(criteria['occupation'])} "
                f"(your occupation: {occupation})"
            )
        elif "occupation" in criteria:
            passes.append(f"Occupation ({occupation}) matches")

        # Category check (strict)
        category = profile.get("category", "General")
        if "categories" in criteria and category not in criteria["categories"]:
            failures.append(
                f"This scheme requires category: {', '.join(criteria['categories'])} "
                f"(yours: {category})"
            )
        elif "categories" in criteria:
            passes.append(f"Your category ({category}) qualifies")

        # Special cases: scheme is open to either women OR SC/ST
        if "gender_special" in criteria or "categories_special" in criteria:
            gender_ok = gender in criteria.get("gender_special", [])
            cat_ok = category in criteria.get("categories_special", [])
            if not gender_ok and not cat_ok:
                failures.append(
                    f"This scheme is for: "
                    f"{', '.join(criteria.get('gender_special', []))} "
                    f"or categories {', '.join(criteria.get('categories_special', []))}"
                )
            else:
                passes.append("You meet the special eligibility criteria")

        # ─── Determine outcome ───
        if failures:
            reason = "You may **not be eligible** because:\n" + "\n".join(f"• {f}" for f in failures)
            if passes:
                reason += "\n\nHowever, you do meet:\n" + "\n".join(f"✓ {p}" for p in passes)
            reason += "\n\n*Always verify on the official portal before deciding.*"
            return {"status": "not_eligible", "reason": reason}

        if passes:
            reason = "You appear to meet all checked criteria:\n" + "\n".join(f"✓ {p}" for p in passes)
            reason += (
                "\n\n📌 Please verify complete requirements and required documents "
                "on the official portal before applying."
            )
            return {"status": "eligible", "reason": reason}

        return {
            "status": "partial",
            "reason": "Could not determine eligibility from available profile data. "
                      "Please visit the official portal or contact the relevant ministry."
        }
