# data_generator.py
import random
import uuid
from datetime import datetime, timezone, timedelta
import string

# --- Custom Data Type Generators based on Chapter 15 ---

def generate_uid():
    """Generates a UID in the format [8]-[4]-[4]-[4]-[12] using a-z and 0-9."""
    return str(uuid.uuid4())

def generate_datetime_utc():
    """Generates a datetime string in yyyy-mm-ddThh:mm:ssZ format."""
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    
def generate_past_datetime_utc(days_ago=365):
    """Generates a past datetime string."""
    past_date = datetime.now(timezone.utc) - timedelta(days=random.randint(1, days_ago))
    return past_date.strftime('%Y-%m-%dT%H:%M:%SZ')

def generate_date():
    """Generates a date string in yyyy-mm-dd format."""
    return (datetime.now(timezone.utc) - timedelta(days=random.randint(365*18, 365*60))).strftime('%Y-%m-%d')


def generate_monetary_amount(positive_only=False):
    """Generates a monetary amount as a string with 2 decimal places."""
    amount = random.uniform(1.00, 5000.00)
    if not positive_only and random.choice([True, False]):
        return f"-{amount:.2f}"
    return f"{amount:.2f}"

def generate_int():
    """Generates a random 32-bit integer."""
    return random.randint(-2147483647, 2147483647)

def generate_boolean_string():
    """Generates 'true' or 'false' as a string."""
    return str(random.choice([True, False])).lower()

def generate_float():
    """Generates a float for durations, e.g., 1.55 for 93 minutes."""
    return round(random.uniform(0.5, 8.0), 2)

def generate_string(length_type='medium'):
    """Generates a random string of a specified max length."""
    lengths = {'short': 32, 'medium': 256, 'long': 1024}
    max_len = lengths.get(length_type, 256)
    size = random.randint(10, max_len)
    chars = string.ascii_letters + string.digits + ' '
    return ''.join(random.choices(chars, k=size))

# --- Enumeration Generators ---

def get_player_status():
    return random.choice([
        'ACTIVE', 'TRIAL', 'SUSPENDED', 'SUSPENDED_DEATH', 'BLOCKED', 
        'SELF_EXCLUDED_TEMP', 'SELF_EXCLUDED_INDEF', 'OTHER'
    ])

def get_rg_class_value():
    return random.choice(['Young_Adult', 'NO_RISK_ASSIGNED', 'RISK_LEVEL_1', 'RISK_LEVEL_2'])
    
def get_transaction_type():
    return random.choice([
        'DEPOSIT', 'WITHDRAWAL', 'WINNING', 'BONUS', 'STAKE', 'CASH_OUT',
        'VOID_BET', 'VOID_STAKE', 'BONUS_CANCELLED', 'BONUS_EXPIRED',
        'RESETTLEMENT', 'OTHER'
    ])

def get_transaction_status():
    return random.choice(['SUCCESSFUL', 'UNSUCCESSFUL'])

def get_time_window():
    return random.choice(['DAY', 'WEEK', 'MONTH', 'OTHER'])

def get_intervention_type():
    return random.choice([
        'CONVERSATION_V_INFORM', 'CONVERSATION_T_ANNOUNCE', 'SET_FLAG',
        'SET_LIMIT', 'EXCLUDE', 'INVESTIGATION_FINANCIAL_CONSEQUENCE', 'OTHER'
    ])
    
def get_intervention_cause():
    return random.choice([
        'FRAUD', 'SOCIAL', 'PROBLEM_GAMBLING', 'NET_DEPOSIT_THRESHOLD', 
        'HIGH_DEPOSIT_LIMIT', 'OTHER'
    ])

def get_game_type():
    return random.choice(['SLOTS', 'CASINO', 'BINGO', 'VIRTUAL_SPORTS', 'OTHER'])

def get_bet_type():
    return random.choice(['SINGLE', 'COMBINED', 'XY', 'OTHER'])

def get_bet_status():
    return random.choice(['BET_PLACED', 'BET_UPDATED', 'BET_SETTLED', 'BET_CANCELLED', 'OTHER'])

def get_prognosis_result_type():
    return random.choice(['MATCH ODDS', 'TOTAL GOALS', 'OTHER'])