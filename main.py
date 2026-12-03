from datetime import date
from storage import initialize_storage
from asset_manager import (
    add_asset,
    get_all_assets,
    search_assets,
    filter_assets_by_type,
    get_expiring_assets,
    get_expired_assets,
    get_asset_status,
    update_asset_status,
    delete_asset,
    validate_date,
    VALID_STATUSES
)
from reports import generate_asset_summary, calculate_type_costs


def get_cost():
    try:
        cost = float(input("Enter purchase cost: ₹"))

        if cost < 0:
            print("Cost cannot be negative.")
            return None

        return round(cost, 2)

    except ValueError:
        print("Please enter a valid amount.")
        return None


def display_assets(assets):
    if not assets:
        print("\nNo digital assets found.")
        return

    print("\n" + "=" * 60)
    print("                 DIGITAL ASSET RECORDS")
    print("=" * 60)

    for asset in assets:
        print(f"\nAsset ID     : {asset['id']}")
        print(f"Name         : {asset['name']}")
        print(f"Type         : {asset['asset_type']}")
        print(f"Provider     : {asset['provider']}")
        print(f"Purchase Date: {asset['purchase_date']}")
        print(f"Expiry Date  : {asset['expiry_date'] or 'No Expiry'}")
        print(f"Cost         : ₹{asset['cost']:.2f}")
        print(f"Status       : {get_asset_status(asset)}")
        print(f"Description  : {asset['description']}")
        print("-" * 60)


def add_new_asset():
    print("\n--- ADD DIGITAL ASSET ---")

    name = input("Enter asset name: ").strip()
    asset_type = input("Enter asset type: ").strip()
    provider = input("Enter provider name: ").strip()
    purchase_date = input("Enter purchase date (YYYY-MM-DD): ").strip()
    expiry_date = input(
        "Enter expiry date (YYYY-MM-DD) or leave blank: "
    ).strip()
    description = input("Enter description: ").strip()

    if not all([name, asset_type, provider, purchase_date, description]):
        print("All fields except expiry date are required.")
        return

    if not validate_date(purchase_date):
        print("Invalid purchase date.")
        return

    if expiry_date and not validate_date(expiry_date):
        print("Invalid expiry date.")
        return

    if expiry_date and expiry_date < purchase_date:
        print("Expiry date cannot be before purchase date.")
        return

    cost = get_cost()

    if cost is None:
        return

    asset = add_asset(
        name,
        asset_type,
        provider,
        purchase_date,
        expiry_date,
        cost,
        description
    )

    print("\nDigital asset added successfully!")
    print(f"Generated Asset ID: {asset['id']}")


def view_all_assets():
    display_assets(get_all_assets())


def search_asset_records():
    keyword = input("\nEnter asset name, provider or keyword: ").strip()

    if not keyword:
        print("Search keyword cannot be empty.")
        return

    display_assets(search_assets(keyword))


def filter_asset_records():
    asset_type = input("Enter asset type: ").strip()

    if not asset_type:
        print("Asset type cannot be empty.")
        return

    display_assets(filter_assets_by_type(asset_type))


def view_expiring_assets():
    print("\n--- ASSETS EXPIRING WITHIN 30 DAYS ---")
    display_assets(get_expiring_assets())


def view_expired_assets():
    print("\n--- EXPIRED ASSETS ---")
    display_assets(get_expired_assets())


def change_asset_status():
    print("\n--- UPDATE ASSET STATUS ---")

    try:
        asset_id = int(input("Enter asset ID: "))

        if asset_id <= 0:
            print("Asset ID must be positive.")
            return

    except ValueError:
        print("Enter a valid asset ID.")
        return

    print("\n1. Active")
    print("2. Inactive")

    choice = input("Select new status: ").strip()

    if choice not in ("1", "2"):
        print("Invalid status selection.")
        return

    status = VALID_STATUSES[int(choice) - 1]

    if update_asset_status(asset_id, status):
        print("Asset status updated successfully.")
    else:
        print("Asset ID not found.")


def remove_asset():
    print("\n--- DELETE DIGITAL ASSET ---")

    try:
        asset_id = int(input("Enter asset ID: "))

        if asset_id <= 0:
            print("Asset ID must be positive.")
            return

    except ValueError:
        print("Enter a valid asset ID.")
        return

    confirmation = input(
        "Are you sure you want to delete this asset? (y/n): "
    ).strip().lower()

    if confirmation != "y":
        print("Deletion cancelled.")
        return

    if delete_asset(asset_id):
        print("Asset deleted successfully.")
    else:
        print("Asset ID not found.")


def show_asset_summary():
    summary = generate_asset_summary()

    print("\n========== DIGITAL ASSET SUMMARY ==========")
    print(f"Total Assets    : {summary['total_assets']}")
    print(f"Total Purchase Cost: ₹{summary['total_cost']:.2f}")
    print(f"Active          : {summary['active']}")
    print(f"Inactive        : {summary['inactive']}")
    print(f"Expiring Soon   : {summary['expiring_soon']}")
    print(f"Expired         : {summary['expired']}")
    print(f"Lifetime        : {summary['lifetime']}")

    print("\nAssets by Type:")

    if not summary["types"]:
        print("No asset records found.")
    else:
        for asset_type, count in sorted(summary["types"].items()):
            print(f"{asset_type}: {count}")

    print("\nPurchase Cost by Type:")

    for asset_type, amount in calculate_type_costs().items():
        print(f"{asset_type}: ₹{amount:.2f}")


def main():
    initialize_storage()

    while True:
        print("\n==========================================")
        print("          PERSONAL DIGITAL ASSET MANAGER")
        print("==========================================")
        print("1. Add Digital Asset")
        print("2. View All Assets")
        print("3. Search Assets")
        print("4. Filter Assets by Type")
        print("5. View Expiring Assets")
        print("6. View Expired Assets")
        print("7. Update Asset Status")
        print("8. Delete Asset")
        print("9. Asset Summary")
        print("10. Exit")
        print("==========================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_new_asset()
        elif choice == "2":
            view_all_assets()
        elif choice == "3":
            search_asset_records()
        elif choice == "4":
            filter_asset_records()
        elif choice == "5":
            view_expiring_assets()
        elif choice == "6":
            view_expired_assets()
        elif choice == "7":
            change_asset_status()
        elif choice == "8":
            remove_asset()
        elif choice == "9":
            show_asset_summary()
        elif choice == "10":
            print("\nThank you for using Digital Asset Manager!")
            break
        else:
            print("\nInvalid choice. Please select 1 to 10.")


if __name__ == "__main__":
    main()
