# Used Parts Inspection

An Odoo 15 module for recording and tracking the inspection of used auto parts in a salvage (used parts) business with two branches in Riyadh.

This module was built during my co-op training (CAS400) at iLines as a practice project for learning Odoo development.

## Features

- Record every inspected part with its reference, name and part number
- Store the vehicle details: car brand, car model and model year
- Classify each part by condition: Excellent, Good, Fair or Scrap
- Track the branch, inspection date and the person who inspected the part
- Expected selling price and an "Available for Sale" flag
- List view with a total of the expected prices
- Form view organised into sections (Part Information, Vehicle, Inspection, Pricing, Notes)
- Search by part name or reference
- Filters by condition, availability and branch
- Group By branch, condition, car brand, inspector and inspection month
- Sample data with 24 inspected parts

## Module Structure

```
used_parts_inspection/
├── __init__.py
├── __manifest__.py
├── data/
│   └── inspection_data.xml          # 24 sample inspections
├── models/
│   ├── __init__.py
│   └── part_inspection.py           # used.part.inspection model
├── security/
│   └── ir.model.access.csv          # access rights for internal users
├── static/description/
│   └── icon.png
└── views/
    ├── menu.xml                     # root and parent menus
    └── part_inspection_views.xml    # tree, form, search views and action
```

## Model: `used.part.inspection`

| Field | Type | Description |
|---|---|---|
| `reference` | Char | Unique inspection reference (e.g. UPI-0001) |
| `name` | Char | Part name |
| `part_number` | Char | Manufacturer part number |
| `car_brand` | Selection | Vehicle brand |
| `car_model` | Char | Vehicle model |
| `car_year` | Selection | Model year (generated dynamically) |
| `condition` | Selection | Excellent / Good / Fair / Scrap |
| `branch` | Selection | Branch 1 / Branch 2 |
| `inspection_date` | Date | Defaults to today |
| `inspector` | Char | Person who inspected the part |
| `price` | Float | Expected selling price (SAR) |
| `is_available` | Boolean | Available for sale |
| `notes` | Text | Inspection notes |

## Requirements

- Odoo 15.0 (Community)
- Python 3.10
- PostgreSQL

## Installation

1. Copy the `used_parts_inspection` folder into your custom addons directory.
2. Add the directory to `addons_path` in `odoo.conf`.
3. Restart the Odoo server.
4. Activate Developer Mode, open **Apps**, click **Update Apps List**.
5. Search for **Used Parts Inspection** and click **Activate**.

## Future Work

- Migrate the module to Odoo 20 (`tree` → `list`, version bump in the manifest)
- Link parts to Odoo products and stock locations
- Add a status bar workflow (Draft → Inspected → Listed → Sold)

## Author

Khalid Batis
