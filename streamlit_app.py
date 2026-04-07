import pandas as pd

# ----------------------
# Customers
# ----------------------
customers = pd.DataFrame([
    [1, 'Avery Thompson', '970-555-0101', 'avery.thompson@example.com'],
    [2, 'Jordan Mitchell', '970-555-0102', 'jordan.mitchell@example.com'],
    [3, 'Casey Reynolds', '970-555-0103', 'casey.reynolds@example.com'],
    [4, 'Morgan Patel', '970-555-0104', 'morgan.patel@example.com'],
    [5, 'Riley Chen', '970-555-0105', 'riley.chen@example.com'],
    [6, 'Taylor Brooks', '970-555-0106', 'taylor.brooks@example.com'],
    [7, 'Cameron Diaz', '970-555-0107', 'cameron.diaz@example.com'],
    [8, 'Sydney Parker', '970-555-0108', 'sydney.parker@example.com'],
], columns=["customer_id", "full_name", "phone", "email"])


# ----------------------
# Statuses
# ----------------------
statuses = pd.DataFrame([
    [1, 'New Lead', 1],
    [2, 'Qualified', 2],
    [3, 'Measured', 3],
    [4, 'Estimate Sent', 4],
    [5, 'Selection Complete', 5],
    [6, 'Deposit Received', 6],
    [7, 'Materials Ordered', 7],
    [8, 'Materials Received', 8],
    [9, 'Installer Scheduled', 9],
    [10, 'Install Complete', 10],
    [11, 'Final Payment', 11],
    [12, 'Closed', 12],
], columns=["status_id", "status_name", "sort_order"])


# ----------------------
# Jobs
# ----------------------
jobs = pd.DataFrame([
    [1, 1, '1123 Pine St', 'Glenwood Springs', 'CO', '81601', 'Flooring', 1, None],
    [2, 2, '88 Canyon View Dr', 'Carbondale', 'CO', '81623', 'Both', 2, None],
    [3, 3, '450 Aspen Ridge Rd', 'New Castle', 'CO', '81647', 'Countertops', 3, None],
    [4, 4, '17 Riverwalk Ln', 'Silt', 'CO', '81652', 'Flooring', 4, None],
    [5, 5, '901 Meadow Ct', 'Glenwood Springs', 'CO', '81601', 'Both', 5, None],
    [6, 6, '2300 Grand Ave', 'Glenwood Springs', 'CO', '81601', 'Flooring', 6, None],
    [7, 7, '65 Elk Run', 'Carbondale', 'CO', '81623', 'Countertops', 7, None],
    [8, 8, '778 Maple St', 'New Castle', 'CO', '81647', 'Flooring', 8, 'Rocky Mountain Install Crew'],
], columns=[
    "job_id", "customer_id", "address", "city", "state",
    "postal_code", "job_type", "status_id", "installer_name"
])


# ----------------------
# Material Orders
# ----------------------
material_orders = pd.DataFrame([
    [7, 'Shaw Flooring', 'Luxury Vinyl Plank', '2026-03-18', '2026-04-01', None],
    [8, 'Mohawk', 'Carpet roll', '2026-03-12', '2026-03-25', '2026-03-24'],
], columns=[
    "job_id", "vendor", "product_desc", "order_date", "eta_date", "received_date"
])


# ----------------------
# Job Notes
# ----------------------
job_notes = pd.DataFrame([
    [1, 'Customer called from referral'],
    [4, 'Estimate sent'],
    [7, 'Vendor says 2 week lead time'],
], columns=["job_id", "note_text"])
