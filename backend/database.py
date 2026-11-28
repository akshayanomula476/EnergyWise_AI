
import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

if not url or not key:
    raise ValueError("Supabase URL or Secret Key is missing in .env")

supabase = create_client(url, key)


def save_record(appliance, units, rate, bill):
    response = supabase.table("energy_records").insert({
        "appliance": appliance,
        "units": units,
        "rate": rate,
        "bill": bill
    }).execute()

    return response


def get_records():
    response = supabase.table("energy_records") \
        .select("*") \
        .order("created_at", desc=True) \
        .execute()

    return response.data
