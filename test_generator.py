# test_generator.py
import pytest
import os
import shutil
import xml.etree.ElementTree as ET
import re
import xml_generator as xg

# This is a "fixture": code that runs before each test function
@pytest.fixture
def clean_output_dir(request):
    """Clears the output directory for a clean test run."""
    output_dir = xg.OUTPUT_DIR
    if os.path.exists(output_dir):
        shutil.rmtree(output_dir)
    os.makedirs(output_dir)

# --- Helper Functions ---

def get_xml_root(generator_func):
    """Helper to generate an XML file and return its parsed root element."""
    filepath = generator_func()
    assert os.path.exists(filepath), f"File was not created: {filepath}"
    try:
        tree = ET.parse(filepath)
        return tree.getroot()
    except ET.ParseError as e:
        pytest.fail(f"XML parsing failed for {filepath}: {e}")

def is_valid_uid(uid_string):
    """Checks if a string matches the UID format."""
    pattern = re.compile(r"^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$")
    return bool(pattern.match(uid_string))

def is_valid_datetime_utc(datetime_string):
    """Checks if a string matches the yyyy-mm-ddThh:mm:ssZ format."""
    pattern = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
    return bool(pattern.match(datetime_string))

def is_valid_monetary_amount(amount_string):
    """Checks if a string is a valid monetary amount (e.g., '123.45' or '-50.00')."""
    pattern = re.compile(r"^-?\d+\.\d{2}$")
    return bool(pattern.match(amount_string))


# --- Comprehensive Tests for Each WOK File ---

def test_generate_wok_operator(clean_output_dir):
    """Tests WOK_Operator for structure and data content."""
    root = get_xml_root(xg.generate_wok_operator)
    record = root[0]
    
    assert record.tag == f"WOK_Operator_{xg.VERSION}"
    assert is_valid_uid(record.findtext("Record_ID"))
    
    date_str = record.findtext("Concerned_Date")
    assert re.match(r"^\d{4}-\d{2}-\d{2}$", date_str), "Concerned_Date format is invalid"
    
    subtotal_str = record.findtext("Totals/Subtotal_Previous_Day")
    assert is_valid_monetary_amount(subtotal_str), "Subtotal_Previous_Day is not a valid monetary amount"

def test_generate_wok_player_profile(clean_output_dir):
    """Tests WOK_Player_Profile for structure and data content."""
    root = get_xml_root(xg.generate_wok_player_profile)
    record = root[0]

    assert record.tag == f"WOK_Player_Profile_{xg.VERSION}"
    assert is_valid_uid(record.findtext("Record_ID"))
    
    status = record.findtext("Player_Profile_Status")
    allowed_statuses = [
        'ACTIVE', 'TRIAL', 'SUSPENDED', 'SUSPENDED_DEATH', 'BLOCKED',
        'SELF_EXCLUDED_TEMP', 'SELF_EXCLUDED_INDEF', 'OTHER'
    ]
    assert status in allowed_statuses, f"Player_Profile_Status '{status}' is not allowed"
    
    eod_balance = record.findtext("Player_Profile_EOD_Balance")
    assert is_valid_monetary_amount(eod_balance)

def test_generate_wok_player_flags(clean_output_dir):
    """Tests WOK_Player_Flags for structure and data content."""
    root = get_xml_root(xg.generate_wok_player_flags)
    record = root[0]
    
    assert record.tag == f"WOK_Player_Flags_{xg.VERSION}"
    assert is_valid_uid(record.findtext("Record_ID"))
    assert is_valid_datetime_utc(record.findtext("Flag_RG_Class/RG_Class_Datetime"))

def test_generate_wok_player_account_transaction(clean_output_dir):
    """Tests WOK_Player_Account_Transaction for structure and data content."""
    root = get_xml_root(xg.generate_wok_player_account_transaction)
    record = root[0]
    
    assert record.tag == f"WOK_Player_Account_Transaction_{xg.VERSION}"
    assert is_valid_uid(record.findtext("Transaction_ID"))
    assert is_valid_monetary_amount(record.findtext("Transaction_Amount"))
    
    tx_type = record.findtext("Transaction_Type")
    allowed_types = [
        'DEPOSIT', 'WITHDRAWAL', 'WINNING', 'BONUS', 'STAKE', 'CASH_OUT',
        'VOID_BET', 'VOID_STAKE', 'BONUS_CANCELLED', 'BONUS_EXPIRED',
        'RESETTLEMENT', 'OTHER'
    ]
    assert tx_type in allowed_types

def test_generate_wok_net_deposit_threshold(clean_output_dir):
    """Tests WOK_Net_Deposit_Threshold for structure and data content."""
    root = get_xml_root(xg.generate_wok_net_deposit_threshold)
    record = root[0]
    
    assert record.tag == f"WOK_Net_Deposit_Threshold_{xg.VERSION}"
    assert is_valid_datetime_utc(record.findtext("Net_Deposit_Threshold_Datetime"))
    assert is_valid_monetary_amount(record.findtext("Net_Deposit_Threshold_Value"))

def test_generate_wok_player_limits(clean_output_dir):
    """Tests WOK_Player_Limits for structure and data content."""
    root = get_xml_root(xg.generate_wok_player_limits)
    record = root[0]
    
    assert record.tag == f"WOK_Player_Limits_{xg.VERSION}"
    assert record.find("Limit_Deposit") is not None
    assert is_valid_datetime_utc(record.findtext("Limit_Deposit/Deposit_Start_Datetime"))
    
    time_window = record.findtext("Limit_Deposit/Deposit_Time_Window")
    assert time_window in ['DAY', 'WEEK', 'MONTH', 'OTHER']

def test_generate_wok_intervention(clean_output_dir):
    """Tests WOK_Intervention for structure and data content."""
    root = get_xml_root(xg.generate_wok_intervention)
    record = root[0]
    
    assert record.tag == f"WOK_Intervention_{xg.VERSION}"
    assert is_valid_uid(record.findtext("Intervention_ID"))
    
    intervention_type = record.findtext("Intervention_Type")
    assert intervention_type in [
        'CONVERSATION_V_INFORM', 'CONVERSATION_T_ANNOUNCE', 'SET_FLAG',
        'SET_LIMIT', 'EXCLUDE', 'INVESTIGATION_FINANCIAL_CONSEQUENCE', 'OTHER'
    ]

def test_generate_wok_game(clean_output_dir):
    """Tests WOK_Game for structure and data content."""
    root = get_xml_root(xg.generate_wok_game)
    record = root[0]
    
    assert record.tag == f"WOK_Game_{xg.VERSION}"
    assert is_valid_uid(record.findtext("Game_ID"))
    assert is_valid_datetime_utc(record.findtext("Game_Datetime_Active"))
    
    game_type = record.findtext("Game_Type")
    assert game_type in ['SLOTS', 'CASINO', 'BINGO', 'VIRTUAL_SPORTS', 'OTHER']

def test_generate_wok_game_session(clean_output_dir):
    """Tests WOK_Game_Session for structure and data content."""
    root = get_xml_root(xg.generate_wok_game_session)
    record = root[0]
    
    assert record.tag == f"WOK_Game_Session_{xg.VERSION}"
    assert is_valid_uid(record.findtext("Game_Session_ID"))
    assert is_valid_datetime_utc(record.findtext("Game_Session_Start_Datetime"))
    assert is_valid_datetime_utc(record.findtext("Game_Session_End_Datetime"))
    assert int(record.findtext("Game_Session_Rounds")) >= 0

def test_generate_wok_bet(clean_output_dir):
    """Tests WOK_Bet for structure and data content."""
    root = get_xml_root(xg.generate_wok_bet)
    record = root[0]
    
    assert record.tag == f"WOK_Bet_{xg.VERSION}"
    assert is_valid_uid(record.findtext("Bet_ID"))
    assert is_valid_monetary_amount(record.findtext("Bet_Total_Stake"))
    
    bet_status = record.findtext("Bet_Status")
    assert bet_status in ['BET_PLACED', 'BET_UPDATED', 'BET_SETTLED', 'BET_CANCELLED', 'OTHER']
    
    part_live = record.findtext("Bet_Parts/Part/Part_Live")
    assert part_live in ['true', 'false']

def test_generate_wok_complaint(clean_output_dir):
    """Tests WOK_Complaint for structure and data content."""
    root = get_xml_root(xg.generate_wok_complaint)
    record = root[0]
    
    assert record.tag == f"WOK_Complaint_{xg.VERSION}"
    assert is_valid_uid(record.findtext("Complaint_ID"))
    assert is_valid_datetime_utc(record.findtext("Complaint_Datetime"))