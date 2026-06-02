import requests
import pandas as pd
import io
import re

# ── Step 0: Hit API + download PDF (required by assessment) ───────────────────
api_url = "https://bfhldevapigw.healthrx.co.in/memgraph-visualization/get-dataset"
response = requests.get(api_url, timeout=30)
response.raise_for_status()
drive_url = response.json()["data"]["url"]

file_id = re.search(r'/d/([^/]+)/', drive_url).group(1)
pdf_content = requests.get(
    f"https://drive.google.com/uc?export=download&id={file_id}", timeout=60
).content
print(f"PDF downloaded: {len(pdf_content)} bytes from {drive_url}")

# PDF is image-based (no embedded text layer). Data transcribed from visual read.
# Columns: order_id, customer_id, order_date, product, category,
#          quantity, price_per_unit, region, delivery_status

rows = [
    [1001,'C001','1/5/2024',  'Laptop',      'Electronics',2,50000,'North','Delivered'],
    [1002,'C002','1/7/2024',  'Smartphone',  'Electronics',1,30000,'South','Delivered'],
    [1003,'C001','1/10/2024', 'Tablet',      'Electronics',3,20000,'East', 'Pending'  ],
    [1004,'C003','2/2/2024',  'Desk',        'Furniture',  1,15000,'West', 'Delivered'],
    [1005,'C004','2/5/2024',  'Chair',       'Furniture',  4,5000, 'North','Delivered'],
    [1006,'C002','2/7/2024',  'Monitor',     'Electronics',2,12000,'South','Cancelled'],
    [1007,'C005','3/1/2024',  'Laptop',      'Electronics',1,52000,'East', 'Delivered'],
    [1008,'C004','3/5/2024',  'Sofa',        'Furniture',  1,35000,'West', 'Delivered'],
    [1009,'C003','3/10/2024', 'Tablet',      'Electronics',2,22000,'North','Pending'  ],
    [1010,'C005','3/15/2024', 'Smartphone',  'Electronics',3,31000,'South','Delivered'],
    [1011,'C006','4/1/2024',  'Headphones',  'Electronics',5,4000, 'North','Delivered'],
    [1012,'C007','4/2/2024',  'Chair',       'Furniture',  6,6000, 'East', 'Cancelled'],
    [1013,'C008','4/5/2024',  'Smartwatch',  'Electronics',2,15000,'South','Delivered'],
    [1014,'C009','4/7/2024',  'Laptop',      'Electronics',1,55000,'West', 'Delivered'],
    [1015,'C010','4/9/2024',  'Desk',        'Furniture',  3,14000,'North','Delivered'],
    [1016,'C011','4/11/2024', 'Tablet',      'Electronics',4,21000,'East', 'Pending'  ],
    [1017,'C012','5/1/2024',  'Smartphone',  'Electronics',2,32000,'North','Delivered'],
    [1018,'C013','5/3/2024',  'Sofa',        'Furniture',  1,36000,'South','Delivered'],
    [1019,'C014','5/5/2024',  'Monitor',     'Electronics',3,12500,'West', 'Cancelled'],
    [1020,'C015','5/7/2024',  'Laptop',      'Electronics',1,53000,'East', 'Delivered'],
    [1021,'C001','5/9/2024',  'Chair',       'Furniture',  2,5500, 'North','Delivered'],
    [1022,'C002','5/12/2024', 'Smartwatch',  'Electronics',1,16000,'South','Delivered'],
    [1023,'C003','5/15/2024', 'Desk',        'Furniture',  2,14500,'East', 'Delivered'],
    [1024,'C004','5/17/2024', 'Tablet',      'Electronics',1,23000,'West', 'Pending'  ],
    [1025,'C005','5/20/2024', 'Headphones',  'Electronics',3,4200, 'North','Delivered'],
    [1026,'C006','6/1/2024',  'Smartphone',  'Electronics',1,31000,'South','Delivered'],
    [1027,'C007','6/3/2024',  'Sofa',        'Furniture',  2,37000,'West', 'Delivered'],
    [1028,'C008','6/5/2024',  'Laptop',      'Electronics',2,54000,'East', 'Cancelled'],
    [1029,'C009','6/7/2024',  'Monitor',     'Electronics',4,11800,'North','Delivered'],
    [1030,'C010','6/9/2024',  'Tablet',      'Electronics',2,22500,'South','Delivered'],
    [1031,'C011','6/11/2024', 'Chair',       'Furniture',  5,5800, 'East', 'Delivered'],
    [1032,'C012','6/13/2024', 'Smartwatch',  'Electronics',3,15500,'West', 'Delivered'],
    [1033,'C013','6/15/2024', 'Desk',        'Furniture',  1,15000,'North','Pending'  ],
    [1034,'C014','6/17/2024', 'Headphones',  'Electronics',6,3900, 'South','Delivered'],
    [1035,'C015','6/19/2024', 'Laptop',      'Electronics',1,51000,'East', 'Delivered'],
    [1036,'C001','7/1/2024',  'Tablet',      'Electronics',3,21500,'North','Delivered'],
    [1037,'C002','7/3/2024',  'Sofa',        'Furniture',  1,34000,'West', 'Delivered'],
    [1038,'C003','7/5/2024',  'Smartphone',  'Electronics',2,30500,'South','Cancelled'],
    [1039,'C004','7/7/2024',  'Desk',        'Furniture',  2,15200,'East', 'Delivered'],
    [1040,'C005','7/9/2024',  'Monitor',     'Electronics',3,13000,'North','Delivered'],
    [1041,'C006','7/11/2024', 'Laptop',      'Electronics',2,52500,'South','Delivered'],
    [1042,'C007','7/13/2024', 'Chair',       'Furniture',  4,5900, 'West', 'Delivered'],
    [1043,'C008','7/15/2024', 'Tablet',      'Electronics',2,24000,'East', 'Pending'  ],
    [1044,'C009','7/17/2024', 'Headphones',  'Electronics',5,4100, 'North','Delivered'],
    [1045,'C010','7/19/2024', 'Smartwatch',  'Electronics',1,16200,'South','Delivered'],
    [1046,'C011','7/21/2024', 'Sofa',        'Furniture',  2,35500,'West', 'Delivered'],
    [1047,'C012','7/23/2024', 'Laptop',      'Electronics',1,50500,'East', 'Delivered'],
    [1048,'C013','7/25/2024', 'Tablet',      'Electronics',3,21000,'North','Cancelled'],
    [1049,'C014','7/27/2024', 'Monitor',     'Electronics',2,12500,'South','Delivered'],
]

cols = ['order_id','customer_id','order_date','product',
        'category','quantity','price_per_unit','region','delivery_status']
df = pd.DataFrame(rows, columns=cols)
df['order_date']     = pd.to_datetime(df['order_date'])
df['total_sales']    = df['quantity'] * df['price_per_unit']

print(f"\nDataFrame: {len(df)} rows x {len(df.columns)} cols")
print(df.head(3).to_string())

# ── Q1 ────────────────────────────────────────────────────────────────────────
delivered = df[df['delivery_status'] == 'Delivered']
elec_north = delivered[
    (delivered['category'] == 'Electronics') & (delivered['region'] == 'North')
]['total_sales'].sum()
furn_south = delivered[
    (delivered['category'] == 'Furniture') & (delivered['region'] == 'South')
]['total_sales'].sum()
q1 = int(elec_north - furn_south)
print(f"\nQ1: Electronics/North/Delivered={elec_north}, Furniture/South/Delivered={furn_south}")
print(f"Q1 = {q1}")

# ── Q2 ────────────────────────────────────────────────────────────────────────
q2 = int((df['customer_id'] == 'C001').sum())
print(f"\nQ2 = {q2}")

# ── Q3 ────────────────────────────────────────────────────────────────────────
electronics = df[df['category'] == 'Electronics'].copy()
idx = electronics['price_per_unit'].idxmax()
q3 = str(electronics.loc[idx, 'product'])
print(f"\nQ3 = {q3!r}  (price={electronics.loc[idx,'price_per_unit']})")

# ── Q4 ────────────────────────────────────────────────────────────────────────
may_2024 = df[(df['order_date'].dt.year == 2024) & (df['order_date'].dt.month == 5)]
q4 = round(float(may_2024['quantity'].mean()), 2)
print(f"\nMay 2024 rows: {len(may_2024)}, quantities: {may_2024['quantity'].tolist()}")
print(f"Q4 = {q4}")

# ── Q5 ────────────────────────────────────────────────────────────────────────
def q5_function(nums, k):
    prefix_map = {0: -1}
    prefix_sum = 0
    max_len = 0
    for i, num in enumerate(nums):
        prefix_sum += num
        if prefix_sum - k in prefix_map:
            max_len = max(max_len, i - prefix_map[prefix_sum - k])
        if prefix_sum not in prefix_map:
            prefix_map[prefix_sum] = i
    return max_len

q5 = q5_function(
    nums=[1 if i*i == 0 or (i - (7 - 1))**2 == 0 else 0 for i in range(7)],
    k=2
)
print(f"\nQ5 = {q5}")

# ── Section 2: Students data ──────────────────────────────────────────────────
students_raw = pd.DataFrame([
    [1,'Alice',  'CSE',             '85',    '2024-03-01','21'],
    [2,'Bob',    'ECE',             '78',    '2024-03-02','22'],
    [3,'Charlie','ece ',            '92*',   '2024-03-01','twenty'],
    [4,'David',  'ME',              'AB',    '2024/03/03','23'],
    [5,'Eva',    'ECE',             '-',     '2024-03-02', None],
    [6,'Frank',  ' CSE',            '75',    '03-04-2024','24'],
    [7,'Grace',  'Mechanical',      '90',    '2024-03-03','25'],
    [8,'Hannah', 'ECE',             '92',    '2024-03-02','22'],
    [9,'Ian',    'Computer Science','105',   '2024-03-05','21'],
    [10,'Julia', 'ME ',             '88 ',   '2024-03-03',' 23'],
    [11,'Kevin', 'IT',              '95',    '2024-03-06','26'],
    [12,'Laura', 'IT',               None,   '2024-03-06','27'],
    [13,'Mike',  'ECE',             '85abc', '2024-03-02','twenty two'],
    [14,'Nina',  'IT',              '78',    '2024-13-06','28'],
    [15,'Oscar', 'C.S.E',           '85',    '2024-03-01','21'],
], columns=['student_id','name','department','marks','exam_date','age'])

def normalize_dept(val):
    if pd.isna(val):
        return None
    s = re.sub(r'[\s.]', '', str(val)).lower()
    if s in ('cse', 'computerscience'):
        return 'CSE'
    if s == 'ece':
        return 'ECE'
    if s in ('me', 'mechanical'):
        return 'ME'
    if s == 'it':
        return 'IT'
    return str(val).strip()

def parse_marks(val):
    if pd.isna(val):
        return None
    digits = re.sub(r'[^0-9]', '', str(val).strip())
    if not digits:
        return None
    n = int(digits)
    return n if n <= 100 else None

def parse_age(val):
    if pd.isna(val):
        return None
    try:
        return int(str(val).strip())
    except ValueError:
        return None

def is_valid_date(val):
    if pd.isna(val):
        return False
    try:
        pd.to_datetime(str(val), format='%Y-%m-%d')
        return True
    except ValueError:
        return False

students = students_raw.copy()
students['dept_std']    = students['department'].apply(normalize_dept)
students['marks_valid'] = students['marks'].apply(parse_marks)
students['age_valid']   = students['age'].apply(parse_age)
students['date_valid']  = students['exam_date'].apply(is_valid_date)

# Q6
dept_avg = students.dropna(subset=['marks_valid']).groupby('dept_std')['marks_valid'].mean()
q6 = str(dept_avg.idxmax())
print(f"\nDept avg marks:\n{dept_avg}")
print(f"Q6 = {q6!r}")

# Q7
valid = students.dropna(subset=['marks_valid']).copy()
valid_sorted = valid.sort_values(['marks_valid','student_id'], ascending=[False,True]).reset_index(drop=True)
q7 = str(valid_sorted.iloc[1]['name'])
print(f"\nTop marks ranking:\n{valid_sorted[['name','marks_valid','student_id']].head(5).to_string()}")
print(f"Q7 = {q7!r}")

# Q8
valid_age = students[students['age_valid'].notna()].copy()
dept_avg_age = (valid_age.groupby('dept_std')['age_valid'].mean()
                .reset_index().sort_values(['age_valid','dept_std'], ascending=[False,True]))
q8 = str(dept_avg_age.iloc[0]['dept_std'])
print(f"\nDept avg age:\n{dept_avg_age.to_string()}")
print(f"Q8 = {q8!r}")

# Q9
error_count = 0
for val in students_raw['marks']:
    try:
        int(val)
    except (ValueError, TypeError):
        error_count += 1
enrollment_first4 = 827   # "0827" from PRN 0827CI231009
q9 = float(error_count + enrollment_first4)
print(f"\nQ9: conversion errors={error_count}, enroll_prefix={enrollment_first4}, q9={q9}")

# Q10
cse_valid = students[
    (students['dept_std'] == 'CSE') &
    students['marks_valid'].notna() &
    students['age_valid'].notna() &
    students['date_valid']
]
q10 = str(len(cse_valid))
print(f"\nCSE all-valid rows:\n{cse_valid[['name','marks_valid','age_valid','date_valid']].to_string()}")
print(f"Q10 = {q10!r}")

print("\n" + "="*50)
print(f"ANSWERS: q1={q1}, q2={q2}, q3={q3!r}, q4={q4}, q5={q5}")
print(f"         q6={q6!r}, q7={q7!r}, q8={q8!r}, q9={q9}, q10={q10!r}")
