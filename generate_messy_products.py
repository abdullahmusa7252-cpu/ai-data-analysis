import pandas as pd
import random
import numpy as np
from datetime import datetime, timedelta

# Number of products
num_products = random.randint(3000, 3500)  # Random between 3000 and 3500

# Define product base types and their variations
product_families = {
    "Milk": ["Milk", "Low-Fat Milk", "Regular Milk", "Skim Milk", "Full-Fat Milk", "Organic Milk", "Lactose-Free Milk", "Chocolate Milk", "Strawberry Milk", "Almond Milk", "Soy Milk", "Oat Milk"],
    "Cheese": ["Cheddar Cheese", "Mozzarella Cheese", "Parmesan Cheese", "Cream Cheese", "Goat Cheese", "Blue Cheese", "Swiss Cheese", "Provolone", "Gouda", "Brie"],
    "Yogurt": ["Greek Yogurt", "Plain Yogurt", "Strawberry Yogurt", "Vanilla Yogurt", "Blueberry Yogurt", "Probiotic Yogurt", "Low-Fat Yogurt", "Non-Dairy Yogurt"],
    "Butter": ["Salted Butter", "Unsalted Butter", "Clarified Butter", "Whipped Butter", "European Butter", "Plant-Based Butter"],
    "Cream": ["Heavy Cream", "Light Cream", "Whipped Cream", "Sour Cream", "Half-and-Half"],
    "Ice Cream": ["Vanilla Ice Cream", "Chocolate Ice Cream", "Strawberry Ice Cream", "Mint Chip", "Cookie Dough", "Rocky Road", "Pistachio", "Coffee", "Caramel Swirl"]
}

# Flatten product names with duplication for messiness
all_products = []
for family, variants in product_families.items():
    for variant in variants:
        # Each variant appears multiple times with slight modifications (messy)
        for _ in range(random.randint(15, 40)):
            # Add extra suffixes / prefixes to mimic messy data
            suffix = random.choice(["", " (Organic)", " (Reduced Fat)", " (Family Size)", " (Single Serve)", " (Bulk)", " (Imported)", " (Local)", " (Sale Item)", " (Discontinued)", " (New Formula)", " (Limited Edition)", " (Expired Stock)"])
            product_name = f"{variant}{suffix}"
            all_products.append(product_name)

# Ensure we have at least num_products
if len(all_products) < num_products:
    # Duplicate existing products with small changes to reach the required count
    while len(all_products) < num_products:
        original = random.choice(all_products)
        modified = original + random.choice(["", " (Copy)", " (Overstock)", " (Clearance)", " (Returned)", " (Damaged Packaging)"])
        all_products.append(modified)

# Trim to exact number
random.shuffle(all_products)
all_products = all_products[:num_products]

# Define company names (messy: some with misspellings, extra spaces)
company_names = [
    "Nestlé", "PepsiCo", "Coca-Cola", "Unilever", "Kraft Heinz", "Danone", "General Mills", "Kellogg's",
    "Mars Inc.", "Mondelez", "Conagra", "Hormel", "Smithfield", "Tyson Foods", "Amul", "Dairy Farmers",
    "Land O'Lakes", "Organic Valley", "Horizon Organic", "Stonyfield", "Chobani", "Fage", "Yoplait",
    "Blue Diamond", "Silk", "So Delicious", "Ben & Jerry's", "Haagen-Dazs", "Breyers", "Tillamook"
]
# Add some messy variations
company_names += [c + " " + random.choice(["Inc.", "Ltd.", "Corp.", "Co.", "LLC", "(USA)", "(EU)"]) for c in company_names[:10]]
company_names += [c.lower() for c in company_names[:5]]
company_names += [c.upper() for c in company_names[:5]]

# Date range for arrival and last dates
end_date = datetime.now()
start_date = end_date - timedelta(days=730)  # 2 years

data = []
for _ in range(num_products):
    # Random arrival date (within last 2 years)
    arrival_days = random.randint(0, 730)
    arrival_date = start_date + timedelta(days=arrival_days)
    arrival_str = arrival_date.strftime("%Y-%m-%d")
    
    # Random last sale date (could be before, after, or None)
    if random.random() < 0.85:
        last_sale_days = random.randint(0, 730)
        last_sale_date = start_date + timedelta(days=last_sale_days)
        last_sale_str = last_sale_date.strftime("%Y-%m-%d")
    else:
        last_sale_str = ""  # missing value
    
    # Expiry status: derived from arrival date (e.g., expired if arrival > 1 year ago)
    days_since_arrival = (end_date - arrival_date).days
    expired = "Yes" if days_since_arrival > 365 else random.choice(["Yes", "No", "Unknown", ""])  # messy
    
    # Number of sales (units sold) – random with some outliers
    sales_units = random.randint(0, 5000)
    sales_units = sales_units if random.random() > 0.02 else sales_units * random.randint(10, 100)  # occasional huge number
    
    # Product number (random alphanumeric, messy)
    prod_num = f"PRD-{random.randint(10000,99999)}-{random.choice(['A','B','C','D',''])}{random.choice(['X','Y','Z',''])}"
    
    # Keyword number (random digits)
    keyword_num = f"KW{random.randint(1000,9999)}"
    
    # Additional messy columns: batch number, shelf location, inventory status
    batch_num = f"BATCH-{random.choice(['A','B','C','D','E'])}{random.randint(1,999)}"
    shelf_location = random.choice(["Aisle 1", "Aisle 2", "Backroom", "Cold Storage", "Freezer", "Warehouse A", "Warehouse B", "", "Unknown"])
    inventory_status = random.choice(["In Stock", "Low Stock", "Out of Stock", "Discontinued", "On Order", "Backordered", "Pending", ""])
    
    data.append({
        "Product Name": all_products[_],
        "Product Type": random.choice(list(product_families.keys())),  # main category
        "Company": random.choice(company_names),
        "Arrival Date": arrival_str,
        "Last Sale Date": last_sale_str,
        "Expired": expired,
        "Units Sold": sales_units,
        "Product Number": prod_num,
        "Keyword Number": keyword_num,
        "Batch Number": batch_num,
        "Shelf Location": shelf_location,
        "Inventory Status": inventory_status,
        "Price": round(random.uniform(1.99, 49.99), 2),
        "Stock Quantity": random.randint(0, 2000)
    })

# Convert to DataFrame and shuffle rows for messiness
df = pd.DataFrame(data)
df = df.sample(frac=1).reset_index(drop=True)

# Save to sales_data.csv (overwrite)
df.to_csv("sales_data.csv", index=False)
print(f"Generated {len(df)} rows.")
print("Saved to sales_data.csv")
print("\nFirst 5 rows preview:")
print(df.head())
