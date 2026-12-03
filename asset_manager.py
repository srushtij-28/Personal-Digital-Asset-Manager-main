from datetime import date, datetime, timedelta
from storage import load_assets, save_assets

VALID_STATUSES = ["Active", "Inactive"]


def validate_date(value):
    try:
        date.fromisoformat(value)
        return True
    except ValueError:
        return False


def get_asset_status(asset):
    if asset["status"] == "Inactive":
        return "Inactive"

    expiry_date = asset.get("expiry_date", "")

    if not expiry_date:
        return "Lifetime"

    expiry = date.fromisoformat(expiry_date)

    if expiry < date.today():
        return "Expired"

    if expiry <= date.today() + timedelta(days=30):
        return "Expiring Soon"

    return "Active"


def add_asset(name, asset_type, provider, purchase_date,
              expiry_date, cost, description):

    assets = load_assets()

    asset_id = max(
        (item.get("id", 0) for item in assets),
        default=0
    ) + 1

    asset = {
        "id": asset_id,
        "name": name,
        "asset_type": asset_type,
        "provider": provider,
        "purchase_date": purchase_date,
        "expiry_date": expiry_date,
        "cost": round(cost, 2),
        "description": description,
        "status": "Active"
    }

    assets.append(asset)
    save_assets(assets)

    return asset


def get_all_assets():
    return sorted(load_assets(), key=lambda item: item["id"])


def search_assets(keyword):
    keyword = keyword.casefold()

    return [
        asset for asset in get_all_assets()
        if keyword in asset["name"].casefold()
        or keyword in asset["provider"].casefold()
        or keyword in asset["description"].casefold()
    ]


def filter_assets_by_type(asset_type):
    return [
        asset for asset in get_all_assets()
        if asset["asset_type"].casefold() == asset_type.casefold()
    ]


def get_expiring_assets():
    return [
        asset for asset in get_all_assets()
        if get_asset_status(asset) == "Expiring Soon"
    ]


def get_expired_assets():
    return [
        asset for asset in get_all_assets()
        if get_asset_status(asset) == "Expired"
    ]


def update_asset_status(asset_id, status):
    if status not in VALID_STATUSES:
        return False

    assets = load_assets()

    for asset in assets:
        if asset["id"] == asset_id:
            asset["status"] = status
            save_assets(assets)
            return True

    return False


def delete_asset(asset_id):
    assets = load_assets()

    updated_assets = [
        asset for asset in assets
        if asset["id"] != asset_id
    ]

    if len(updated_assets) == len(assets):
        return False

    save_assets(updated_assets)
    return True
