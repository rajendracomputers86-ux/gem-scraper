
import os
import requests

GEM_URL = "https://fulfilment.gem.gov.in/dashboard/WidgetControllerServlet"
GAS_WEBAPP_URL = "https://script.google.com/macros/s/AKfycbzRkkQODqLyCz1HdsJrLCxLbuzIjaC9DwCrbaHuE-0cNC5hMhIqPvbUWd8qtYtpNhWa/exec"

cookie_header = os.environ.get("GEM_COOKIE", "")
cf_token = os.environ.get("GEM_CF", "c0bf54ef-c71c-4c50-9fb8-4bb511d913db")

if not cookie_header:
    raise RuntimeError("Missing GEM_COOKIE environment variable")

headers = {
    "Accept": "application/json, text/javascript",
    "Accept-Language": "en-US,en-IN;q=0.9,en;q=0.8,hi-IN;q=0.7,hi;q=0.6",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Cookie": cookie_header,
    "Origin": "https://fulfilment.gem.gov.in",
    "Referer": "https://fulfilment.gem.gov.in/dashboard/home",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36",
    "X-Requested-With": "XMLHttpRequest",
}

payload = (
    "INPUT_ACTION=INIT_DATA_ACTION&INPUT_FUNCTION_CODE=VSBLTY&INPUT_SUB_PRODUCT=CUSER"
    "&INPUT_PRODUCT=CUSER&PAGE_CODE_TYPE=VDF_CODE&PRODUCT_NAME=CUSER"
    "&VIEW_ID=PRODUCT_PURCHASE_ORDER_SUM_VW&WIDGET_ID=PRODUCT_PURCHASE_ORDER_SUM_APP"
    "&WORKSPACE_ID=&__LISTVIEW_REQUEST=Y&forceCallbacks=true"
    "&PRODUCT_ID=5116877-41394822484&dir=&sort=ALL&limit=10&start=0"
    f"&_cf={cf_token}"
    "&GEO_LOCATION=%7B%22latitude%22%3A%22%22%2C%22longitude%22%3A%22%22%7D&LOGINMODE=USER"
)

gem_res = requests.post(GEM_URL, headers=headers, data=payload, timeout=30)
print("GeM Status:", gem_res.status_code)
gem_res.raise_for_status()
gem_json = gem_res.json()

sheet_res = requests.post(GAS_WEBAPP_URL, json=gem_json, timeout=30)
print("Sheet Status:", sheet_res.status_code)
print("Sheet Response:", sheet_res.text)
