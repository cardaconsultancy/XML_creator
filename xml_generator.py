# xml_generator.py
from datetime import datetime
import xml.etree.ElementTree as ET
from xml.dom import minidom
import random 
import os
import data_generator as dg

# --- Configuration ---
OPERATOR_ID = "Ksa.007"
DATA_SAFE_ID = "CDB_01"
OUTPUT_DIR = "generated_xml"
VERSION = "v1.11"

# --- Helper Functions ---
def create_xml_root():
    """Creates the root element for any XML file."""
    return ET.Element("Root")

def add_key_fields(parent_element):
    """Adds the 4 mandatory key fields to a record."""
    ET.SubElement(parent_element, "Record_ID").text = dg.generate_uid()
    ET.SubElement(parent_element, "Extraction_Date").text = dg.generate_datetime_utc()
    ET.SubElement(parent_element, "Operator_ID").text = OPERATOR_ID
    ET.SubElement(parent_element, "Data_Safe_ID").text = DATA_SAFE_ID

def save_xml(root, filename_prefix):
    """Formats and saves the XML tree to a file."""
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
    
    # Prettify the XML
    rough_string = ET.tostring(root, 'utf-8')
    reparsed = minidom.parseString(rough_string)
    pretty_xml_string = reparsed.toprettyxml(indent="  ")

    # Create filename
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    # Simplified counter for example purposes
    counter = str(random.randint(1, 99999)).zfill(10)
    filename = f"{filename_prefix}_{VERSION}-{counter}-{timestamp}.xml"
    
    filepath = os.path.join(OUTPUT_DIR, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(pretty_xml_string)
    print(f"Generated: {filepath}")
    return filepath

# --- WOK XML Generators ---

def generate_wok_operator():
    root = create_xml_root()
    record = ET.SubElement(root, f"WOK_Operator_{VERSION}")
    add_key_fields(record)
    ET.SubElement(record, "Concerned_Date").text = dg.generate_date()
    totals = ET.SubElement(record, "Totals")
    ET.SubElement(totals, "Subtotal_Previous_Day").text = dg.generate_monetary_amount()
    ET.SubElement(totals, "Subtotal_Previous365Days").text = dg.generate_monetary_amount()
    return save_xml(root, "WOK_Operator")

def generate_wok_player_profile():
    root = create_xml_root()
    record = ET.SubElement(root, f"WOK_Player_Profile_{VERSION}")
    add_key_fields(record)
    ET.SubElement(record, "Player_Profile_ID").text = dg.generate_string('medium')
    ET.SubElement(record, "Player_Profile_Registration_Datetime").text = dg.generate_past_datetime_utc()
    ET.SubElement(record, "Player_Profile_DOB").text = dg.generate_date()
    ET.SubElement(record, "Player_Profile_Modified").text = dg.generate_datetime_utc()
    ET.SubElement(record, "Player_Profile_Status").text = dg.get_player_status()
    ET.SubElement(record, "Player_Profile_EOD_Balance").text = dg.generate_monetary_amount()
    
    # Optional Bank Account
    if random.choice([True, False]):
        bank_acc = ET.SubElement(record, "Player_Profile_Bank_Account")
        ET.SubElement(bank_acc, "Bank_Account_ID").text = dg.generate_string('medium')
        ET.SubElement(bank_acc, "Bank_Account_Datetime").text = dg.generate_past_datetime_utc()
        ET.SubElement(bank_acc, "Bank_Account_Active").text = dg.generate_boolean_string()
        
    return save_xml(root, "WOK_Player_Profile")

def generate_wok_player_flags():
    root = create_xml_root()
    record = ET.SubElement(root, f"WOK_Player_Flags_{VERSION}")
    add_key_fields(record)
    ET.SubElement(record, "Player_Profile_ID").text = dg.generate_string('medium')
    rg_class = ET.SubElement(record, "Flag_RG_Class")
    ET.SubElement(rg_class, "RG_Class_Value").text = dg.get_rg_class_value()
    ET.SubElement(rg_class, "RG_Class_Datetime").text = dg.generate_datetime_utc()
    return save_xml(root, "WOK_Player_Flags")

def generate_wok_player_account_transaction():
    root = create_xml_root()
    record = ET.SubElement(root, f"WOK_Player_Account_Transaction_{VERSION}")
    add_key_fields(record)
    ET.SubElement(record, "Player_Profile_ID").text = dg.generate_string('medium')
    ET.SubElement(record, "Transaction_ID").text = dg.generate_uid()
    ET.SubElement(record, "Transaction_Datetime").text = dg.generate_datetime_utc()
    ET.SubElement(record, "Transaction_Amount").text = dg.generate_monetary_amount()
    ET.SubElement(record, "Transaction_Type").text = dg.get_transaction_type()
    ET.SubElement(record, "Transaction_Status").text = dg.get_transaction_status()
    return save_xml(root, "WOK_Player_Account_Transaction")

def generate_wok_net_deposit_threshold():
    root = create_xml_root()
    record = ET.SubElement(root, f"WOK_Net_Deposit_Threshold_{VERSION}")
    add_key_fields(record)
    ET.SubElement(record, "Player_Profile_ID").text = dg.generate_string('medium')
    ET.SubElement(record, "Net_Deposit_Threshold_Value").text = dg.generate_monetary_amount(positive_only=True)
    ET.SubElement(record, "Net_Deposit_Threshold_Datetime").text = dg.generate_datetime_utc()
    return save_xml(root, "WOK_Net_Deposit_Threshold")

def generate_wok_player_limits():
    root = create_xml_root()
    record = ET.SubElement(root, f"WOK_Player_Limits_{VERSION}")
    add_key_fields(record)
    ET.SubElement(record, "Player_Profile_ID").text = dg.generate_string('medium')
    
    # At least one limit must be present, here we add a deposit limit
    limit_deposit = ET.SubElement(record, "Limit_Deposit")
    ET.SubElement(limit_deposit, "Deposit_Request_Datetime").text = dg.generate_past_datetime_utc()
    ET.SubElement(limit_deposit, "Deposit_Start_Datetime").text = dg.generate_datetime_utc()
    ET.SubElement(limit_deposit, "Deposit_Amount").text = str(random.randint(50, 500))
    ET.SubElement(limit_deposit, "Deposit_Time_Window").text = dg.get_time_window()
    
    return save_xml(root, "WOK_Player_Limits")

def generate_wok_intervention():
    root = create_xml_root()
    record = ET.SubElement(root, f"WOK_Intervention_{VERSION}")
    add_key_fields(record)
    ET.SubElement(record, "Player_Profile_ID").text = dg.generate_string('medium')
    ET.SubElement(record, "Intervention_ID").text = dg.generate_uid()
    ET.SubElement(record, "Intervention_Begin_Datetime").text = dg.generate_datetime_utc()
    ET.SubElement(record, "Intervention_Type").text = dg.get_intervention_type()
    ET.SubElement(record, "Intervention_Cause").text = dg.get_intervention_cause()
    ET.SubElement(record, "Intervention_Owner").text = dg.generate_string('medium')
    return save_xml(root, "WOK_Intervention")

def generate_wok_game():
    root = create_xml_root()
    record = ET.SubElement(root, f"WOK_Game_{VERSION}")
    add_key_fields(record)
    ET.SubElement(record, "Game_ID").text = dg.generate_uid()
    ET.SubElement(record, "Game_Type").text = dg.get_game_type()
    ET.SubElement(record, "Game_Commercial_Name").text = dg.generate_string('medium')
    ET.SubElement(record, "Game_Datetime_Introduction").text = dg.generate_past_datetime_utc()
    ET.SubElement(record, "Game_Datetime_Active").text = dg.generate_datetime_utc()
    return save_xml(root, "WOK_Game")

def generate_wok_game_session():
    root = create_xml_root()
    record = ET.SubElement(root, f"WOK_Game_Session_{VERSION}")
    add_key_fields(record)
    ET.SubElement(record, "Game_ID").text = dg.generate_uid()
    ET.SubElement(record, "Game_Session_ID").text = dg.generate_uid()
    ET.SubElement(record, "Game_Session_Start_Datetime").text = dg.generate_past_datetime_utc(days_ago=1)
    ET.SubElement(record, "Game_Session_End_Datetime").text = dg.generate_datetime_utc()
    ET.SubElement(record, "Game_Session_Rounds").text = str(random.randint(1, 100))
    ET.SubElement(record, "Game_Session_Rounds_Won").text = str(random.randint(0, 50))
    
    game_txs = ET.SubElement(record, "Game_Transactions")
    game_tx = ET.SubElement(game_txs, "Game_Transaction")
    ET.SubElement(game_tx, "Transaction_ID").text = dg.generate_uid()
    ET.SubElement(game_tx, "Player_Profile_ID").text = dg.generate_string('medium')
    
    return save_xml(root, "WOK_Game_Session")

def generate_wok_bet():
    root = create_xml_root()
    record = ET.SubElement(root, f"WOK_Bet_{VERSION}")
    add_key_fields(record)
    ET.SubElement(record, "Bet_ID").text = dg.generate_uid()
    ET.SubElement(record, "Bet_Start_Datetime").text = dg.generate_datetime_utc()
    ET.SubElement(record, "Bet_Type").text = dg.get_bet_type()
    ET.SubElement(record, "Bet_Status").text = dg.get_bet_status()
    
    bet_parts = ET.SubElement(record, "Bet_Parts")
    part = ET.SubElement(bet_parts, "Part")
    ET.SubElement(part, "Part_ID").text = dg.generate_uid()
    ET.SubElement(part, "Part_Event").text = "Team A vs Team B"
    ET.SubElement(part, "Part_Odds").text = str(round(random.uniform(1.1, 5.5), 2))
    ET.SubElement(part, "Part_Sport").text = "Football"
    ET.SubElement(part, "Part_Live").text = dg.generate_boolean_string()
    ET.SubElement(part, "Part_Match_Datetime").text = dg.generate_datetime_utc()
    ET.SubElement(part, "Part_Prognosis_Result_Type").text = dg.get_prognosis_result_type()
    ET.SubElement(part, "Part_Prognosis_Value").text = "Team A to win"
    ET.SubElement(part, "Part_Stake").text = "0" # Total stake is used instead
    
    ET.SubElement(record, "Bet_Total_Stake").text = dg.generate_monetary_amount(positive_only=True)
    
    bet_txs = ET.SubElement(record, "Bet_Transactions")
    bet_tx = ET.SubElement(bet_txs, "Bet_Transaction")
    ET.SubElement(bet_tx, "Transaction_ID").text = dg.generate_uid()
    ET.SubElement(bet_tx, "Player_Profile_ID").text = dg.generate_string('medium')
    
    return save_xml(root, "WOK_Bet")

def generate_wok_complaint():
    root = create_xml_root()
    record = ET.SubElement(root, f"WOK_Complaint_{VERSION}")
    add_key_fields(record)
    ET.SubElement(record, "Complaint_ID").text = dg.generate_uid()
    ET.SubElement(record, "Complaint_Type").text = "Unfair gameplay complaint"
    ET.SubElement(record, "Complaint_Datetime").text = dg.generate_datetime_utc()
    
    responses = ET.SubElement(record, "Responses")
    # No response when complaint is just submitted, add one for closed complaints
    if random.choice([True, False]):
        response = ET.SubElement(responses, "Response")
        ET.SubElement(response, "Response_ID").text = dg.generate_uid()
        ET.SubElement(response, "Response_Type").text = "Complaint handled - justified"
        ET.SubElement(response, "Response_Description").text = dg.generate_string('long')
        ET.SubElement(response, "Response_Datetime").text = dg.generate_datetime_utc()
        
    return save_xml(root, "WOK_Complaint")

# Voeg dit toe aan het einde van xml_generator.py

ALL_GENERATORS = {
    "Operator": generate_wok_operator,
    "PlayerProfile": generate_wok_player_profile,
    "PlayerFlags": generate_wok_player_flags,
    "Transaction": generate_wok_player_account_transaction,
    "NetDepositThreshold": generate_wok_net_deposit_threshold,
    "PlayerLimits": generate_wok_player_limits,
    "Intervention": generate_wok_intervention,
    "Game": generate_wok_game,
    "GameSession": generate_wok_game_session,
    "Bet": generate_wok_bet,
    "Complaint": generate_wok_complaint,
}