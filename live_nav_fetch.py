import requests
import pandas as pd

url = "https://api.mfapi.in/mf/125497"

response = requests.get(url)

data = response.json()

nav_df = pd.DataFrame(data['data'])

nav_df.to_csv(
    "data/HDFC_Top100_NAV.csv",
    index=False
)

print("Saved Successfully")



import requests
import pandas as pd

schemes = {
    "SBI_Bluechip":119551,
    "ICICI_Bluechip":120503,
    "Nippon_Large_Cap":118632,
    "Axis_Bluechip":119092,
    "Kotak_Bluechip":120841
}

for name, code in schemes.items():

    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url)

    data = response.json()

    df = pd.DataFrame(data['data'])

    df.to_csv(
        f"data/{name}.csv",
        index=False
    )

    print(f"{name} Saved")



    import pandas as pd

fund_master = pd.read_csv(
    "data/fund_master.csv"
)

print(
fund_master['fund_house'].unique()
)

print(
fund_master['category'].unique()
)

print(
fund_master['subcategory'].unique()
)

print(
fund_master['risk_grade'].unique()
)


fund_master_codes = set(
    fund_master['scheme_code']
)

nav_codes = set(
    nav_history['scheme_code']
)

missing = fund_master_codes - nav_codes

print(
"Missing Codes:",
len(missing)
)