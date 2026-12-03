from collections import Counter
from asset_manager import get_all_assets, get_asset_status


def generate_asset_summary():
    assets = get_all_assets()

    status_counts = Counter(
        get_asset_status(asset) for asset in assets
    )

    total_cost = sum(asset["cost"] for asset in assets)

    type_counts = Counter(
        asset["asset_type"] for asset in assets
    )

    return {
        "total_assets": len(assets),
        "total_cost": round(total_cost, 2),
        "active": status_counts.get("Active", 0),
        "inactive": status_counts.get("Inactive", 0),
        "expired": status_counts.get("Expired", 0),
        "expiring_soon": status_counts.get("Expiring Soon", 0),
        "lifetime": status_counts.get("Lifetime", 0),
        "types": dict(type_counts)
    }


def calculate_type_costs():
    assets = get_all_assets()
    totals = {}

    for asset in assets:
        asset_type = asset["asset_type"]

        totals[asset_type] = (
            totals.get(asset_type, 0) + asset["cost"]
        )

    return {
        asset_type: round(amount, 2)
        for asset_type, amount in sorted(totals.items())
    }
