# Personal Digital Asset Manager

A Python command-line application for managing digital assets such as software licenses, domains, hosting services and online subscriptions.

## Features

- Add digital assets.
- Generate unique asset IDs.
- Store provider and purchase information.
- Track expiry dates.
- Calculate purchase costs.
- View all assets.
- Search assets by name or provider.
- Filter assets by type.
- Identify assets expiring within 30 days.
- View expired assets.
- Update asset status.
- Delete asset records.
- Generate asset summaries.

## Technologies Used

- Python 3
- JSON
- File Handling
- Functions
- Modules
- Exception Handling
- Date and Time

## Project Structure

```text
Personal_Digital_Asset_Manager/
│
├── main.py
├── asset_manager.py
├── storage.py
├── reports.py
├── requirements.txt
├── .gitignore
├── README.md
│
└── data/
    └── assets.json
```

## Installation

1. Install Python 3.10 or later.
2. Clone or download this repository.
3. Open the project folder in VS Code.
4. Open the terminal.

## Run the Project

```bash
python main.py
```

No external packages are required.

## Example Workflow

1. Select Add Digital Asset.
2. Enter asset name: Website Hosting.
3. Enter asset type: Hosting.
4. Enter provider: Example Hosting Company.
5. Enter purchase date.
6. Enter expiry date.
7. Enter purchase cost.
8. Enter a description.
9. View All Assets to check the saved record.
10. View Expiring Assets to identify upcoming expirations.

## Asset Status

- Active: Asset is active and has more than 30 days before expiry.
- Expiring Soon: Expiry is within the next 30 days.
- Expired: Expiry date has passed.
- Inactive: Manually marked inactive.
- Lifetime: No expiry date has been entered.

## Sample Output

```text
========== DIGITAL ASSET SUMMARY ==========

Total Assets       : 3
Total Purchase Cost: ₹7500.00
Active             : 1
Inactive           : 0
Expiring Soon      : 1
Expired            : 1
Lifetime           : 0

Assets by Type:
Domain: 1
Hosting: 1
Software: 1
```

## Future Improvements

- Add expiry notifications.
- Add a graphical interface using Tkinter.
- Export asset reports to Excel.
- Generate PDF reports.
- Add asset renewal history.
- Add dashboard charts.
- Add automatic backup.

## Data Storage

All asset records are stored locally in:

`data/assets.json`

The JSON file is excluded from Git to protect personal records.

**Security note:** Do not store account passwords, API keys or secret access tokens in this application.

## Author

Python Developer

